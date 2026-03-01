"""
Dashboard page — shows market summary, live watchlist, and saved reports.
"""

import yfinance as yf
import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000/api/v1"

_INDEX_MAP = {
    "NIFTY 50":   "^NSEI",
    "SENSEX":     "^BSESN",
    "NIFTY Bank": "^NSEBANK",
}


def _live_index_metric(col, label: str, symbol: str) -> None:
    """Fetch and display a live index metric card."""
    try:
        info = yf.Ticker(symbol).info
        price = info.get("regularMarketPrice") or info.get("currentPrice")
        prev  = info.get("regularMarketPreviousClose") or info.get("previousClose")
        if price and prev:
            chg_pct = round((price - prev) / prev * 100, 2)
            delta   = f"{'+' if chg_pct >= 0 else ''}{chg_pct}%"
            col.metric(label, f"{price:,.2f}", delta)
        else:
            col.metric(label, "N/A", "—")
    except Exception:
        col.metric(label, "—", "—")


def show():
    st.title("Dashboard")

    headers = {"Authorization": f"Bearer {st.session_state.token}"}

    col_left, col_right = st.columns([3, 2])

    # ------------------------------------------------------------------
    # Market Summary — live data via yfinance
    # ------------------------------------------------------------------
    with col_left:
        st.subheader("Market Summary")
        m1, m2, m3 = st.columns(3)
        _live_index_metric(m1, "NIFTY 50",   "^NSEI")
        _live_index_metric(m2, "SENSEX",     "^BSESN")
        _live_index_metric(m3, "NIFTY Bank", "^NSEBANK")

        st.divider()

        # ------------------------------------------------------------------
        # Saved Reports
        # ------------------------------------------------------------------
        st.subheader("Recent Research Reports")
        response = requests.get(f"{API_URL}/reports", headers=headers)
        if response.status_code == 200:
            reports = response.json()
            if reports:
                for report in reports[-10:][::-1]:  # latest 10, newest first
                    if st.button(f"📄 {report['title']}", key=f"report_{report['id']}"):
                        st.session_state.selected_report = report
                        st.rerun()
            else:
                st.info("No reports yet. Use the Chat/Analysis page to generate one.")
        else:
            st.error("Failed to load reports from the API.")

    # ------------------------------------------------------------------
    # Watchlist
    # ------------------------------------------------------------------
    with col_right:
        st.subheader("My Watchlist")
        response = requests.get(f"{API_URL}/watchlist", headers=headers)
        if response.status_code == 200:
            watchlist = response.json()
            if watchlist:
                for item in watchlist:
                    st.markdown(f"- `{item['stock_symbol']}`")
            else:
                st.info("Your watchlist is empty.")
        else:
            st.error("Failed to load watchlist.")

        st.divider()
        st.subheader("Add to Watchlist")
        with st.form("add_watchlist_form", clear_on_submit=True):
            symbol = st.text_input(
                "NSE Symbol",
                placeholder="e.g. RELIANCE.NS",
                help="Use Yahoo Finance format: SYMBOL.NS for NSE, SYMBOL.BO for BSE",
            )
            if st.form_submit_button("Add Symbol"):
                if symbol.strip():
                    r = requests.post(
                        f"{API_URL}/watchlist",
                        headers=headers,
                        json={"stock_symbol": symbol.strip().upper()},
                    )
                    if r.status_code == 200:
                        st.success(f"Added {symbol.upper()} to watchlist.")
                        st.rerun()
                    else:
                        st.error(f"Failed to add: {r.text}")
                else:
                    st.warning("Please enter a symbol.")

        # Logout
        st.divider()
        if st.button("Logout", type="secondary"):
            st.session_state.token = None
            st.session_state.pop("messages", None)
            st.session_state.pop("chat_thread_id", None)
            st.session_state.pop("chat_status", None)
            st.rerun()
