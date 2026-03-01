"""
Research Skills & Commands screen.

Provides pre-built one-click research templates ("skills") that craft
specialist prompts and send them through the existing LangGraph pipeline.
The human-review interrupt is answered automatically with skill-specific
instructions so analysts get a focused result in one click.

Skills available:
  1. Quick Fundamental Snapshot  — 60 s,  2-paragraph verdict
  2. Full Equity Report          — 90 s,  standard 7-section report
  3. Peer Group Comparison       — 120 s, side-by-side 2–3 companies
  4. Dividend Income Analysis    — 75 s,  yield, payout, growth, sustainability
  5. Risk Audit                  — 75 s,  comprehensive risk deep-dive
  6. Analyst & Institutional View— 60 s,  broker consensus + holder breakdown

Slash commands (typed into the command bar):
  /quick  SYMBOL          → Quick Fundamental Snapshot
  /report SYMBOL          → Full Equity Report
  /compare SYM1 SYM2 SYM3 → Peer Group Comparison
  /dividend SYMBOL        → Dividend Income Analysis
  /risk SYMBOL            → Risk Audit
  /analyst SYMBOL         → Analyst & Institutional View
"""

from __future__ import annotations

import time
import base64

import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000/api/v1"

# ---------------------------------------------------------------------------
# Skill definitions
# ---------------------------------------------------------------------------

SKILLS: list[dict] = [
    {
        "id": "quick",
        "icon": "⚡",
        "name": "Quick Snapshot",
        "tagline": "60-second fundamental verdict",
        "color": "#e3f2fd",
        "border": "#1f77b4",
        "est": "~45 s",
        "inputs": [
            {"key": "company", "label": "Company name or NSE symbol", "placeholder": "e.g. Reliance Industries"},
        ],
        "prompt": (
            "Give me a quick 2-paragraph fundamental snapshot of {company}. "
            "Cover: current price vs 52-week range, P/E vs sector average, ROE, D/E, "
            "one-line revenue trend, and a single BUY / HOLD / SELL verdict with justification. "
            "Be concise — no full DCF needed."
        ),
        "resume": (
            "Provide a brief 2-paragraph snapshot. Skip DCF. "
            "Focus on valuation vs sector, one key strength, and one key risk. "
            "End with a single BUY / HOLD / SELL line."
        ),
    },
    {
        "id": "report",
        "icon": "📋",
        "name": "Full Equity Report",
        "tagline": "Complete 7-section research report",
        "color": "#e8f5e9",
        "border": "#2ca02c",
        "est": "~90 s",
        "inputs": [
            {"key": "company", "label": "Company name or NSE symbol", "placeholder": "e.g. HDFC Bank"},
            {"key": "focus", "label": "Optional focus area", "placeholder": "e.g. focus on retail banking growth"},
        ],
        "prompt": (
            "Generate a comprehensive equity research report on {company}. "
            "{focus_line}"
            "Include all sections: Executive Summary with rating, Investment Thesis, "
            "Financial Analysis with ratio table, Peer Comparison, News Sentiment, "
            "Key Risks, and Conclusion."
        ),
        "resume": (
            "{focus_line}Proceed with a full, detailed 7-section report. "
            "Use Indian currency formatting (₹ X,XX,XXX Cr). "
            "Include DCF narrative and clear BUY / HOLD / SELL conviction level."
        ),
    },
    {
        "id": "compare",
        "icon": "⚖️",
        "name": "Peer Comparison",
        "tagline": "Side-by-side metrics for 2–3 companies",
        "color": "#fff3e0",
        "border": "#ff7f0e",
        "est": "~120 s",
        "inputs": [
            {"key": "company1", "label": "Company 1", "placeholder": "e.g. TCS"},
            {"key": "company2", "label": "Company 2", "placeholder": "e.g. Infosys"},
            {"key": "company3", "label": "Company 3 (optional)", "placeholder": "e.g. Wipro"},
        ],
        "prompt": (
            "Compare {company1} vs {company2}{company3_part} on: "
            "valuation (P/E, P/B, EV/EBITDA), financial health (ROE, D/E, margins), "
            "revenue growth, news sentiment, and relative investment attractiveness. "
            "Produce a clear winner ranking with justification."
        ),
        "resume": (
            "Focus the comparison on: valuation multiples, profitability quality, "
            "balance sheet strength, and sentiment. "
            "Produce a concise metrics table and a ranked investment preference list."
        ),
    },
    {
        "id": "dividend",
        "icon": "💰",
        "name": "Dividend Analysis",
        "tagline": "Yield, payout history & sustainability",
        "color": "#fce4ec",
        "border": "#e91e63",
        "est": "~75 s",
        "inputs": [
            {"key": "company", "label": "Company name or NSE symbol", "placeholder": "e.g. ITC"},
        ],
        "prompt": (
            "Analyse {company} as a dividend income investment. "
            "Specifically cover: current dividend yield vs historical average, "
            "5-year dividend CAGR, payout ratio vs free cash flow, "
            "balance sheet capacity to sustain dividends, "
            "ex-dividend dates, and whether the dividend is safe / at risk. "
            "Rate the stock as Income Buy, Moderate Income, or Avoid for income investors."
        ),
        "resume": (
            "Focus exclusively on dividend sustainability. "
            "Fetch and use dividend history data. "
            "Assess: yield trend, payout ratio vs FCF, D/E headroom, "
            "and give an Income Buy / Moderate Income / Avoid verdict."
        ),
    },
    {
        "id": "risk",
        "icon": "🛡️",
        "name": "Risk Audit",
        "tagline": "Comprehensive risk identification & rating",
        "color": "#ede7f6",
        "border": "#9c27b0",
        "est": "~75 s",
        "inputs": [
            {"key": "company", "label": "Company name or NSE symbol", "placeholder": "e.g. Adani Enterprises"},
        ],
        "prompt": (
            "Perform a comprehensive risk audit of {company}. "
            "Identify and rate each risk as High / Medium / Low across: "
            "1. Financial risks (leverage, liquidity, covenant risk) "
            "2. Business / competitive risks (market share, pricing power) "
            "3. Regulatory & legal risks (SEBI, RBI, GST, antitrust) "
            "4. Management & governance risks (promoter pledging, related-party transactions) "
            "5. Macro & sector risks (interest rates, commodity prices, INR) "
            "6. ESG risks (environmental liabilities, labour). "
            "Summarise with an Overall Risk Rating: Low / Moderate / High / Very High."
        ),
        "resume": (
            "This is a risk-focused audit. "
            "Do NOT provide a BUY/HOLD/SELL recommendation. "
            "Focus entirely on identifying, rating, and explaining risks. "
            "Format as a structured risk register with rating, description, and mitigation for each risk."
        ),
    },
    {
        "id": "analyst",
        "icon": "🏦",
        "name": "Analyst & Institutional View",
        "tagline": "Broker consensus + holder breakdown",
        "color": "#e0f7fa",
        "border": "#00bcd4",
        "est": "~60 s",
        "inputs": [
            {"key": "company", "label": "Company name or NSE symbol", "placeholder": "e.g. ICICI Bank"},
        ],
        "prompt": (
            "Analyse the analyst and institutional perspective on {company}. "
            "Cover: broker buy/hold/sell consensus with counts and percentages, "
            "mean target price vs current price (implied upside/downside), "
            "top 10 institutional holders and their % of float, "
            "top mutual fund holders, "
            "recent changes in institutional ownership (buying vs selling trend), "
            "and what the smart money positioning implies about the stock outlook."
        ),
        "resume": (
            "Use the analyst recommendations tool and institutional holders tool. "
            "Focus on: consensus vs current price, implied upside, "
            "institutional ownership trend (accumulation vs distribution), "
            "and conclude with what institutional positioning suggests for the stock."
        ),
    },
]

# ---------------------------------------------------------------------------
# Slash command parser
# ---------------------------------------------------------------------------

_COMMAND_MAP = {
    "/quick":    "quick",
    "/report":   "report",
    "/compare":  "compare",
    "/dividend": "dividend",
    "/risk":     "risk",
    "/analyst":  "analyst",
}


def _parse_slash(text: str) -> tuple[str | None, list[str]]:
    """
    Parse '/command arg1 arg2 ...' → (skill_id, [args]).
    Returns (None, []) if not a valid slash command.
    """
    parts = text.strip().split()
    if not parts or not parts[0].startswith("/"):
        return None, []
    cmd = parts[0].lower()
    skill_id = _COMMAND_MAP.get(cmd)
    return skill_id, parts[1:]


# ---------------------------------------------------------------------------
# Prompt builder
# ---------------------------------------------------------------------------

def _build_prompts(skill: dict, form_values: dict) -> tuple[str, str]:
    """Return (initial_message, resume_value) with form values interpolated."""
    company  = form_values.get("company", "")
    company1 = form_values.get("company1", "")
    company2 = form_values.get("company2", "")
    company3 = form_values.get("company3", "").strip()
    focus    = form_values.get("focus", "").strip()

    focus_line    = f"Analyst focus: {focus}. " if focus else ""
    company3_part = f" vs {company3}" if company3 else ""

    msg = (
        skill["prompt"]
        .replace("{company}", company)
        .replace("{company1}", company1)
        .replace("{company2}", company2)
        .replace("{company3_part}", company3_part)
        .replace("{focus_line}", focus_line)
    )
    resume = (
        skill["resume"]
        .replace("{focus_line}", focus_line)
    )
    return msg, resume


# ---------------------------------------------------------------------------
# API call with auto-resume
# ---------------------------------------------------------------------------

def _run_skill(message: str, resume_value: str) -> dict | None:
    """
    Call /chat, auto-answer any human-review interrupt with the skill's
    resume instruction, and return the final complete response dict.
    """
    headers = {"Authorization": f"Bearer {st.session_state.token}"}

    # Step 1 — start the pipeline
    r1 = requests.post(
        f"{API_URL}/chat",
        json={"message": message},
        headers=headers,
        timeout=180,
    )
    if r1.status_code != 200:
        st.error(f"API error {r1.status_code}: {r1.text}")
        return None

    data1 = r1.json()

    # Step 2 — auto-resume if interrupted (human_review_node)
    if data1.get("status") == "interrupted":
        thread_id = data1["thread_id"]
        r2 = requests.post(
            f"{API_URL}/chat",
            json={"thread_id": thread_id, "resume_value": resume_value},
            headers=headers,
            timeout=180,
        )
        if r2.status_code != 200:
            st.error(f"API error on resume {r2.status_code}: {r2.text}")
            return None
        return r2.json()

    return data1  # already complete (edge case)


# ---------------------------------------------------------------------------
# Result renderer
# ---------------------------------------------------------------------------

def _render_result(data: dict) -> None:
    if not data or data.get("status") != "complete":
        st.warning("Analysis did not complete successfully.")
        return

    report = data.get("response", "")
    charts = data.get("charts", {})

    if report:
        st.markdown("---")
        st.markdown(report)

    if charts:
        st.markdown("---")
        st.subheader("Charts")
        chart_cols = st.columns(min(len(charts), 2))
        for i, (name, b64) in enumerate(charts.items()):
            with chart_cols[i % 2]:
                st.image(base64.b64decode(b64), use_container_width=True,
                         caption=name.replace("_", " ").title())

    if report:
        st.success("Report auto-saved to your account. View it on the Reports page.")


# ---------------------------------------------------------------------------
# Skill card renderer
# ---------------------------------------------------------------------------

def _skill_card(skill: dict) -> None:
    st.markdown(
        f"""
        <div style="background:{skill['color']};border-left:4px solid {skill['border']};
                    border-radius:8px;padding:14px 18px;margin-bottom:2px;">
          <div style="font-size:22px;display:inline;">{skill['icon']}</div>
          <span style="font-size:16px;font-weight:700;margin-left:8px;">{skill['name']}</span>
          <span style="font-size:12px;color:#555;margin-left:10px;">({skill['est']})</span>
          <div style="font-size:13px;color:#333;margin-top:4px;">{skill['tagline']}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


# ---------------------------------------------------------------------------
# Skill form renderer
# ---------------------------------------------------------------------------

def _skill_form(skill: dict) -> dict | None:
    """Render input form for a skill. Returns form_values dict or None."""
    with st.form(f"skill_form_{skill['id']}"):
        values: dict = {}
        for inp in skill["inputs"]:
            values[inp["key"]] = st.text_input(
                inp["label"], placeholder=inp["placeholder"]
            )
        submitted = st.form_submit_button(
            f"Run  {skill['icon']}  {skill['name']}", type="primary"
        )
        if submitted:
            # Validate required fields
            required = [i for i in skill["inputs"] if "optional" not in i.get("label","").lower()
                        and "Optional" not in i.get("label","")]
            # company1/company2 are always required for compare
            if skill["id"] == "compare":
                if not values.get("company1") or not values.get("company2"):
                    st.error("Please enter at least two companies to compare.")
                    return None
            else:
                if not values.get("company"):
                    st.error("Please enter a company name or symbol.")
                    return None
            return values
    return None


# ---------------------------------------------------------------------------
# Main page
# ---------------------------------------------------------------------------

def show() -> None:
    st.title("Research Skills")
    st.caption(
        "One-click AI-powered research templates. Each skill crafts a specialist prompt, "
        "runs the full data pipeline, auto-confirms the company, and returns a focused report."
    )

    # ---- Slash command bar -------------------------------------------------
    with st.expander("Slash Commands (advanced)", expanded=False):
        st.markdown(
            """
            Type a command and press **Run Command** to trigger a skill instantly:

            | Command | Example | Description |
            |---|---|---|
            | `/quick COMPANY` | `/quick Reliance Industries` | Quick Snapshot |
            | `/report COMPANY` | `/report HDFC Bank` | Full Equity Report |
            | `/compare C1 C2 C3` | `/compare TCS Infosys Wipro` | Peer Comparison |
            | `/dividend COMPANY` | `/dividend ITC` | Dividend Analysis |
            | `/risk COMPANY` | `/risk Adani Enterprises` | Risk Audit |
            | `/analyst COMPANY` | `/analyst ICICI Bank` | Analyst View |
            """
        )
        with st.form("slash_form"):
            cmd_input = st.text_input(
                "Command",
                placeholder="/quick Reliance Industries",
                label_visibility="collapsed",
            )
            run_cmd = st.form_submit_button("Run Command", type="primary")

        if run_cmd and cmd_input.strip():
            skill_id, args = _parse_slash(cmd_input)
            if not skill_id or not args:
                st.error(
                    "Unrecognised command. Use `/quick`, `/report`, `/compare`, "
                    "`/dividend`, `/risk`, or `/analyst` followed by company name(s)."
                )
            else:
                skill = next(s for s in SKILLS if s["id"] == skill_id)
                # Map positional args to form values
                if skill_id == "compare":
                    fv = {"company1": args[0] if len(args) > 0 else "",
                          "company2": args[1] if len(args) > 1 else "",
                          "company3": args[2] if len(args) > 2 else "",
                          "focus": ""}
                else:
                    fv = {"company": " ".join(args), "focus": ""}

                message, resume_val = _build_prompts(skill, fv)
                _execute_skill(skill, message, resume_val)

    st.markdown("---")

    # ---- Skill selector -----------------------------------------------------
    skill_names = [f"{s['icon']}  {s['name']}" for s in SKILLS]
    selected_idx = st.radio(
        "Choose a Research Skill",
        range(len(SKILLS)),
        format_func=lambda i: skill_names[i],
        horizontal=True,
        label_visibility="visible",
    )
    skill = SKILLS[selected_idx]

    st.markdown("")
    _skill_card(skill)
    st.markdown("")

    # ---- Skill description --------------------------------------------------
    with st.expander("What this skill does", expanded=False):
        st.markdown(f"**Estimated time:** {skill['est']}")
        st.markdown(
            "This skill will:\n"
            "1. Send a specialist prompt to the AI pipeline\n"
            "2. Fetch real-time financial data via the MCP Financial Server\n"
            "3. Auto-confirm company identification (no manual review step)\n"
            "4. Run the full 6-agent analysis with skill-specific instructions\n"
            "5. Display the report and charts below\n"
            "6. Auto-save the report to your account"
        )

    # ---- Form ---------------------------------------------------------------
    form_values = _skill_form(skill)
    if form_values is not None:
        message, resume_val = _build_prompts(skill, form_values)
        _execute_skill(skill, message, resume_val)


# ---------------------------------------------------------------------------
# Execution with spinner and result display
# ---------------------------------------------------------------------------

def _execute_skill(skill: dict, message: str, resume_val: str) -> None:
    with st.spinner(
        f"{skill['icon']} Running {skill['name']} — fetching data and analysing… "
        f"({skill['est']})"
    ):
        try:
            result = _run_skill(message, resume_val)
        except requests.exceptions.Timeout:
            st.error(
                "Request timed out (180 s). The analysis may still be running. "
                "Check the Reports page in a moment."
            )
            return
        except requests.exceptions.ConnectionError:
            st.error(
                "Cannot reach the backend API. "
                "Ensure `uvicorn src.api.main:app --port 8000` is running."
            )
            return

    if result:
        _render_result(result)
