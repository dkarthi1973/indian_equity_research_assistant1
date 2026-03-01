"""
Report Generation Agent.

Synthesises all upstream agent outputs into a structured, professional
equity research report in Markdown format using Claude.
"""

import json

from langchain_anthropic import ChatAnthropic
from langchain_core.messages import HumanMessage

from src.core.config import settings
from src.agents.agent_state import AgentState

llm = ChatAnthropic(
    model="claude-sonnet-4-6",
    api_key=settings.ANTHROPIC_API_KEY,
    max_tokens=4096,
)


async def report_generation_agent(state: AgentState) -> dict:
    print("[ReportGeneration] Writing final report...")

    request = state["request"]
    data = state["data_retrieval_result"]
    model_results = state["financial_modeling_result"]
    comparative = state.get("comparative_analysis_result", {})
    sentiment = state.get("sentiment_analysis_result", {})
    human_feedback = state.get("human_feedback") or ""

    context = {
        "original_request": request,
        "analyst_focus": human_feedback,
        "companies": data.get("companies", []),
        "primary_company": data.get("primary_company", ""),
        "financial_data": data.get("stock_data", {}),
        "financial_analysis": model_results,
        "comparative_analysis": comparative,
        "sentiment_analysis": sentiment,
    }
    context_str = json.dumps(context, indent=2, default=str)

    response = await llm.ainvoke(
        [
            HumanMessage(
                content=(
                    "You are a senior equity research analyst at a top Indian investment bank.\n\n"
                    "Generate a comprehensive, professional equity research report in Markdown "
                    "based on the analysis data below. The report must follow this structure:\n\n"
                    "# [Company Name] — Equity Research Report\n"
                    "**Date:** [today's date]  |  **Analyst:** AI Research Assistant\n\n"
                    "---\n\n"
                    "## 1. Executive Summary\n"
                    "- Recommendation: **BUY / HOLD / SELL** with target price\n"
                    "- 2–3 paragraph summary of key findings\n\n"
                    "## 2. Investment Thesis\n"
                    "- Three concise bullet points\n\n"
                    "## 3. Financial Analysis\n"
                    "- Markdown table of key metrics (P/E, P/B, ROE, D/E, margins, growth)\n"
                    "- DCF / valuation commentary\n\n"
                    "## 4. Peer Comparison\n"
                    "- Markdown table comparing all companies\n"
                    "- Relative valuation commentary\n\n"
                    "## 5. News Sentiment & Market Catalysts\n"
                    "- Sentiment summary per company\n"
                    "- Key upcoming catalysts\n\n"
                    "## 6. Key Risks\n"
                    "- Numbered list of top risks\n\n"
                    "## 7. Conclusion & Rating\n"
                    "- Final recommendation with conviction level (High/Medium/Low)\n\n"
                    "Rules:\n"
                    "- Base ALL statements on the provided data — no generic filler text\n"
                    "- Format currency in Indian style (₹ X,XX,XXX Cr)\n"
                    "- Omit any section for which no data is available\n"
                    "- Return the full Markdown report with no extra commentary\n\n"
                    f"Analysis Data:\n{context_str}"
                )
            )
        ]
    )

    report = response.content
    print("[ReportGeneration] Report complete.")
    return {"report_generation_result": report}
