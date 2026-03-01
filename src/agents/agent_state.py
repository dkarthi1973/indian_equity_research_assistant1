from typing import TypedDict, Dict, Any, Optional


class AgentState(TypedDict):
    # Analyst's original request
    request: str

    # Human-in-the-loop feedback (set by human_review_node after interrupt)
    human_feedback: Optional[str]

    # Agent outputs (populated sequentially through the graph)
    data_retrieval_result: Dict[str, Any]
    financial_modeling_result: Dict[str, Any]
    comparative_analysis_result: Dict[str, Any]
    sentiment_analysis_result: Dict[str, Any]
    chart_viz_result: Dict[str, str]        # chart_name -> base64-encoded PNG
    report_generation_result: str
