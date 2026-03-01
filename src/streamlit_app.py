
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import streamlit as st
from src.ui import login, dashboard, chat, reports, help as help_page, market, skills

st.set_page_config(
    page_title="Indian Equity Research Assistant",
    page_icon="📈",
    layout="wide",
)

# Sidebar navigation groups
_NAV = {
    "Market": [
        ("🏠  Dashboard",        "Dashboard"),
        ("📡  Live Market",      "Live Market"),
    ],
    "Research": [
        ("💬  Chat / Analysis",  "Chat/Analysis"),
        ("🎯  Research Skills",  "Research Skills"),
    ],
    "Library": [
        ("📄  Reports",          "Reports"),
    ],
    "Support": [
        ("❓  Help",             "Help"),
    ],
}


def _flat_pages() -> list[str]:
    return [page for group in _NAV.values() for _, page in group]


def main():
    if "token" not in st.session_state:
        st.session_state.token = None

    if st.session_state.token is None:
        login.show()
        return

    # --- Sidebar ------------------------------------------------------------
    st.sidebar.title("📈 Equity Research")
    st.sidebar.markdown("---")

    # Build a flat labelled list for the radio
    all_labels = [lbl for group in _NAV.values() for lbl, _ in group]
    all_pages  = _flat_pages()

    # Group headers as disabled separators
    options_display: list[str] = []
    for group_name, items in _NAV.items():
        options_display.append(f"── {group_name} ──")
        for lbl, _ in items:
            options_display.append(lbl)

    # Use a plain radio that skips separator lines via index arithmetic
    selected_label = st.sidebar.radio(
        "Navigation",
        all_labels,
        label_visibility="collapsed",
    )

    # Map label → page id
    page = next(
        (p for lbl, p in [(l, p) for group in _NAV.values() for l, p in group]
         if lbl == selected_label),
        "Dashboard",
    )

    st.sidebar.markdown("---")
    st.sidebar.caption("AI-Powered Indian Equity Research Assistant")

    # --- Route ---------------------------------------------------------------
    if page == "Dashboard":
        dashboard.show()
    elif page == "Chat/Analysis":
        chat.show()
    elif page == "Research Skills":
        skills.show()
    elif page == "Live Market":
        market.show()
    elif page == "Reports":
        reports.show()
    elif page == "Help":
        help_page.show()

if __name__ == "__main__":
    main()
