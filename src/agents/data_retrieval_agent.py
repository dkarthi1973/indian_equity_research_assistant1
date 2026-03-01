"""
Data Retrieval Agent.

Uses the MCP Financial Server (stdio subprocess) as a plugin layer.
Claude autonomously decides which MCP tools to call and what symbols to fetch,
implementing the "Anthropic financial-services-plugins via MCP" pattern.
"""

import json
import sys
import os
from pathlib import Path

from langchain_anthropic import ChatAnthropic
from langchain_core.messages import HumanMessage, ToolMessage
from langchain_mcp_adapters.client import MultiServerMCPClient

from src.core.config import settings
from src.agents.agent_state import AgentState

# Path to the MCP server module
_MCP_SERVER_MODULE = "src.mcp.financial_server"

# Project root — ensures the subprocess can locate the src package
_PROJECT_ROOT = str(Path(__file__).resolve().parents[2])

llm = ChatAnthropic(
    model="claude-sonnet-4-6",
    api_key=settings.ANTHROPIC_API_KEY,
)


async def data_retrieval_agent(state: AgentState) -> dict:
    """
    Connects to the MCP Financial Server and lets Claude drive tool calls
    to gather comprehensive data for all companies in the request.
    """
    request = state["request"]
    print(f"[DataRetrieval] Processing: {request}")

    # Build client — no context manager in langchain-mcp-adapters >= 0.1.0
    client = MultiServerMCPClient(
        {
            "financial": {
                "command": sys.executable,
                "args": ["-m", _MCP_SERVER_MODULE],
                "transport": "stdio",
                "env": dict(os.environ),
                "cwd": _PROJECT_ROOT,
            }
        }
    )

    # get_tools() opens a session, fetches tool definitions, then closes it.
    # Each subsequent tool_fn.ainvoke() opens its own session automatically.
    tools = await client.get_tools()
    llm_with_tools = llm.bind_tools(tools)

    messages = [
        HumanMessage(
            content=(
                f"You are a financial data specialist for Indian equity markets.\n\n"
                f"The analyst has requested: {request}\n\n"
                "Your task:\n"
                "1. Identify all company names and map them to NSE symbols (.NS suffix, "
                "e.g. RELIANCE.NS, TCS.NS, INFY.NS, HDFCBANK.NS, WIPRO.NS)\n"
                "2. Call get_stock_info for each company\n"
                "3. Call get_price_history for each company (period='3mo')\n"
                "4. Call get_financial_statements for each company\n"
                "5. Call get_stock_news for each company\n\n"
                "Fetch data for ALL companies mentioned in the request."
            )
        )
    ]

    # Agentic tool-use loop — Claude calls MCP tools until it has all needed data
    tool_map = {t.name: t for t in tools}
    for _ in range(15):  # safety limit
        response = await llm_with_tools.ainvoke(messages)
        messages.append(response)

        if not response.tool_calls:
            break

        for tc in response.tool_calls:
            tool_fn = tool_map.get(tc["name"])
            if tool_fn:
                result = await tool_fn.ainvoke(tc["args"])
                messages.append(
                    ToolMessage(content=str(result), tool_call_id=tc["id"])
                )

    # Ask Claude to produce a clean structured summary of everything retrieved
    messages.append(
        HumanMessage(
            content=(
                "Summarise all retrieved data as a JSON object with this structure:\n"
                "{\n"
                '  "companies": ["Company A", "Company B"],\n'
                '  "primary_company": "Company A",\n'
                '  "stock_data": {\n'
                '    "Company A": {\n'
                '      "symbol": "SYMBOLA.NS",\n'
                '      "name": "Full Name",\n'
                '      "current_price": 0.0,\n'
                '      "pe_ratio": 0.0,\n'
                '      "pb_ratio": 0.0,\n'
                '      "roe": 0.0,\n'
                '      "debt_to_equity": 0.0,\n'
                '      "revenue": 0,\n'
                '      "net_income": 0,\n'
                '      "sector": "",\n'
                '      "price_history": [{"date": "YYYY-MM-DD", "close": 0.0}],\n'
                '      "financials": {},\n'
                '      "news": [{"title": "", "publisher": ""}]\n'
                "    }\n"
                "  }\n"
                "}\n"
                "Return only the JSON, no markdown fences."
            )
        )
    )

    summary_response = await llm.ainvoke(messages)
    raw = summary_response.content.strip()

    # Strip accidental markdown fences
    if raw.startswith("```"):
        raw = raw.split("```")[1]
        if raw.startswith("json"):
            raw = raw[4:]
        raw = raw.strip()

    try:
        data = json.loads(raw)
    except json.JSONDecodeError:
        # Fallback: keep raw text so downstream agents can still use it
        data = {
            "companies": [],
            "primary_company": "Unknown",
            "stock_data": {},
            "raw_summary": raw,
        }

    print(f"[DataRetrieval] Retrieved data for: {data.get('companies', [])}")
    return {"data_retrieval_result": data}
