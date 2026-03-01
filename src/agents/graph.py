"""
LangGraph pipeline for the Indian Equity Research Assistant.

Flow:
  data_retrieval
      ↓
  human_review  ← interrupt here — analyst confirms companies / adds focus areas
      ↓
  financial_modeling
      ↓
  comparative_analysis
      ↓
  sentiment_analysis
      ↓
  chart_viz
      ↓
  report_generation
      ↓
     END
"""

import json

from langgraph.graph import StateGraph, END
from langgraph.checkpoint.memory import MemorySaver
from langgraph.types import interrupt

from src.agents.agent_state import AgentState
from src.agents.data_retrieval_agent import data_retrieval_agent
from src.agents.financial_modeling_agent import financial_modeling_agent
from src.agents.comparative_analysis_agent import comparative_analysis_agent
from src.agents.sentiment_analysis_agent import sentiment_analysis_agent
from src.agents.chart_viz_agent import chart_viz_agent
from src.agents.report_generation_agent import report_generation_agent


# ---------------------------------------------------------------------------
# Human-in-the-loop review node
# ---------------------------------------------------------------------------

async def human_review_node(state: AgentState) -> dict:
    """
    Pauses the graph after data retrieval so the analyst can confirm the
    companies identified and optionally add focus areas or assumptions
    before the expensive analysis pipeline runs.
    """
    data = state["data_retrieval_result"]
    companies = data.get("companies", [])
    stock_summary = {}
    for company, cdata in data.get("stock_data", {}).items():
        stock_summary[company] = {
            "symbol": cdata.get("symbol", ""),
            "current_price": cdata.get("current_price"),
            "sector": cdata.get("sector", ""),
        }

    feedback = interrupt(
        {
            "question": (
                f"Data retrieved for: **{', '.join(companies)}**\n\n"
                f"Summary: {json.dumps(stock_summary, indent=2, default=str)}\n\n"
                "Please confirm these are the correct companies and add any specific "
                "focus areas or assumptions for the analysis "
                "(e.g. 'focus on Jio segment', 'use 10% discount rate for DCF'). "
                "Leave blank to proceed with default analysis."
            ),
            "type": "analyst_review",
            "companies": companies,
        }
    )

    return {"human_feedback": feedback or "Proceed with default analysis."}


# ---------------------------------------------------------------------------
# Build the graph
# ---------------------------------------------------------------------------

workflow = StateGraph(AgentState)

workflow.add_node("data_retrieval", data_retrieval_agent)
workflow.add_node("human_review", human_review_node)
workflow.add_node("financial_modeling", financial_modeling_agent)
workflow.add_node("comparative_analysis", comparative_analysis_agent)
workflow.add_node("sentiment_analysis", sentiment_analysis_agent)
workflow.add_node("chart_viz", chart_viz_agent)
workflow.add_node("report_generation", report_generation_agent)

workflow.set_entry_point("data_retrieval")

workflow.add_edge("data_retrieval", "human_review")
workflow.add_edge("human_review", "financial_modeling")
workflow.add_edge("financial_modeling", "comparative_analysis")
workflow.add_edge("comparative_analysis", "sentiment_analysis")
workflow.add_edge("sentiment_analysis", "chart_viz")
workflow.add_edge("chart_viz", "report_generation")
workflow.add_edge("report_generation", END)

# MemorySaver enables thread-based state persistence for human-in-the-loop
checkpointer = MemorySaver()
app = workflow.compile(checkpointer=checkpointer)
