"""
Sentiment Analysis Agent.

Uses Claude to analyse the news headlines retrieved for each company
and produce a sentiment score, key themes, and market impact assessment.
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


async def sentiment_analysis_agent(state: AgentState) -> dict:
    data = state["data_retrieval_result"]
    stock_data = data.get("stock_data", {})
    print("[SentimentAnalysis] Analysing news sentiment...")

    # Gather news for all companies
    news_by_company = {}
    for company, cdata in stock_data.items():
        news = cdata.get("news", [])
        if news:
            news_by_company[company] = news

    if not news_by_company:
        return {
            "sentiment_analysis_result": {
                "note": "No recent news available for the requested companies.",
                "overall_sentiment": "Neutral",
            }
        }

    news_text = json.dumps(news_by_company, indent=2, default=str)

    response = await llm.ainvoke(
        [
            HumanMessage(
                content=(
                    "You are a financial sentiment analyst specialising in Indian equity markets.\n\n"
                    f"Analyse the following recent news for each company:\n{news_text}\n\n"
                    "For EACH company provide:\n"
                    "1. Overall sentiment: Bullish / Bearish / Neutral\n"
                    "2. Confidence score (0–100)\n"
                    "3. Key themes (bullet list, max 3)\n"
                    "4. Potential short-term market impact (1–2 sentences)\n"
                    "5. Key catalysts to watch\n\n"
                    "Return ONLY a JSON object where each key is a company name and the value is:\n"
                    "{ sentiment, confidence, themes (list), market_impact, catalysts (list) }"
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
        result = {"raw_sentiment": response.content}

    print("[SentimentAnalysis] Done.")
    return {"sentiment_analysis_result": result}
