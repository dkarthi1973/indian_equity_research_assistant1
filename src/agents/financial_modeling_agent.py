"""
Financial Modeling Agent.

Uses Claude to perform DCF estimates, ratio analysis, valuation assessment,
and derive key strengths/risks from the data retrieved by the Data Retrieval Agent.
Incorporates any analyst feedback from the human-in-the-loop step.
"""

import json

from langchain_anthropic import ChatAnthropic
from langchain_core.messages import HumanMessage

from src.core.config import settings
from src.agents.agent_state import AgentState

llm = ChatAnthropic(
    model="claude-sonnet-4-6",
    api_key=settings.ANTHROPIC_API_KEY,
)


async def financial_modeling_agent(state: AgentState) -> dict:
    data = state["data_retrieval_result"]
    human_feedback = state.get("human_feedback") or "Proceed with default analysis."
    print("[FinancialModeling] Running analysis...")

    data_summary = json.dumps(data, indent=2, default=str)

    response = await llm.ainvoke(
        [
            HumanMessage(
                content=(
                    "You are a senior equity research analyst specialising in Indian markets.\n\n"
                    f"Analyst focus / adjustments: {human_feedback}\n\n"
                    "Perform the following on the financial data below:\n"
                    "1. Key financial ratios table (P/E, P/B, ROE, D/E, Profit Margin, Revenue Growth)\n"
                    "2. Valuation assessment (cheap / fair / expensive vs sector peers)\n"
                    "3. Simplified DCF narrative estimate (if revenue & income data available)\n"
                    "4. Top 3 financial strengths\n"
                    "5. Top 3 financial risks\n\n"
                    f"Financial Data:\n{data_summary}\n\n"
                    "Return ONLY a JSON object with keys: "
                    "key_ratios (dict), valuation_assessment (str), "
                    "dcf_estimate (str), strengths (list[str]), risks (list[str])."
                )
            )
        ]
    )

    raw = response.content.strip()
    if raw.startswith("```"):
        raw = raw.split("```")[1]
        if raw.startswith("json"):
            raw = raw[4:]
        raw = raw.strip()

    try:
        result = json.loads(raw)
    except json.JSONDecodeError:
        result = {"raw_analysis": response.content}

    print("[FinancialModeling] Done.")
    return {"financial_modeling_result": result}
