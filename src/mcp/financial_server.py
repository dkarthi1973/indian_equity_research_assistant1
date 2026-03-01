"""
MCP Financial Data Server.

Exposes real-time Indian equity data (NSE/BSE) via yfinance as MCP tools
that Claude can call autonomously during research analysis.

Run as a standalone process:
    python -m src.mcp.financial_server

The data_retrieval_agent spawns this as a subprocess (stdio transport).

Tools (7 total):
  Core (always called by Data Retrieval Agent):
    get_stock_info            — price, ratios, margins, overview
    get_price_history         — OHLCV history (default 3 months)
    get_financial_statements  — income statement + balance sheet
    get_stock_news            — last 10 news headlines

  Extended (used by Research Skills & analyst deep-dives):
    get_analyst_recommendations — broker buy/hold/sell consensus
    get_institutional_holders   — top institutional & mutual fund holders
    get_dividends_history       — dividend payment history + yield trend
"""

import json
import yfinance as yf
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Indian Equity Financial Data Server")

# ---------------------------------------------------------------------------
# Helper
# ---------------------------------------------------------------------------

def _safe_json(obj) -> str:
    """Serialise a dict/list to JSON, converting non-serialisable types to str."""
    return json.dumps(obj, default=str)


# ---------------------------------------------------------------------------
# Tool 1: Stock Info
# ---------------------------------------------------------------------------

@mcp.tool()
def get_stock_info(symbol: str) -> str:
    """
    Get current price, key ratios, and company overview for an Indian stock.

    Args:
        symbol: Yahoo Finance symbol. Use .NS suffix for NSE-listed stocks
                (e.g. RELIANCE.NS, TCS.NS, INFY.NS, HDFCBANK.NS).
                Use .BO suffix for BSE-listed stocks.

    Returns:
        JSON string with: name, current_price, market_cap, pe_ratio, pb_ratio,
        roe, debt_to_equity, sector, industry, revenue, net_income,
        52w_high, 52w_low, dividend_yield, business_summary.
    """
    try:
        ticker = yf.Ticker(symbol)
        info = ticker.info

        if not info or info.get("regularMarketPrice") is None and info.get("currentPrice") is None:
            return _safe_json({"error": f"No data found for symbol '{symbol}'. "
                                        "Verify the symbol (e.g. RELIANCE.NS for Reliance on NSE)."})

        result = {
            "symbol": symbol,
            "name": info.get("longName") or info.get("shortName", symbol),
            "current_price": info.get("currentPrice") or info.get("regularMarketPrice"),
            "currency": info.get("currency", "INR"),
            "market_cap": info.get("marketCap"),
            "pe_ratio": info.get("trailingPE"),
            "forward_pe": info.get("forwardPE"),
            "pb_ratio": info.get("priceToBook"),
            "ps_ratio": info.get("priceToSalesTrailing12Months"),
            "roe": info.get("returnOnEquity"),
            "roa": info.get("returnOnAssets"),
            "debt_to_equity": info.get("debtToEquity"),
            "current_ratio": info.get("currentRatio"),
            "quick_ratio": info.get("quickRatio"),
            "sector": info.get("sector"),
            "industry": info.get("industry"),
            "revenue": info.get("totalRevenue"),
            "gross_profit": info.get("grossProfits"),
            "net_income": info.get("netIncomeToCommon"),
            "ebitda": info.get("ebitda"),
            "profit_margin": info.get("profitMargins"),
            "operating_margin": info.get("operatingMargins"),
            "revenue_growth": info.get("revenueGrowth"),
            "earnings_growth": info.get("earningsGrowth"),
            "52w_high": info.get("fiftyTwoWeekHigh"),
            "52w_low": info.get("fiftyTwoWeekLow"),
            "dividend_yield": info.get("dividendYield"),
            "payout_ratio": info.get("payoutRatio"),
            "beta": info.get("beta"),
            "employee_count": info.get("fullTimeEmployees"),
            "business_summary": (info.get("longBusinessSummary") or "")[:600],
        }
        return _safe_json(result)

    except Exception as exc:
        return _safe_json({"error": str(exc), "symbol": symbol})


# ---------------------------------------------------------------------------
# Tool 2: Price History
# ---------------------------------------------------------------------------

@mcp.tool()
def get_price_history(symbol: str, period: str = "3mo") -> str:
    """
    Get historical OHLCV price data for an Indian stock.

    Args:
        symbol: Yahoo Finance symbol (e.g. RELIANCE.NS).
        period: Time period — valid values: 1d, 5d, 1mo, 3mo, 6mo, 1y, 2y, 5y.

    Returns:
        JSON string with a list of {date, open, high, low, close, volume} records.
    """
    try:
        ticker = yf.Ticker(symbol)
        hist = ticker.history(period=period)

        if hist.empty:
            return _safe_json({"error": f"No price history for '{symbol}'."})

        records = [
            {
                "date": str(idx.date()),
                "open": round(float(row["Open"]), 2),
                "high": round(float(row["High"]), 2),
                "low": round(float(row["Low"]), 2),
                "close": round(float(row["Close"]), 2),
                "volume": int(row["Volume"]),
            }
            for idx, row in hist.iterrows()
        ]
        return _safe_json({"symbol": symbol, "period": period, "records": records})

    except Exception as exc:
        return _safe_json({"error": str(exc), "symbol": symbol})


# ---------------------------------------------------------------------------
# Tool 3: Financial Statements
# ---------------------------------------------------------------------------

@mcp.tool()
def get_financial_statements(symbol: str) -> str:
    """
    Get income statement and balance sheet for an Indian stock (annual, last 2 years).

    Args:
        symbol: Yahoo Finance symbol (e.g. TCS.NS).

    Returns:
        JSON string with income_statement and balance_sheet dictionaries.
    """
    try:
        ticker = yf.Ticker(symbol)
        result = {"symbol": symbol}

        income = ticker.income_stmt
        if income is not None and not income.empty:
            # Keep last 2 annual columns; trim to key line items
            key_income = [
                "Total Revenue", "Gross Profit", "Operating Income",
                "EBIT", "Net Income", "EBITDA",
            ]
            subset = income[[c for c in income.columns[:2]]]
            result["income_statement"] = {
                row: {str(col.date()): val for col, val in subset.loc[row].items()}
                for row in key_income
                if row in subset.index
            }

        balance = ticker.balance_sheet
        if balance is not None and not balance.empty:
            key_balance = [
                "Total Assets", "Total Liabilities Net Minority Interest",
                "Stockholders Equity", "Total Debt", "Cash And Cash Equivalents",
            ]
            subset = balance[[c for c in balance.columns[:2]]]
            result["balance_sheet"] = {
                row: {str(col.date()): val for col, val in subset.loc[row].items()}
                for row in key_balance
                if row in subset.index
            }

        if "income_statement" not in result and "balance_sheet" not in result:
            return _safe_json({"error": "Financial statements not available for this symbol."})

        return _safe_json(result)

    except Exception as exc:
        return _safe_json({"error": str(exc), "symbol": symbol})


# ---------------------------------------------------------------------------
# Tool 4: Stock News
# ---------------------------------------------------------------------------

@mcp.tool()
def get_stock_news(symbol: str) -> str:
    """
    Get recent news headlines and summaries for an Indian stock.

    Args:
        symbol: Yahoo Finance symbol (e.g. INFY.NS).

    Returns:
        JSON string with a list of {title, publisher, published_at, summary} articles.
    """
    try:
        ticker = yf.Ticker(symbol)
        raw_news = ticker.news or []

        articles = []
        for item in raw_news[:10]:
            if isinstance(item, dict):
                articles.append({
                    "title": item.get("title", ""),
                    "publisher": item.get("publisher", ""),
                    "published_at": item.get("providerPublishTime", ""),
                    "summary": item.get("summary", item.get("title", "")),
                    "link": item.get("link", ""),
                })
            else:
                # Handle newer yfinance versions that return objects
                articles.append({
                    "title": getattr(item, "title", str(item)),
                    "publisher": getattr(item, "publisher", ""),
                    "published_at": getattr(item, "providerPublishTime", ""),
                    "summary": getattr(item, "summary", ""),
                })

        return _safe_json({"symbol": symbol, "articles": articles})

    except Exception as exc:
        return _safe_json({"error": str(exc), "symbol": symbol})


# ---------------------------------------------------------------------------
# Tool 5: Analyst Recommendations
# ---------------------------------------------------------------------------

@mcp.tool()
def get_analyst_recommendations(symbol: str) -> str:
    """
    Get broker analyst buy/hold/sell consensus for an Indian stock.

    Args:
        symbol: Yahoo Finance symbol (e.g. RELIANCE.NS).

    Returns:
        JSON string with consensus rating, percentage breakdown (buy/hold/sell),
        raw counts, and number of analysts covering the stock.
    """
    try:
        ticker = yf.Ticker(symbol)
        recs = ticker.recommendations

        if recs is None or recs.empty:
            return _safe_json({
                "symbol": symbol,
                "error": "No analyst recommendations available for this symbol.",
            })

        recent = recs.tail(30)  # last 30 broker reports
        counts: dict = {}
        for col in ["strongBuy", "buy", "hold", "sell", "strongSell"]:
            if col in recent.columns:
                counts[col] = int(recent[col].sum())

        total = sum(counts.values())
        if total > 0:
            buy_n = counts.get("strongBuy", 0) + counts.get("buy", 0)
            sell_n = counts.get("strongSell", 0) + counts.get("sell", 0)
            hold_n = counts.get("hold", 0)
            buy_pct = round(buy_n / total * 100, 1)
            hold_pct = round(hold_n / total * 100, 1)
            sell_pct = round(sell_n / total * 100, 1)
            if buy_pct >= 60:
                consensus = "Strong Buy"
            elif buy_pct >= 40:
                consensus = "Buy"
            elif sell_pct >= 60:
                consensus = "Strong Sell"
            elif sell_pct >= 40:
                consensus = "Sell"
            else:
                consensus = "Hold"
        else:
            buy_pct = hold_pct = sell_pct = 0.0
            consensus = "No Data"

        # Also grab the current recommendation from info
        info = ticker.info
        target_price = info.get("targetMeanPrice")
        current_price = info.get("currentPrice") or info.get("regularMarketPrice")
        upside = None
        if target_price and current_price:
            upside = round((target_price - current_price) / current_price * 100, 1)

        return _safe_json({
            "symbol": symbol,
            "consensus": consensus,
            "analyst_count": total,
            "buy_pct": buy_pct,
            "hold_pct": hold_pct,
            "sell_pct": sell_pct,
            "counts": counts,
            "target_price": target_price,
            "current_price": current_price,
            "implied_upside_pct": upside,
        })

    except Exception as exc:
        return _safe_json({"error": str(exc), "symbol": symbol})


# ---------------------------------------------------------------------------
# Tool 6: Institutional & Mutual Fund Holders
# ---------------------------------------------------------------------------

@mcp.tool()
def get_institutional_holders(symbol: str) -> str:
    """
    Get top institutional investors and mutual fund holders of an Indian stock.

    Args:
        symbol: Yahoo Finance symbol (e.g. TCS.NS).

    Returns:
        JSON string with top 10 institutional holders and top 10 mutual fund
        holders including shares held and percentage of float.
    """
    try:
        ticker = yf.Ticker(symbol)
        result: dict = {"symbol": symbol}

        inst = ticker.institutional_holders
        if inst is not None and not inst.empty:
            result["institutional_holders"] = [
                {k: str(v) for k, v in row.items()}
                for row in inst.head(10).to_dict(orient="records")
            ]

        mf = ticker.mutualfund_holders
        if mf is not None and not mf.empty:
            result["mutualfund_holders"] = [
                {k: str(v) for k, v in row.items()}
                for row in mf.head(10).to_dict(orient="records")
            ]

        info = ticker.info
        result["float_shares"] = info.get("floatShares")
        result["shares_outstanding"] = info.get("sharesOutstanding")
        result["held_by_institutions_pct"] = info.get("heldPercentInstitutions")
        result["held_by_insiders_pct"] = info.get("heldPercentInsiders")

        if "institutional_holders" not in result and "mutualfund_holders" not in result:
            return _safe_json({
                "symbol": symbol,
                "error": "Holder data not available for this symbol.",
            })

        return _safe_json(result)

    except Exception as exc:
        return _safe_json({"error": str(exc), "symbol": symbol})


# ---------------------------------------------------------------------------
# Tool 7: Dividend History
# ---------------------------------------------------------------------------

@mcp.tool()
def get_dividends_history(symbol: str, period: str = "5y") -> str:
    """
    Get historical dividend payments for an Indian stock.

    Args:
        symbol: Yahoo Finance symbol (e.g. ITC.NS).
        period: Look-back period — valid values: 1y, 2y, 3y, 5y, 10y.

    Returns:
        JSON string with individual dividend payments, total paid in each year,
        current yield, payout ratio, and a year-over-year growth summary.
    """
    try:
        ticker = yf.Ticker(symbol)
        divs = ticker.dividends

        if divs is None or divs.empty:
            return _safe_json({
                "symbol": symbol,
                "error": "No dividend history available. The company may not pay dividends.",
            })

        # Filter to requested period
        period_years = {"1y": 1, "2y": 2, "3y": 3, "5y": 5, "10y": 10}.get(period, 5)
        import pandas as pd
        cutoff = pd.Timestamp.now(tz=divs.index.tz) - pd.DateOffset(years=period_years)
        divs = divs[divs.index >= cutoff]

        # Annual aggregation
        annual: dict = {}
        for dt, amount in divs.items():
            year = str(dt.year)
            annual[year] = round(annual.get(year, 0.0) + float(amount), 4)

        # YoY growth
        sorted_years = sorted(annual.keys())
        yoy_growth = {}
        for i in range(1, len(sorted_years)):
            prev = annual[sorted_years[i - 1]]
            curr = annual[sorted_years[i]]
            if prev > 0:
                yoy_growth[sorted_years[i]] = round((curr - prev) / prev * 100, 1)

        # Current metrics from info
        info = ticker.info
        # yfinance returns dividendYield as a decimal for most stocks (0.035 = 3.5%)
        # but some Indian stocks return it already as a percentage (3.5 = 3.5%).
        # Heuristic: if value > 0.5, treat as percentage already; else multiply by 100.
        dy_raw = info.get("dividendYield")
        if dy_raw:
            dy_pct = round(float(dy_raw), 2) if float(dy_raw) > 0.5 else round(float(dy_raw) * 100, 2)
        else:
            dy_pct = None

        result = {
            "symbol": symbol,
            "period": period,
            "dividend_payments": [
                {"date": str(dt.date()), "amount": round(float(amt), 4)}
                for dt, amt in divs.items()
            ],
            "annual_totals": annual,
            "yoy_growth_pct": yoy_growth,
            "current_dividend_yield_pct": dy_pct,
            "payout_ratio": info.get("payoutRatio"),
            "5y_avg_dividend_yield": info.get("fiveYearAvgDividendYield"),
            "ex_dividend_date": str(info.get("exDividendDate", "")),
            "last_dividend_value": info.get("lastDividendValue"),
        }
        return _safe_json(result)

    except Exception as exc:
        return _safe_json({"error": str(exc), "symbol": symbol})


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    # Runs on stdio by default — the data_retrieval_agent spawns this as subprocess
    mcp.run()
