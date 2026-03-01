"""
Comparative Analysis Agent.

Benchmarks the primary company against its peers using both the raw
financial data and the modelling results from previous agents.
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


async def comparative_analysis_agent(state: AgentState) -> dict:
    data = state["data_retrieval_result"]
    model_results = state["financial_modeling_result"]
    companies = data.get("companies", [])

    print(f"[ComparativeAnalysis] Comparing: {companies}")

    if len(companies) < 2:
        return {
            "comparative_analysis_result": {
                "note": "Single company analysis — no peer comparison applicable.",
                "ranking": [companies[0]] if companies else [],
            }
        }

    data_summary = json.dumps(data.get("stock_data", {}), indent=2, default=str)
    model_summary = json.dumps(model_results, indent=2, default=str)

    response = await llm.ainvoke(
        [
            HumanMessage(
                content=(
                    "You are a senior equity analyst at a top Indian investment bank.\n\n"
                    f"Compare these companies: {', '.join(companies)}\n\n"
                    f"Stock Data:\n{data_summary}\n\n"
                    f"Financial Model Results:\n{model_summary}\n\n"
                    "Provide:\n"
                    "1. Side-by-side metrics comparison (P/E, P/B, ROE, D/E, Revenue Growth, Profit Margin)\n"
                    "2. Relative valuation ranking (most attractive to least)\n"
                    "3. Financial health ranking (strongest balance sheet to weakest)\n"
                    "4. Competitive positioning summary for each company\n"
                    "5. Investment preference ranking with one-line justification\n\n"
                    "Return ONLY a JSON object with keys: "
                    "metrics_table (list of dicts, one per company), "
                    "valuation_ranking (list[str]), "
                    "health_ranking (list[str]), "
                    "competitive_summary (dict company->str), "
                    "investment_ranking (list of {company, rationale})."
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
        result = {"raw_comparison": response.content}

    print("[ComparativeAnalysis] Done.")
    return {"comparative_analysis_result": result}
