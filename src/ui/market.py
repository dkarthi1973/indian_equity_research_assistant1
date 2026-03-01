"""
Live Market screen.

Provides real-time NSE/BSE market data sourced directly from Yahoo Finance
via yfinance — completely independent of the LangGraph pipeline. Data is
fetched fresh on every page load (no caching). No additional API keys required.

Sections:
  1. Index Pulse         — NIFTY 50, SENSEX, NIFTY Bank, NIFTY IT (live)
  2. Sector Performance  — 8 sector ETFs, colour-coded day-change bars
  3. Top Movers          — Best & worst performers from a 30-stock large-cap universe
  4. Quick Stock Lookup  — Instant single-stock snapshot (price, ratios, 52-week range)
"""

from __future__ import annotations

import yfinance as yf
import streamlit as st
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker

# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------

_INDICES = {
    "NIFTY 50":   "^NSEI",
    "SENSEX":     "^BSESN",
    "NIFTY Bank": "^NSEBANK",
    "NIFTY IT":   "^CNXIT",
}

_SECTOR_ETFS = {
    "IT":          "NIFTYIT.NS",
    "Banking":     "BANKBEES.NS",
    "Pharma":      "PHARMABEES.NS",
    "FMCG":        "FMCGIETF.NS",
    "Auto":        "AUTOBEES.NS",
    "Infra":       "INFRABEES.NS",
    "Metal":       "METALIETF.NS",
    "Energy":      "ENERGYBEES.NS",
}

_LARGE_CAPS = [
    "RELIANCE.NS", "TCS.NS", "HDFCBANK.NS", "INFY.NS", "ICICIBANK.NS",
    "KOTAKBANK.NS", "BHARTIARTL.NS", "WIPRO.NS", "AXISBANK.NS", "MARUTI.NS",
    "HINDUNILVR.NS", "ASIANPAINT.NS", "BAJFINANCE.NS", "TITAN.NS", "NESTLEIND.NS",
    "TATAMOTORS.NS", "ITC.NS", "HCLTECH.NS", "LTIM.NS", "ULTRACEMCO.NS",
    "ADANIENT.NS", "POWERGRID.NS", "NTPC.NS", "ONGC.NS", "SBIN.NS",
    "SUNPHARMA.NS", "DRREDDY.NS", "CIPLA.NS", "TECHM.NS", "GRASIM.NS",
]

_GREEN = "#2ca02c"
_RED   = "#d62728"
_BLUE  = "#1f77b4"
_GREY  = "#6c757d"


# ---------------------------------------------------------------------------
# Helper: fetch a single ticker's day-change data
# ---------------------------------------------------------------------------

def _day_change(symbol: str) -> dict:
    """Return {symbol, name, price, change_pct, volume} or None on error."""
    try:
        t = yf.Ticker(symbol)
        info = t.info
        price = info.get("currentPrice") or info.get("regularMarketPrice")
        prev  = info.get("previousClose") or info.get("regularMarketPreviousClose")
        if not price or not prev:
            return None
        chg_pct = round((price - prev) / prev * 100, 2)
        return {
            "symbol": symbol,
            "name": (info.get("shortName") or symbol).replace(" NSE", "").strip(),
            "price": round(float(price), 2),
            "change_pct": chg_pct,
            "volume": info.get("regularMarketVolume", 0),
        }
    except Exception:
        return None


# ---------------------------------------------------------------------------
# Section 1 — Index Pulse
# ---------------------------------------------------------------------------

def _show_indices():
    st.subheader("Index Pulse")
    cols = st.columns(len(_INDICES))
    for col, (label, sym) in zip(cols, _INDICES.items()):
        try:
            t = yf.Ticker(sym)
            info = t.info
            price = info.get("regularMarketPrice") or info.get("currentPrice")
            prev  = info.get("regularMarketPreviousClose") or info.get("previousClose")
            if price and prev:
                chg = round(price - prev, 2)
                chg_pct = round(chg / prev * 100, 2)
                delta_str = f"{'+' if chg_pct >= 0 else ''}{chg_pct}%"
                col.metric(label, f"{price:,.2f}", delta_str)
            else:
                col.metric(label, "N/A", "—")
        except Exception:
            col.metric(label, "Error", "—")


# ---------------------------------------------------------------------------
# Section 2 — Sector Performance
# ---------------------------------------------------------------------------

def _show_sectors():
    st.subheader("Sector ETF Performance (Today)")
    sector_data: list[dict] = []
    for name, sym in _SECTOR_ETFS.items():
        row = _day_change(sym)
        if row:
            row["sector"] = name
            sector_data.append(row)

    if not sector_data:
        st.info("Sector ETF data temporarily unavailable.")
        return

    sector_data.sort(key=lambda x: x["change_pct"], reverse=True)

    names = [d["sector"] for d in sector_data]
    changes = [d["change_pct"] for d in sector_data]
    colors = [_GREEN if c >= 0 else _RED for c in changes]

    fig, ax = plt.subplots(figsize=(10, 3.5))
    bars = ax.barh(names, changes, color=colors, edgecolor="white", height=0.55)
    for bar, val in zip(bars, changes):
        label = f"{'+' if val >= 0 else ''}{val:.2f}%"
        x_pos = val + 0.02 if val >= 0 else val - 0.02
        ha = "left" if val >= 0 else "right"
        ax.text(x_pos, bar.get_y() + bar.get_height() / 2,
                label, va="center", ha=ha, fontsize=9, fontweight="bold",
                color=_GREEN if val >= 0 else _RED)
    ax.axvline(0, color="grey", linewidth=0.8, linestyle="--")
    ax.set_xlabel("Day Change (%)")
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.tick_params(left=False)
    ax.grid(axis="x", alpha=0.15)
    plt.tight_layout()
    st.pyplot(fig)
    plt.close(fig)


# ---------------------------------------------------------------------------
# Section 3 — Top Movers
# ---------------------------------------------------------------------------

def _show_movers():
    st.subheader("Top Movers — NSE Large Caps")

    with st.spinner("Fetching large-cap prices…"):
        results = []
        # Use yfinance batch download for speed
        try:
            data = yf.download(
                tickers=" ".join(_LARGE_CAPS),
                period="2d",
                interval="1d",
                group_by="ticker",
                auto_adjust=True,
                progress=False,
            )
            for sym in _LARGE_CAPS:
                try:
                    closes = data[sym]["Close"].dropna()
                    if len(closes) >= 2:
                        prev = float(closes.iloc[-2])
                        curr = float(closes.iloc[-1])
                        chg  = round((curr - prev) / prev * 100, 2)
                        name = sym.replace(".NS", "")
                        results.append({"symbol": sym, "name": name,
                                        "price": round(curr, 2), "change_pct": chg})
                except Exception:
                    continue
        except Exception:
            st.warning("Batch price fetch unavailable. Showing cached data.")
            return

    if not results:
        st.info("No mover data available at this time.")
        return

    results.sort(key=lambda x: x["change_pct"], reverse=True)
    gainers = results[:5]
    losers  = results[-5:][::-1]

    col_g, col_l = st.columns(2)

    with col_g:
        st.markdown("**Top 5 Gainers**")
        for r in gainers:
            st.markdown(
                f"<div style='display:flex;justify-content:space-between;"
                f"background:#e8f5e9;border-radius:6px;padding:6px 12px;margin-bottom:4px;'>"
                f"<span><b>{r['name']}</b></span>"
                f"<span style='color:{_GREEN};font-weight:700;'>"
                f"&#x25B2; +{r['change_pct']}%</span>"
                f"<span style='color:#555;'>&#x20B9;{r['price']:,.2f}</span>"
                f"</div>",
                unsafe_allow_html=True,
            )

    with col_l:
        st.markdown("**Top 5 Losers**")
        for r in losers:
            st.markdown(
                f"<div style='display:flex;justify-content:space-between;"
                f"background:#ffebee;border-radius:6px;padding:6px 12px;margin-bottom:4px;'>"
                f"<span><b>{r['name']}</b></span>"
                f"<span style='color:{_RED};font-weight:700;'>"
                f"&#x25BC; {r['change_pct']}%</span>"
                f"<span style='color:#555;'>&#x20B9;{r['price']:,.2f}</span>"
                f"</div>",
                unsafe_allow_html=True,
            )


# ---------------------------------------------------------------------------
# Section 4 — Quick Stock Lookup
# ---------------------------------------------------------------------------

def _show_lookup():
    st.divider()
    st.subheader("Quick Stock Lookup")
    st.caption("Type an NSE symbol to get an instant snapshot — no full pipeline needed.")

    with st.form("lookup_form"):
        sym_input = st.text_input(
            "NSE / BSE Symbol",
            placeholder="e.g. RELIANCE.NS  or  TCS.NS",
        )
        submitted = st.form_submit_button("Lookup", type="primary")

    if submitted and sym_input.strip():
        sym = sym_input.strip().upper()
        with st.spinner(f"Fetching {sym}…"):
            try:
                t    = yf.Ticker(sym)
                info = t.info
                price = info.get("currentPrice") or info.get("regularMarketPrice")
                prev  = info.get("previousClose") or info.get("regularMarketPreviousClose")

                if not price:
                    st.error(f"No data found for `{sym}`. Check the symbol and try again.")
                    return

                chg_pct = round((price - prev) / prev * 100, 2) if prev else 0.0
                color   = _GREEN if chg_pct >= 0 else _RED
                arrow   = "▲" if chg_pct >= 0 else "▼"

                st.markdown(
                    f"<div style='background:#f8f9fa;border-radius:10px;padding:16px 24px;"
                    f"border-left:4px solid {color};margin-bottom:12px;'>"
                    f"<div style='font-size:20px;font-weight:700;'>"
                    f"{info.get('longName', sym)}</div>"
                    f"<div style='font-size:28px;font-weight:800;'>&#x20B9;{price:,.2f} "
                    f"<span style='font-size:18px;color:{color};'>"
                    f"{arrow} {'+' if chg_pct>=0 else ''}{chg_pct}%</span></div>"
                    f"<div style='font-size:13px;color:#666;margin-top:4px;'>"
                    f"{info.get('sector','')}"
                    f"{' · ' + info.get('industry','') if info.get('industry') else ''}</div>"
                    f"</div>",
                    unsafe_allow_html=True,
                )

                c1, c2, c3, c4 = st.columns(4)
                c1.metric("P/E (TTM)",     f"{info.get('trailingPE', 'N/A')}")
                c2.metric("P/B",           f"{info.get('priceToBook', 'N/A')}")
                c3.metric("ROE",
                    f"{round(info.get('returnOnEquity',0)*100,1)}%"
                    if info.get("returnOnEquity") else "N/A")
                c4.metric("Div Yield",
                    f"{round(info.get('dividendYield',0)*100,2)}%"
                    if info.get("dividendYield") else "N/A")

                w1, w2 = st.columns(2)
                w1.metric("52-Wk High", f"₹{info.get('fiftyTwoWeekHigh','N/A')}")
                w2.metric("52-Wk Low",  f"₹{info.get('fiftyTwoWeekLow','N/A')}")

                # Mini price chart (1 month)
                hist = t.history(period="1mo")
                if not hist.empty:
                    prices = hist["Close"].tolist()
                    fig, ax = plt.subplots(figsize=(9, 2.5))
                    ax.plot(range(len(prices)), prices, color=color, linewidth=2)
                    ax.fill_between(range(len(prices)), prices, alpha=0.1, color=color)
                    ax.set_title(f"{sym} — 1-Month Price", fontsize=11, fontweight="bold")
                    ax.yaxis.set_major_formatter(
                        mticker.FuncFormatter(lambda x, _: f"₹{x:,.0f}")
                    )
                    ax.spines[["top", "right"]].set_visible(False)
                    ax.grid(True, alpha=0.2)
                    plt.tight_layout()
                    st.pyplot(fig)
                    plt.close(fig)

            except Exception as exc:
                st.error(f"Lookup error: {exc}")


# ---------------------------------------------------------------------------
# Main entry
# ---------------------------------------------------------------------------

def show() -> None:
    st.title("Live Market")
    st.caption(
        "Real-time NSE/BSE data via Yahoo Finance — refreshes on every page load. "
        "Prices may be delayed up to 15 minutes."
    )

    with st.spinner("Loading index data…"):
        _show_indices()

    st.divider()

    col_left, col_right = st.columns([3, 2])
    with col_left:
        with st.spinner("Loading sector performance…"):
            _show_sectors()
    with col_right:
        pass  # top movers below (needs full width)

    st.divider()
    with st.spinner("Loading top movers…"):
        _show_movers()

    _show_lookup()
