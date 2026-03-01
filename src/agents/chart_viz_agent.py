"""
Chart Visualisation Agent.

Generates matplotlib charts from the retrieved financial data and returns
them as base64-encoded PNG strings for embedding in the Streamlit UI and PDF reports.

Charts produced:
  - Price history line chart per company
  - P/E ratio bar comparison chart (if multiple companies)
  - Revenue vs Net Income bar chart (if financial data available)
"""

import io
import base64

import matplotlib
matplotlib.use("Agg")  # non-interactive backend — safe for server use
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker

from src.agents.agent_state import AgentState


def _to_b64(fig: plt.Figure) -> str:
    buf = io.BytesIO()
    fig.savefig(buf, format="png", dpi=110, bbox_inches="tight")
    buf.seek(0)
    data = base64.b64encode(buf.read()).decode()
    plt.close(fig)
    return data


async def chart_viz_agent(state: AgentState) -> dict:
    stock_data = state["data_retrieval_result"].get("stock_data", {})
    print("[ChartViz] Generating charts...")
    charts: dict[str, str] = {}

    COLORS = ["#1f77b4", "#ff7f0e", "#2ca02c", "#d62728", "#9467bd"]

    # ------------------------------------------------------------------
    # 1. Price history line chart — one per company
    # ------------------------------------------------------------------
    for idx, (company, cdata) in enumerate(stock_data.items()):
        if "error" in cdata:
            continue
        history = cdata.get("price_history", [])
        if not history:
            continue
        try:
            dates = list(range(len(history)))
            prices = [float(item["close"]) for item in history]
            company_name = cdata.get("name", company)

            fig, ax = plt.subplots(figsize=(10, 4))
            ax.plot(dates, prices, color=COLORS[idx % len(COLORS)], linewidth=2)
            ax.fill_between(dates, prices, alpha=0.08, color=COLORS[idx % len(COLORS)])
            ax.set_title(f"{company_name} — 3-Month Price History", fontsize=13, fontweight="bold")
            ax.set_xlabel("Trading Days")
            ax.set_ylabel("Price (₹)")
            ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"₹{x:,.0f}"))
            ax.grid(True, alpha=0.25)
            ax.spines[["top", "right"]].set_visible(False)

            # Annotate start / end prices
            ax.annotate(f"₹{prices[0]:,.1f}", xy=(0, prices[0]),
                        xytext=(5, 8), textcoords="offset points", fontsize=8, color="grey")
            ax.annotate(f"₹{prices[-1]:,.1f}", xy=(dates[-1], prices[-1]),
                        xytext=(-40, 8), textcoords="offset points", fontsize=9, fontweight="bold",
                        color=COLORS[idx % len(COLORS)])

            charts[f"{company}_price_history"] = _to_b64(fig)
        except Exception as exc:
            print(f"[ChartViz] Price history chart error for {company}: {exc}")

    # ------------------------------------------------------------------
    # 2. P/E comparison bar chart (multi-company only)
    # ------------------------------------------------------------------
    if len(stock_data) > 1:
        try:
            names, pe_vals = [], []
            for company, cdata in stock_data.items():
                pe = cdata.get("pe_ratio")
                if pe and isinstance(pe, (int, float)) and 0 < pe < 500:
                    names.append(company[:18])
                    pe_vals.append(float(pe))

            if len(pe_vals) >= 2:
                fig, ax = plt.subplots(figsize=(8, 4))
                bars = ax.bar(names, pe_vals, color=COLORS[:len(names)], width=0.5, edgecolor="white")
                for bar, val in zip(bars, pe_vals):
                    ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.3,
                            f"{val:.1f}x", ha="center", va="bottom", fontsize=10, fontweight="bold")
                ax.set_title("P/E Ratio Comparison", fontsize=13, fontweight="bold")
                ax.set_ylabel("P/E Ratio (x)")
                ax.spines[["top", "right"]].set_visible(False)
                ax.grid(axis="y", alpha=0.25)
                charts["pe_comparison"] = _to_b64(fig)
        except Exception as exc:
            print(f"[ChartViz] P/E comparison chart error: {exc}")

    # ------------------------------------------------------------------
    # 3. Revenue vs Net Income bar chart (primary company)
    # ------------------------------------------------------------------
    try:
        primary = state["data_retrieval_result"].get("primary_company", "")
        if primary and primary in stock_data:
            cdata = stock_data[primary]
            revenue = cdata.get("revenue")
            net_income = cdata.get("net_income")
            if revenue and net_income:
                # Convert to Crores (1 Cr = 10M INR; yfinance returns raw INR)
                rev_cr = float(revenue) / 1e7
                ni_cr = float(net_income) / 1e7

                fig, ax = plt.subplots(figsize=(6, 4))
                metrics = ["Revenue", "Net Income"]
                values = [rev_cr, ni_cr]
                bar_colors = ["#1f77b4", "#2ca02c" if ni_cr > 0 else "#d62728"]
                bars = ax.bar(metrics, values, color=bar_colors, width=0.4, edgecolor="white")
                for bar, val in zip(bars, values):
                    ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + abs(max(values)) * 0.01,
                            f"₹{val:,.0f} Cr", ha="center", va="bottom", fontsize=10, fontweight="bold")
                ax.set_title(f"{cdata.get('name', primary)} — Revenue vs Net Income (Annual)",
                             fontsize=12, fontweight="bold")
                ax.set_ylabel("Amount (₹ Crores)")
                ax.spines[["top", "right"]].set_visible(False)
                ax.grid(axis="y", alpha=0.25)
                charts["revenue_vs_income"] = _to_b64(fig)
    except Exception as exc:
        print(f"[ChartViz] Revenue chart error: {exc}")

    print(f"[ChartViz] Generated {len(charts)} charts.")
    return {"chart_viz_result": charts}
