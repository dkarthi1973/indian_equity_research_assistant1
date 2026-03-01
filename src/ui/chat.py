"""
Chat / Analysis page.

Handles:
  - New research requests
  - Human-in-the-loop interrupt (analyst review step)
  - Chart display embedded in responses
"""

import base64

import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000/api/v1"


def show():
    st.title("Chat / Analysis")
    st.caption(
        "Ask e.g. *'Analyse Reliance Industries Q4 2024'* or "
        "*'Compare TCS, Infosys, and Wipro financials'*"
    )

    # Initialise session state keys
    for key, default in [
        ("messages", []),
        ("chat_thread_id", None),
        ("chat_status", None),
        ("chat_question", None),
    ]:
        if key not in st.session_state:
            st.session_state[key] = default

    # Display conversation history
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
            # Display charts embedded in assistant messages
            for chart_b64 in message.get("charts", {}).values():
                st.image(base64.b64decode(chart_b64), use_container_width=True)

    # ------------------------------------------------------------------
    # Human-in-the-loop interrupt handler
    # ------------------------------------------------------------------
    if st.session_state.chat_status == "interrupted":
        st.divider()
        st.info(
            "**AI Analyst Review Required**\n\n"
            + (st.session_state.chat_question or "Please provide your input.")
        )
        with st.form("hitl_form"):
            human_input = st.text_area(
                "Your response:",
                placeholder="Leave blank to proceed with default analysis, or add specific focus areas...",
                height=100,
            )
            if st.form_submit_button("Continue Analysis", type="primary"):
                _send_message(human_input or "", is_resume=True)
                st.rerun()
        return  # don't show chat input while waiting for analyst

    # ------------------------------------------------------------------
    # Normal chat input
    # ------------------------------------------------------------------
    if prompt := st.chat_input("Enter your research request..."):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)
        _send_message(prompt, is_resume=False)
        st.rerun()


def _send_message(content: str, is_resume: bool):
    """Call the /chat API and update session state."""
    headers = {"Authorization": f"Bearer {st.session_state.token}"}

    if is_resume:
        payload = {
            "thread_id": st.session_state.chat_thread_id,
            "resume_value": content,
        }
    else:
        payload = {"message": content}

    with st.spinner("Analysing — fetching data via MCP server, running AI pipeline... (30-90 s)"):
        try:
            response = requests.post(
                f"{API_URL}/chat",
                json=payload,
                headers=headers,
                timeout=180,
            )
        except requests.exceptions.Timeout:
            st.error("Request timed out. The analysis is still running — please wait and refresh.")
            return
        except requests.exceptions.ConnectionError:
            st.error(
                "Cannot reach the backend API. "
                "Make sure `uvicorn src.api.main:app --port 8000` is running."
            )
            return

    if response.status_code != 200:
        st.error(f"API error {response.status_code}: {response.text}")
        return

    data = response.json()
    st.session_state.chat_thread_id = data.get("thread_id")
    st.session_state.chat_status = data.get("status")

    if data["status"] == "interrupted":
        st.session_state.chat_question = data.get("question", "")
        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": (
                    "Data retrieval complete. "
                    "Please review the summary above and confirm your analysis focus."
                ),
                "charts": {},
            }
        )

    elif data["status"] == "complete":
        st.session_state.chat_question = None
        report = data.get("response", "")
        charts = data.get("charts", {})
        st.session_state.messages.append(
            {"role": "assistant", "content": report, "charts": charts}
        )
