"""
Help & User Guide page.

Provides a complete end-to-end walkthrough of the application from a user
perspective — account setup, live market data, research skills, running
analyses, reading reports, managing the watchlist, MCP architecture, and
exporting to PDF.
"""

import streamlit as st


# ---------------------------------------------------------------------------
# Palette / style helpers
# ---------------------------------------------------------------------------

_STEP_COLORS = ["#1f77b4", "#ff7f0e", "#2ca02c", "#d62728", "#9467bd", "#8c564b", "#e377c2"]


def _step_badge(number: int, label: str, color: str = "#1f77b4") -> None:
    st.markdown(
        f"""
        <div style="display:flex;align-items:center;gap:12px;margin-bottom:6px;">
          <div style="background:{color};color:white;border-radius:50%;
                      width:32px;height:32px;display:flex;align-items:center;
                      justify-content:center;font-weight:bold;font-size:15px;
                      flex-shrink:0;">{number}</div>
          <span style="font-size:17px;font-weight:600;">{label}</span>
        </div>
        """,
        unsafe_allow_html=True,
    )


def _info_card(icon: str, title: str, body: str, color: str = "#e8f4fd") -> None:
    st.markdown(
        f"""
        <div style="background:{color};border-radius:10px;padding:16px 20px;
                    margin-bottom:10px;border-left:4px solid #1f77b4;">
          <div style="font-size:22px;margin-bottom:4px;">{icon} <strong>{title}</strong></div>
          <div style="font-size:14px;color:#333;line-height:1.6;">{body}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def _agent_card(name: str, icon: str, description: str, output: str) -> None:
    st.markdown(
        f"""
        <div style="background:#f8f9fa;border-radius:8px;padding:14px 18px;
                    margin-bottom:8px;border:1px solid #dee2e6;">
          <div style="font-weight:700;font-size:15px;margin-bottom:4px;">{icon} {name}</div>
          <div style="font-size:13px;color:#495057;margin-bottom:6px;">{description}</div>
          <div style="font-size:12px;color:#6c757d;"><strong>Output:</strong> {output}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def _tool_card(name: str, args: str, description: str, returns: str, callers: str) -> None:
    st.markdown(
        f"""
        <div style="background:#f0f4ff;border-radius:8px;padding:14px 18px;
                    margin-bottom:10px;border-left:4px solid #4361ee;">
          <div style="font-family:monospace;font-weight:700;font-size:14px;
                      color:#2d3a8c;margin-bottom:4px;">{name}({args})</div>
          <div style="font-size:13px;color:#333;margin-bottom:6px;">{description}</div>
          <div style="font-size:12px;color:#6c757d;">
            <strong>Returns:</strong> {returns}<br/>
            <strong>Called by:</strong> {callers}
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def _skill_card(icon: str, name: str, trigger: str, description: str, color: str = "#e8f4fd") -> None:
    st.markdown(
        f"""
        <div style="background:{color};border-radius:10px;padding:16px 20px;
                    margin-bottom:10px;border:1px solid #dee2e6;">
          <div style="font-size:22px;display:inline;">{icon}</div>
          <strong style="font-size:15px;margin-left:6px;">{name}</strong>
          <code style="float:right;background:#fff;padding:2px 8px;
                       border-radius:4px;font-size:12px;">{trigger}</code>
          <div style="font-size:13px;color:#444;margin-top:8px;line-height:1.5;">{description}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


# ---------------------------------------------------------------------------
# Main page
# ---------------------------------------------------------------------------

def show() -> None:
    st.title("Help & User Guide")
    st.caption(
        "Everything you need to know about the AI-Powered Indian Equity Research Assistant."
    )

    # Top-level navigation tabs
    tabs = st.tabs([
        "Quick Start",
        "Step-by-Step Guide",
        "Live Market",
        "Research Skills",
        "Chat Examples",
        "Reading Results",
        "Watchlist & Reports",
        "Stock Symbols",
        "MCP & Pipeline",
        "FAQ",
    ])

    # -----------------------------------------------------------------------
    # TAB 1 — Quick Start
    # -----------------------------------------------------------------------
    with tabs[0]:
        st.subheader("Quick Start — Get your first report in 5 minutes")
        st.markdown("")

        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.markdown(
                """
                <div style="text-align:center;background:#e8f4fd;border-radius:12px;padding:20px;">
                  <div style="font-size:36px;">1</div>
                  <div style="font-size:28px;">👤</div>
                  <div style="font-weight:600;margin-top:8px;">Create Account</div>
                  <div style="font-size:13px;color:#555;margin-top:4px;">
                    Sign up on the Login page with any username &amp; password
                  </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
        with col2:
            st.markdown(
                """
                <div style="text-align:center;background:#fff3e0;border-radius:12px;padding:20px;">
                  <div style="font-size:36px;">2</div>
                  <div style="font-size:28px;">💬</div>
                  <div style="font-weight:600;margin-top:8px;">Go to Chat</div>
                  <div style="font-size:13px;color:#555;margin-top:4px;">
                    Open Chat/Analysis from the left sidebar
                  </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
        with col3:
            st.markdown(
                """
                <div style="text-align:center;background:#e8f5e9;border-radius:12px;padding:20px;">
                  <div style="font-size:36px;">3</div>
                  <div style="font-size:28px;">🔍</div>
                  <div style="font-weight:600;margin-top:8px;">Ask a Question</div>
                  <div style="font-size:13px;color:#555;margin-top:4px;">
                    Type your research request and wait ~60 s
                  </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
        with col4:
            st.markdown(
                """
                <div style="text-align:center;background:#fce4ec;border-radius:12px;padding:20px;">
                  <div style="font-size:36px;">4</div>
                  <div style="font-size:28px;">📄</div>
                  <div style="font-weight:600;margin-top:8px;">Read &amp; Export</div>
                  <div style="font-size:13px;color:#555;margin-top:4px;">
                    View the full report and download as PDF
                  </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

        st.markdown("---")
        st.subheader("What this tool offers")

        c1, c2, c3 = st.columns(3)
        with c1:
            _info_card(
                "📊", "Real-time Financial Data",
                "Fetches live prices, ratios (P/E, P/B, ROE, D/E), revenue, net income, "
                "and 3-month price history directly from NSE/BSE via Yahoo Finance.",
                "#e8f4fd",
            )
            _info_card(
                "📡", "Live Market Screen",
                "Index Pulse (NIFTY/SENSEX), Sector ETF performance chart, Top 5 Gainers "
                "&amp; Losers from 30 large-caps, and Quick Stock Lookup — no pipeline needed.",
                "#e8f4fd",
            )
        with c2:
            _info_card(
                "🤖", "AI-Powered Analysis",
                "Claude AI runs a 7-agent pipeline — data retrieval via MCP, financial "
                "modelling, peer comparison, news sentiment, chart generation, and a full "
                "research report.",
                "#e8f5e9",
            )
            _info_card(
                "🎯", "Research Skills",
                "Six pre-built skill templates — Quick Snapshot, Full Report, Peer Comparison, "
                "Dividend Analysis, Risk Profile, Analyst Consensus. One-click launch with "
                "slash commands.",
                "#e8f5e9",
            )
        with c3:
            _info_card(
                "🔄", "Human-in-the-Loop",
                "After data is fetched, you review which companies were identified and can "
                "add specific focus areas before the deep analysis runs.",
                "#fff3e0",
            )
            _info_card(
                "🔌", "MCP Architecture",
                "The financial data layer is exposed as a Model Context Protocol server "
                "(7 tools) that Claude calls autonomously — fully extensible without changing "
                "the agent pipeline.",
                "#fff3e0",
            )

        st.markdown("---")
        st.markdown("#### Application Screens at a Glance")
        nav_cols = st.columns(3)
        screens = [
            ("🏠 Dashboard", "Market summary, watchlist, saved reports"),
            ("💬 Chat / Analysis", "Full 7-agent AI research pipeline"),
            ("🎯 Research Skills", "Pre-built skill templates &amp; slash commands"),
            ("📡 Live Market", "Real-time NSE/BSE index, sectors, movers"),
            ("📄 Reports", "View and export saved reports as PDF"),
            ("❓ Help", "This guide"),
        ]
        for i, (name, desc) in enumerate(screens):
            with nav_cols[i % 3]:
                st.markdown(
                    f"<div style='background:#f8f9fa;border-radius:8px;padding:12px;"
                    f"margin-bottom:8px;border-left:3px solid #1f77b4;'>"
                    f"<strong>{name}</strong><br/>"
                    f"<span style='font-size:12px;color:#555;'>{desc}</span></div>",
                    unsafe_allow_html=True,
                )

        st.info(
            "**Typical analysis time:** 45 – 90 seconds for a single company. "
            "Multi-company comparisons take 90 – 150 seconds due to additional data fetching. "
            "Live Market and Quick Lookup are instantaneous (direct Yahoo Finance calls)."
        )

    # -----------------------------------------------------------------------
    # TAB 2 — Step-by-Step Guide
    # -----------------------------------------------------------------------
    with tabs[1]:
        st.subheader("End-to-End Walkthrough")

        _step_badge(1, "Create your account", _STEP_COLORS[0])
        st.markdown(
            """
            1. On the **Login** page, scroll to the **"Create a new account"** section.
            2. Enter a username and a strong password.
            3. Click **Sign Up**. You will see a success message.
            4. Log in immediately with the same credentials using the top login form.
            """
        )
        st.markdown("> **Tip:** Each user has their own private watchlist and saved reports.")

        st.markdown("---")
        _step_badge(2, "Explore the Dashboard", _STEP_COLORS[1])
        st.markdown(
            """
            After login you land on the **Dashboard** which shows:

            | Section | What it shows |
            |---|---|
            | Market Summary | NIFTY 50, SENSEX, NIFTY Bank — live prices and day change via Yahoo Finance |
            | Recent Research Reports | All reports you have previously generated (click to open) |
            | My Watchlist | Stocks you are tracking (add / view symbols) |

            Use the **sidebar on the left** to switch between pages.
            The sidebar is grouped into **Research**, **Market**, **Library**, and **Support** sections.
            """
        )

        st.markdown("---")
        _step_badge(3, "Check Live Market data (optional — no login needed beyond session)", _STEP_COLORS[2])
        st.markdown(
            """
            1. Click **Live Market** in the sidebar (under Market group).
            2. See the **Index Pulse** — NIFTY 50, SENSEX, NIFTY Bank, NIFTY IT live prices.
            3. See the **Sector ETF Performance** chart — 8 sectors colour-coded green/red.
            4. See **Top 5 Gainers & Losers** from 30 NSE large-caps.
            5. Use the **Quick Stock Lookup** form to get an instant snapshot of any stock.

            > **Note:** Live Market data is fetched directly from Yahoo Finance on every page load.
              No analysis pipeline runs — this is purely a market data view.
            """
        )

        st.markdown("---")
        _step_badge(4, "Use a Research Skill (quick one-click analysis)", _STEP_COLORS[3])
        st.markdown(
            """
            1. Click **Research Skills** in the sidebar (under Research group).
            2. Choose one of the 6 skill cards (e.g. **Quick Snapshot** or **Full Report**).
            3. Fill in the stock symbol (e.g. `RELIANCE.NS`).
            4. Click **Run Skill** — the pipeline runs automatically, skipping the manual review.

            > Skills auto-answer the human-in-the-loop review step so you get results faster.
              You can also use slash commands in the Chat page directly: `/quick RELIANCE.NS`
            """
        )

        st.markdown("---")
        _step_badge(5, "Start a custom analysis in Chat/Analysis", _STEP_COLORS[4])
        st.markdown(
            """
            1. Click **Chat/Analysis** in the sidebar.
            2. Type your research request in the chat box at the bottom.
            3. Press **Enter** (or click the send icon).
            4. A spinner appears — the system is fetching live market data (~15–30 s).
            """
        )
        st.code(
            "Example: Analyse Reliance Industries Q4 2024 performance",
            language="text",
        )

        st.markdown("---")
        _step_badge(6, "Review the AI's data retrieval (Human-in-the-Loop)", _STEP_COLORS[5])
        st.markdown(
            """
            Once data is fetched, the pipeline **pauses** and shows an analyst review panel:

            - **What you see:** The companies identified plus a price / sector summary.
            - **What you can do:**
              - Leave the text box **blank** and click **Continue Analysis** to proceed with
                the default deep-dive.
              - Or type a specific instruction such as:

            ```
            Focus on the Jio segment revenues and use a 10% discount rate for DCF.
            ```
            ```
            Exclude retail segment; focus on international business only.
            ```

            - Click **Continue Analysis** to resume the pipeline.
            """
        )
        st.warning(
            "Do not close the browser tab while the pipeline is running — "
            "the analysis will be lost."
        )

        st.markdown("---")
        _step_badge(7, "Read the full research report and export as PDF", _STEP_COLORS[6])
        st.markdown(
            """
            The assistant returns a **structured Markdown report** with:

            1. **Executive Summary** — BUY / HOLD / SELL recommendation with target price
            2. **Investment Thesis** — three key bullet points
            3. **Financial Analysis** — ratio table + DCF commentary
            4. **Peer Comparison** — side-by-side metrics table
            5. **News Sentiment** — Bullish / Bearish / Neutral per company
            6. **Key Risks** — numbered risk list
            7. **Conclusion & Rating** — final conviction level

            **Charts are displayed below the report** (price history, P/E comparison, Revenue vs Income).

            To export:
            1. Go to the **Reports** page.
            2. Click **Export PDF** — the PDF downloads automatically.
            """
        )

    # -----------------------------------------------------------------------
    # TAB 3 — Live Market
    # -----------------------------------------------------------------------
    with tabs[2]:
        st.subheader("Live Market — Real-Time NSE/BSE Data")
        st.markdown(
            "The **Live Market** screen provides real-time market data sourced directly from "
            "Yahoo Finance via `yfinance`. It is completely independent of the AI pipeline — "
            "no Anthropic API calls, no MCP server. Data refreshes on every page load."
        )
        st.info("Prices may be delayed up to 15 minutes per Yahoo Finance's data licence.")

        st.markdown("---")
        st.markdown("### Section 1 — Index Pulse")
        st.markdown(
            """
            Displays live metric cards for four major Indian indices:

            | Index | Symbol | What it tracks |
            |---|---|---|
            | NIFTY 50 | `^NSEI` | Top 50 NSE companies by market cap |
            | SENSEX | `^BSESN` | Top 30 BSE companies |
            | NIFTY Bank | `^NSEBANK` | Banking sector index |
            | NIFTY IT | `^CNXIT` | IT sector index |

            Each card shows the **current level** and the **day change %** (green = up, red = down).
            """
        )

        st.markdown("---")
        st.markdown("### Section 2 — Sector ETF Performance")
        st.markdown(
            """
            A horizontal bar chart showing today's performance of 8 sector ETFs:

            | Sector | ETF Symbol |
            |---|---|
            | IT | `NIFTYIT.NS` |
            | Banking | `BANKBEES.NS` |
            | Pharma | `PHARMABEES.NS` |
            | FMCG | `FMCGIETF.NS` |
            | Auto | `AUTOBEES.NS` |
            | Infra | `INFRABEES.NS` |
            | Metal | `METALIETF.NS` |
            | Energy | `ENERGYBEES.NS` |

            - Bars are **green** for positive day-change, **red** for negative.
            - The chart is sorted best-to-worst for easy scanning.
            - Percentage values are labelled on each bar.
            """
        )

        st.markdown("---")
        st.markdown("### Section 3 — Top Movers (NSE Large Caps)")
        st.markdown(
            """
            Fetches 2-day close prices for **30 NSE large-cap stocks** in a single batch call,
            then ranks them by day-change percentage:

            - **Top 5 Gainers** — green cards showing stock name, % gain, and price
            - **Top 5 Losers** — red cards showing stock name, % loss, and price

            The 30-stock universe includes:
            ```
            RELIANCE  TCS  HDFCBANK  INFY  ICICIBANK  KOTAKBANK  BHARTIARTL  WIPRO
            AXISBANK  MARUTI  HINDUNILVR  ASIANPAINT  BAJFINANCE  TITAN  NESTLEIND
            TATAMOTORS  ITC  HCLTECH  LTIM  ULTRACEMCO  ADANIENT  POWERGRID  NTPC
            ONGC  SBIN  SUNPHARMA  DRREDDY  CIPLA  TECHM  GRASIM
            ```
            """
        )

        st.markdown("---")
        st.markdown("### Section 4 — Quick Stock Lookup")
        st.markdown(
            """
            Enter any NSE or BSE symbol to get an **instant single-stock snapshot** —
            no research pipeline, no AI analysis. Just raw Yahoo Finance data.

            **What you see:**
            - Company name, live price, and day change % (colour-coded)
            - Sector and industry
            - P/E (TTM), P/B, ROE, Dividend Yield
            - 52-Week High and Low
            - 1-month price chart (mini line chart)

            **How to use:**
            1. Type a symbol (e.g. `RELIANCE.NS` or `TCS.NS`) in the "NSE / BSE Symbol" field.
            2. Click **Lookup**.
            3. Results appear immediately below the form.

            > Use this for a quick price check before running a full research analysis.
            """
        )

        st.markdown("---")
        st.markdown("### How Live Market Data Works")
        st.markdown(
            """
            ```
            Your Browser (Streamlit)
                    │
                    │ Page load / form submit
                    ▼
            market.py (src/ui/market.py)
                    │
                    │ yf.Ticker(symbol).info    ← single stock
                    │ yf.download(tickers, period="2d")  ← batch (30 stocks)
                    ▼
            Yahoo Finance API (via yfinance)
                    │  15-min delayed data
                    ▼
            Live charts and metric cards displayed in Streamlit
            ```

            - **No backend API call** is made for Live Market — Streamlit connects directly to Yahoo Finance.
            - **No authentication** is required to view Live Market data beyond the initial login.
            - Data is **never cached** — every page load fetches fresh data.
            """
        )

    # -----------------------------------------------------------------------
    # TAB 4 — Research Skills
    # -----------------------------------------------------------------------
    with tabs[3]:
        st.subheader("Research Skills & Slash Commands")
        st.markdown(
            "**Research Skills** are pre-built analysis templates that let you run structured "
            "equity research with a single click — no need to write prompts or manually answer "
            "the human-review step. Skills automatically instruct the AI on what to focus on."
        )

        st.markdown("---")
        st.markdown("### The 6 Available Skills")

        _skill_card("⚡", "Quick Snapshot", "/quick SYMBOL",
            "Delivers a concise 1-page summary: current price, P/E, ROE, revenue growth, "
            "and a one-paragraph investment synopsis. Best for a rapid first-look at a stock.",
            "#e8f4fd")
        _skill_card("📋", "Full Research Report", "/report SYMBOL",
            "Runs the complete 7-agent pipeline and produces a professional 7-section equity "
            "research report (Executive Summary → Conclusion) with charts and BUY/HOLD/SELL rating.",
            "#e8f5e9")
        _skill_card("⚖️", "Peer Comparison", "/compare SYMBOL1 vs SYMBOL2",
            "Compares two or more companies side-by-side on P/E, P/B, ROE, D/E, revenue "
            "growth, and profit margin. Produces a ranking with investment preference justification.",
            "#fff3e0")
        _skill_card("💰", "Dividend Analysis", "/dividend SYMBOL",
            "Deep-dives on dividend sustainability: yield history (5-year), payout ratio, "
            "dividend growth rate (CAGR), free cash flow coverage, and income investor outlook.",
            "#fce4ec")
        _skill_card("⚠️", "Risk Profile", "/risk SYMBOL",
            "Focused risk assessment: financial risks (leverage, liquidity), market risks "
            "(beta, sector cyclicality), regulatory risks, and ESG concerns. Provides a "
            "risk-adjusted investment view.",
            "#f3e5f5")
        _skill_card("🎯", "Analyst Consensus", "/analyst SYMBOL",
            "Aggregates broker analyst ratings (Strong Buy → Strong Sell), target price vs "
            "current price, implied upside %, and institutional holder breakdown. Best for "
            "understanding the market consensus.",
            "#e8f4fd")

        st.markdown("---")
        st.markdown("### How to Use Research Skills")

        col1, col2 = st.columns(2)
        with col1:
            st.markdown("#### Via the Research Skills Screen")
            st.markdown(
                """
                1. Click **Research Skills** in the left sidebar.
                2. Click the skill card you want to use.
                3. Fill in the form fields (stock symbol, optional peer symbol, etc.).
                4. Click **Run Skill**.
                5. The pipeline runs and results are displayed automatically.

                > The skill automatically answers the human-review interrupt with
                  the appropriate focus instruction — you do not need to confirm anything.
                """
            )
        with col2:
            st.markdown("#### Via Slash Commands in Chat")
            st.markdown(
                """
                Type a slash command directly in the **Chat/Analysis** page:

                ```
                /quick RELIANCE.NS
                ```
                ```
                /report TCS.NS
                ```
                ```
                /compare HDFCBANK.NS vs ICICIBANK.NS
                ```
                ```
                /dividend ITC.NS
                ```
                ```
                /risk ADANIENT.NS
                ```
                ```
                /analyst INFY.NS
                ```

                The chat input detects the slash prefix and routes to the
                appropriate skill automatically.
                """
            )

        st.markdown("---")
        st.markdown("### Slash Command Reference")
        st.markdown(
            """
            | Command | Parameters | Example | Description |
            |---|---|---|---|
            | `/quick` | `SYMBOL` | `/quick RELIANCE.NS` | Quick one-page snapshot |
            | `/report` | `SYMBOL` | `/report TCS.NS` | Full 7-section research report |
            | `/compare` | `SYMBOL1 vs SYMBOL2` | `/compare HDFC vs ICICI` | Peer comparison |
            | `/dividend` | `SYMBOL` | `/dividend ITC.NS` | Dividend sustainability analysis |
            | `/risk` | `SYMBOL` | `/risk ADANIENT.NS` | Risk profile assessment |
            | `/analyst` | `SYMBOL` | `/analyst INFY.NS` | Analyst consensus & targets |

            **Tips:**
            - Symbols should use Yahoo Finance format: `SYMBOL.NS` for NSE, `SYMBOL.BO` for BSE.
            - For `/compare`, write both symbols separated by `vs` (case-insensitive).
            - Slash commands in Chat skip the human-review step — they use the skill's preset focus.
            - You can still use Chat normally (without slash commands) for custom analysis with full human-review control.
            """
        )

        st.markdown("---")
        st.markdown("### How Skills Work Under the Hood")
        st.markdown(
            """
            ```
            User fills skill form / types slash command
                    │
                    ▼
            skills.py parses inputs and builds prompt + resume_value
                    │
                    │  POST /api/v1/chat { message: "<skill prompt>" }
                    ▼
            FastAPI → LangGraph pipeline starts
                    │
                    ▼
            [data_retrieval_agent] → MCP server fetches all financial data
                    │
                    ▼
            [human_review_node] ← interrupt()
                    │
                    │  Skill auto-sends resume_value immediately
                    │  POST /api/v1/chat { thread_id, resume_value: "<focus instruction>" }
                    ▼
            [financial_modeling_agent] → ... → [report_generation_agent]
                    │
                    ▼
            Result rendered in Research Skills screen (report + charts)
            ```

            Each skill injects a **preset resume_value** (focus instruction) that the downstream
            agents use instead of a human typing one. For example, the Dividend skill sends:
            *"Focus exclusively on dividend sustainability, payout ratio, free cash flow coverage,
            and the 5-year dividend growth trajectory."*
            """
        )

    # -----------------------------------------------------------------------
    # TAB 5 — Chat Examples
    # -----------------------------------------------------------------------
    with tabs[4]:
        st.subheader("Example Research Requests")
        st.markdown(
            "Copy any of the prompts below directly into the chat box. "
            "The AI understands natural language — you do not need to use exact phrasing."
        )

        # Single company
        st.markdown("#### Single Company Analysis")
        examples_single = [
            ("Analyse Reliance Industries Q4 2024", "Full financial analysis of Reliance with DCF, ratios, news sentiment."),
            ("Give me an equity research report on HDFC Bank", "Deep-dive on HDFC Bank with valuation, balance sheet, and risk assessment."),
            ("What is the valuation of Infosys?", "P/E, P/B, EV/EBITDA, and DCF estimate for Infosys."),
            ("Analyse TCS Q4 2024 performance", "TCS revenue, net income, margins, and analyst rating."),
            ("Research report on Wipro", "Full Wipro analysis including segment breakdown and peer comparison."),
        ]
        for prompt, desc in examples_single:
            with st.expander(f'"{prompt}"'):
                st.markdown(f"**What you get:** {desc}")
                st.code(prompt, language="text")

        st.markdown("#### Multi-Company Comparison")
        examples_multi = [
            ("Compare TCS, Infosys, and Wipro financials", "Side-by-side P/E, ROE, revenue growth, and investment ranking."),
            ("Compare HDFC Bank and ICICI Bank valuation", "Bank-specific metrics: NIM, GNPA, PCR, and relative valuation."),
            ("Which is better — Reliance or Bharti Airtel?", "Comparative analysis with investment preference ranking."),
            ("Compare Maruti Suzuki and Tata Motors", "Auto sector comparison with market share, margins, and outlook."),
        ]
        for prompt, desc in examples_multi:
            with st.expander(f'"{prompt}"'):
                st.markdown(f"**What you get:** {desc}")
                st.code(prompt, language="text")

        st.markdown("#### Focused / Thematic Queries")
        examples_focused = [
            ("Is Zomato a buy at current levels?", "Valuation vs growth, path to profitability, and BUY/HOLD/SELL rating."),
            ("Analyse the debt situation of Adani Enterprises", "Balance sheet deep-dive focused on leverage and debt-to-equity."),
            ("What are the key risks for IRCTC?", "Risk-focused report covering regulatory, competition, and valuation risks."),
            ("Explain the revenue breakdown of Asian Paints", "Segment analysis covering decorative, industrial, and international."),
        ]
        for prompt, desc in examples_focused:
            with st.expander(f'"{prompt}"'):
                st.markdown(f"**What you get:** {desc}")
                st.code(prompt, language="text")

        st.markdown("#### Slash Command Examples (Skill Shortcuts)")
        slash_examples = [
            ("/quick RELIANCE.NS", "Quick price + ratio + synopsis snapshot for Reliance."),
            ("/report TCS.NS", "Full 7-section research report on TCS."),
            ("/compare HDFCBANK.NS vs ICICIBANK.NS", "Head-to-head bank comparison."),
            ("/dividend ITC.NS", "ITC dividend yield, growth, and sustainability."),
            ("/risk ADANIENT.NS", "Adani Enterprises risk profile including leverage."),
            ("/analyst INFY.NS", "Analyst buy/hold/sell consensus and price target for Infosys."),
        ]
        for cmd, desc in slash_examples:
            with st.expander(f'"{cmd}"'):
                st.markdown(f"**What you get:** {desc}")
                st.code(cmd, language="text")

        st.markdown("---")
        st.markdown(
            "#### Human-in-the-Loop Focus Instructions\n"
            "When the review panel appears, you can type instructions like:"
        )
        hitl_examples = [
            "Focus on the Digital & Jio segment only.",
            "Use a 12% discount rate for DCF and a 3% terminal growth rate.",
            "Exclude the international business. India operations only.",
            "Focus on dividend yield and income potential — I am a long-term investor.",
            "Compare only with HDFC Bank. Ignore other peers.",
        ]
        for ex in hitl_examples:
            st.code(ex, language="text")

    # -----------------------------------------------------------------------
    # TAB 6 — Reading Results
    # -----------------------------------------------------------------------
    with tabs[5]:
        st.subheader("How to Read & Interpret the Output")

        # Recommendation
        with st.expander("BUY / HOLD / SELL Recommendation", expanded=True):
            col1, col2, col3 = st.columns(3)
            with col1:
                st.markdown(
                    """
                    <div style="background:#e8f5e9;border-radius:8px;padding:14px;text-align:center;">
                      <div style="font-size:28px;font-weight:700;color:#2e7d32;">BUY</div>
                      <div style="font-size:13px;margin-top:6px;">
                        The AI believes the stock is undervalued relative to its fundamentals
                        and has significant upside potential. Consider initiating a position.
                      </div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
            with col2:
                st.markdown(
                    """
                    <div style="background:#fff8e1;border-radius:8px;padding:14px;text-align:center;">
                      <div style="font-size:28px;font-weight:700;color:#f57f17;">HOLD</div>
                      <div style="font-size:13px;margin-top:6px;">
                        Fairly valued at current levels. Existing investors should maintain
                        positions; new investors should wait for a better entry point.
                      </div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
            with col3:
                st.markdown(
                    """
                    <div style="background:#ffebee;border-radius:8px;padding:14px;text-align:center;">
                      <div style="font-size:28px;font-weight:700;color:#c62828;">SELL</div>
                      <div style="font-size:13px;margin-top:6px;">
                        Overvalued or facing significant headwinds. The AI recommends reducing
                        or exiting the position.
                      </div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

        # Key financial ratios
        with st.expander("Key Financial Ratios Explained"):
            st.markdown(
                """
                | Ratio | What it measures | Indian market context |
                |---|---|---|
                | **P/E** (Price / Earnings) | How much you pay per ₹1 of earnings | NIFTY 50 average ~20–22x; growth stocks 40–80x |
                | **P/B** (Price / Book) | Premium over net asset value | Banks: 1–3x fair; >4x expensive |
                | **ROE** (Return on Equity) | Profitability on shareholders' capital | >15% considered good; IT sector often 25–35% |
                | **D/E** (Debt / Equity) | Financial leverage risk | <1 generally safe; >2 high risk |
                | **Profit Margin** | Net income as % of revenue | IT: 20–25%; FMCG: 10–15%; Manufacturing: 5–10% |
                | **Revenue Growth** | Year-over-year sales increase | >15% considered high growth in India |
                | **EV/EBITDA** | Enterprise value vs operating earnings | Useful for capital-heavy businesses |
                | **Dividend Yield** | Annual dividend / current price | 3–5% typical for Indian dividend stocks |
                | **Payout Ratio** | Dividends / Net Income | <60% sustainable; >80% risky |
                """
            )

        # Sentiment
        with st.expander("News Sentiment Scores"):
            st.markdown(
                """
                | Sentiment | Confidence | What it means |
                |---|---|---|
                | **Bullish** | 70–100 | Strong positive news flow; potential near-term price catalyst |
                | **Bullish** | 40–69 | Mildly positive; mixed signals with an optimistic lean |
                | **Neutral** | Any | No strong directional news; market likely range-bound |
                | **Bearish** | 40–69 | Some negative news; watch for further developments |
                | **Bearish** | 70–100 | Significant negative news; potential downside risk |

                > The sentiment is based on the **last 10 news articles** fetched from Yahoo Finance.
                  It is a short-term signal and should not override fundamental analysis.
                """
            )

        # Charts
        with st.expander("Understanding the Charts"):
            st.markdown(
                """
                **3-Month Price History (line chart)**
                - Shows daily closing prices for the past 3 months.
                - Start price is annotated on the left; current price on the right.
                - A rising line with increasing volume suggests bullish momentum.

                **P/E Ratio Comparison (bar chart — multi-company only)**
                - Each bar represents one company's trailing P/E ratio.
                - Lower P/E vs peers = potentially cheaper; but check growth rates too.
                - Very high P/E (>60x) may indicate a growth premium or overvaluation.

                **Revenue vs Net Income (bar chart)**
                - Revenue bar = total sales (₹ Crores).
                - Net Income bar = profit after tax. Green = profit; Red = loss.
                - A wide gap between the two indicates high costs or thin margins.

                **Live Market Charts (market.py)**
                - Sector ETF bar chart: green/red horizontal bars sorted by day change %.
                - Quick Lookup mini chart: 1-month price line chart with fill.
                """
            )

        # Conviction levels
        with st.expander("Conviction Levels"):
            st.markdown(
                """
                | Level | Meaning |
                |---|---|
                | **High** | Strong data quality, clear fundamentals, multiple confirming signals |
                | **Medium** | Good data but some uncertainty in valuation or outlook |
                | **Low** | Limited data, high uncertainty, or conflicting signals — use caution |
                """
            )

        # Analyst consensus (new from extended MCP tools)
        with st.expander("Analyst Consensus Fields (Research Skills — Analyst skill)"):
            st.markdown(
                """
                | Field | Meaning |
                |---|---|
                | **Consensus** | Aggregated broker rating: Strong Buy / Buy / Hold / Sell / Strong Sell |
                | **Analyst Count** | Number of analysts covering the stock |
                | **Buy %** | Percentage of analysts recommending Buy or Strong Buy |
                | **Hold %** | Percentage recommending Hold |
                | **Sell %** | Percentage recommending Sell or Strong Sell |
                | **Target Price** | Consensus mean price target (₹) |
                | **Implied Upside %** | (Target Price − Current Price) / Current Price × 100 |

                > Consensus uses last 30 broker recommendations from Yahoo Finance.
                  Not all Indian stocks have analyst coverage.
                """
            )

    # -----------------------------------------------------------------------
    # TAB 7 — Watchlist & Reports
    # -----------------------------------------------------------------------
    with tabs[6]:
        st.subheader("Watchlist Management")

        with st.expander("Adding a stock to your watchlist", expanded=True):
            st.markdown(
                """
                1. Go to the **Dashboard** page.
                2. In the right column, under **"Add to Watchlist"**, type the NSE symbol.
                3. Use **Yahoo Finance format**:
                   - NSE stocks: `SYMBOL.NS` — e.g. `RELIANCE.NS`, `TCS.NS`, `HDFCBANK.NS`
                   - BSE stocks: `SYMBOL.BO` — e.g. `500325.BO`
                4. Click **Add Symbol**.
                5. The symbol appears in "My Watchlist" immediately.
                """
            )
            st.info(
                "Your watchlist is personal — other users cannot see your symbols. "
                "It persists across sessions."
            )

        with st.expander("Common NSE Symbols for the Watchlist"):
            col1, col2, col3 = st.columns(3)
            with col1:
                st.markdown(
                    """
                    **Large-Cap**
                    ```
                    RELIANCE.NS
                    TCS.NS
                    HDFCBANK.NS
                    INFY.NS
                    HINDUNILVR.NS
                    ICICIBANK.NS
                    KOTAKBANK.NS
                    BAJFINANCE.NS
                    ```
                    """
                )
            with col2:
                st.markdown(
                    """
                    **Mid-Cap / Sector**
                    ```
                    ZOMATO.NS
                    IRCTC.NS
                    POLYCAB.NS
                    PERSISTENT.NS
                    MUTHOOTFIN.NS
                    MARICO.NS
                    VOLTAS.NS
                    ABCAPITAL.NS
                    ```
                    """
                )
            with col3:
                st.markdown(
                    """
                    **Indices / ETFs**
                    ```
                    ^NSEI   (NIFTY 50)
                    ^BSESN  (SENSEX)
                    NIFTYBEES.NS
                    BANKBEES.NS
                    GOLDBEES.NS
                    ```
                    """
                )

        st.divider()
        st.subheader("Reports Management")

        with st.expander("Viewing a saved report"):
            st.markdown(
                """
                1. Go to the **Dashboard**.
                2. Under "Recent Research Reports", you will see report titles as buttons.
                3. Click a report title to open it in the **Reports** page.
                4. The full Markdown report renders with all formatting.
                """
            )

        with st.expander("Exporting a report to PDF"):
            st.markdown(
                """
                1. Open a report from the Dashboard (as above).
                2. On the **Reports** page, click the **Export PDF** button (top-right of the report).
                3. A PDF file is generated and downloaded automatically to your browser's
                   default download folder.
                4. The PDF preserves headings, bullet points, tables, and formatting.
                """
            )

        with st.expander("Are reports auto-saved?"):
            st.markdown(
                """
                **Yes.** Every completed analysis is automatically saved to your account.
                You do not need to manually save anything. Reports appear on the Dashboard
                immediately after the pipeline completes.

                Reports are stored indefinitely and survive browser restarts and
                re-logins.
                """
            )

    # -----------------------------------------------------------------------
    # TAB 8 — Stock Symbols
    # -----------------------------------------------------------------------
    with tabs[7]:
        st.subheader("Indian Stock Symbol Reference")
        st.markdown(
            "The system automatically maps company names to their correct Yahoo Finance symbols. "
            "However, if you want to be precise, use the formats below."
        )

        st.markdown("#### Symbol Format")
        col1, col2 = st.columns(2)
        with col1:
            st.markdown(
                """
                **NSE (National Stock Exchange)**
                Append `.NS` after the ticker symbol.

                | Company | Symbol |
                |---|---|
                | Reliance Industries | `RELIANCE.NS` |
                | Tata Consultancy Services | `TCS.NS` |
                | HDFC Bank | `HDFCBANK.NS` |
                | Infosys | `INFY.NS` |
                | Wipro | `WIPRO.NS` |
                | ICICI Bank | `ICICIBANK.NS` |
                | Kotak Mahindra Bank | `KOTAKBANK.NS` |
                | Bajaj Finance | `BAJFINANCE.NS` |
                | Asian Paints | `ASIANPAINT.NS` |
                | Maruti Suzuki | `MARUTI.NS` |
                | HUL | `HINDUNILVR.NS` |
                | Tata Motors | `TATAMOTORS.NS` |
                | ITC | `ITC.NS` |
                | Axis Bank | `AXISBANK.NS` |
                | Zomato | `ZOMATO.NS` |
                | Adani Enterprises | `ADANIENT.NS` |
                | IRCTC | `IRCTC.NS` |
                | Bharti Airtel | `BHARTIARTL.NS` |
                """
            )
        with col2:
            st.markdown(
                """
                **BSE (Bombay Stock Exchange)**
                Append `.BO` after the BSE scrip code.

                | Company | Symbol |
                |---|---|
                | Reliance Industries | `500325.BO` |
                | TCS | `532540.BO` |
                | HDFC Bank | `500180.BO` |
                | Infosys | `500209.BO` |

                > Most stocks are available on both NSE (`.NS`) and BSE (`.BO`).
                  Prefer `.NS` as it has better data coverage.

                **Asking by company name (recommended)**
                You do not need to know the symbol at all. Just type the
                company name naturally in the chat:

                ```
                Analyse Reliance Industries
                Analyse HDFC Bank
                Compare TCS and Infosys
                ```

                The AI automatically resolves names to the correct NSE symbol.
                """
            )

        st.markdown("---")
        st.markdown("#### Sectors Supported")
        sectors = {
            "Information Technology": ["TCS", "Infosys", "Wipro", "HCL Technologies", "Tech Mahindra", "Persistent Systems"],
            "Banking & Finance": ["HDFC Bank", "ICICI Bank", "Kotak Bank", "Axis Bank", "SBI", "Bajaj Finance"],
            "Oil & Gas / Conglomerates": ["Reliance Industries", "ONGC", "IOC", "BPCL"],
            "FMCG": ["HUL", "ITC", "Nestle India", "Asian Paints", "Marico", "Dabur"],
            "Automobiles": ["Maruti Suzuki", "Tata Motors", "M&M", "Hero MotoCorp", "Bajaj Auto"],
            "Telecom": ["Bharti Airtel", "BSNL", "Vodafone Idea"],
            "Infrastructure / Adani": ["Adani Enterprises", "Adani Ports", "Adani Green", "Adani Total Gas"],
            "New-Age / Consumer Tech": ["Zomato", "Paytm", "Nykaa", "PB Fintech", "IRCTC"],
        }
        for sector, companies in sectors.items():
            st.markdown(f"**{sector}:** " + " · ".join(f"`{c}`" for c in companies))

    # -----------------------------------------------------------------------
    # TAB 9 — MCP & Pipeline
    # -----------------------------------------------------------------------
    with tabs[8]:
        st.subheader("MCP Architecture & AI Pipeline")

        st.markdown("### What is MCP?")
        st.markdown(
            """
            **Model Context Protocol (MCP)** is an open standard developed by Anthropic that
            defines a structured way for AI models (like Claude) to discover and call external
            tools and data sources at runtime — without hardcoding any API calls inside the model.

            In this application, MCP is used to expose **Yahoo Finance financial data** as a set
            of callable tools that Claude autonomously decides when and how to call during the
            data retrieval phase of the pipeline.

            **Key benefits of MCP:**
            - **Separation of concerns** — data logic lives in the MCP server; AI logic lives in the agents.
            - **Extensibility** — add new financial tools without changing any agent code.
            - **Auditability** — every tool call is logged and traceable.
            - **Reusability** — the same MCP server can be used by multiple agents or applications.
            """
        )

        st.markdown("---")
        st.markdown("### MCP Transport: How Claude Calls Tools")
        st.markdown(
            """
            This application uses the **stdio transport** — the simplest and most portable
            MCP transport mode:

            ```
            Claude (inside data_retrieval_agent)
                    │
                    │  Tool call request (JSON-RPC over stdin)
                    ▼
            MCP Financial Server subprocess
            (python -m src.mcp.financial_server)
                    │
                    │  yfinance → Yahoo Finance API
                    │
                    │  Tool response (JSON over stdout)
                    ▼
            Claude receives result and decides next action
            ```

            **How it works step by step:**
            1. `data_retrieval_agent.py` creates a `MultiServerMCPClient` pointing to the MCP server.
            2. Calling `await client.get_tools()` starts the MCP subprocess and retrieves the tool manifest (names, parameter schemas, descriptions).
            3. These tools are bound to Claude as LangChain tools.
            4. Claude runs a tool-use loop (up to 15 rounds): it decides which tool to call, with which arguments.
            5. Each `tool_fn.ainvoke(args)` spawns a fresh MCP subprocess, calls the tool, returns the JSON result, and exits.
            6. Claude reads the result, may call more tools, and eventually summarises everything as structured JSON.
            """
        )

        st.markdown("---")
        st.markdown("### The 7 MCP Financial Tools")
        st.markdown(
            "The MCP server exposes **7 tools**. The first 4 are always called by the "
            "Data Retrieval Agent. The last 3 are used by Research Skills for extended analysis."
        )

        st.markdown("#### Core Tools (called by Data Retrieval Agent)")
        _tool_card(
            "get_stock_info", "symbol: str",
            "Fetches current market data: price, market cap, P/E, P/B, ROE, D/E, "
            "revenue, net income, EBITDA, margins, 52-week range, dividend yield, beta, "
            "and a 600-char business summary.",
            "JSON with 25+ fields covering price, ratios, fundamentals, and company overview.",
            "Data Retrieval Agent (always)",
        )
        _tool_card(
            "get_price_history", "symbol: str, period: str = '3mo'",
            "Fetches historical OHLCV (Open, High, Low, Close, Volume) data. "
            "Period can be 1d, 5d, 1mo, 3mo, 6mo, 1y, 2y, or 5y.",
            "JSON list of {date, open, high, low, close, volume} records.",
            "Data Retrieval Agent (always) — feeds the price chart and trend analysis.",
        )
        _tool_card(
            "get_financial_statements", "symbol: str",
            "Fetches the annual income statement and balance sheet for the last 2 fiscal years. "
            "Extracts: Revenue, Gross Profit, Operating Income, EBIT, Net Income, EBITDA, "
            "Total Assets, Total Liabilities, Stockholders Equity, Total Debt, Cash.",
            "JSON with income_statement and balance_sheet dicts (line item → {date: value}).",
            "Data Retrieval Agent (always) — feeds financial modelling and report generation.",
        )
        _tool_card(
            "get_stock_news", "symbol: str",
            "Fetches the 10 most recent news articles from Yahoo Finance for the given stock. "
            "Handles both dict-based (older yfinance) and object-based (newer yfinance) response formats.",
            "JSON list of {title, publisher, published_at, summary, link} articles.",
            "Data Retrieval Agent (always) — feeds sentiment analysis agent.",
        )

        st.markdown("#### Extended Tools (used by Research Skills)")
        _tool_card(
            "get_analyst_recommendations", "symbol: str",
            "Fetches broker analyst buy/hold/sell ratings from Yahoo Finance. "
            "Computes consensus label (Strong Buy → Strong Sell) from last 30 recommendations. "
            "Also fetches consensus target price and computes implied upside vs current price.",
            "JSON: consensus, analyst_count, buy_pct, hold_pct, sell_pct, target_price, implied_upside_pct.",
            "Research Skills — Analyst Consensus skill (/analyst command).",
        )
        _tool_card(
            "get_institutional_holders", "symbol: str",
            "Fetches top 10 institutional investors and top 10 mutual fund holders "
            "including shares held and % of float. Also returns float shares, shares "
            "outstanding, % held by institutions, and % held by insiders.",
            "JSON: institutional_holders[], mutualfund_holders[], float_shares, held_by_institutions_pct.",
            "Research Skills — Analyst Consensus skill for ownership structure context.",
        )
        _tool_card(
            "get_dividends_history", "symbol: str, period: str = '5y'",
            "Fetches dividend payment history for the requested period (1y–10y). "
            "Aggregates annual totals, computes year-over-year growth %, and retrieves "
            "current yield (with scaling fix for yfinance's inconsistent decimal/percentage format), "
            "payout ratio, 5-year average yield, and ex-dividend date.",
            "JSON: dividend_payments[], annual_totals{}, yoy_growth_pct{}, current_dividend_yield_pct, payout_ratio.",
            "Research Skills — Dividend Analysis skill (/dividend command).",
        )

        st.markdown("---")
        st.markdown("### Full Application Connectivity Diagram")
        st.markdown(
            """
            ```
            ┌──────────────────────────────────────────────────────────────────────┐
            │                         USER'S BROWSER                               │
            │                  Streamlit App  (port 8501)                           │
            │                                                                       │
            │  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐  │
            │  │ Dashboard│ │  Chat /  │ │ Research │ │  Live    │ │ Reports  │  │
            │  │          │ │ Analysis │ │  Skills  │ │  Market  │ │  + Help  │  │
            │  └─────┬────┘ └─────┬────┘ └─────┬────┘ └─────┬────┘ └─────┬────┘  │
            └────────┼────────────┼─────────────┼────────────┼────────────┼────────┘
                     │            │             │            │            │
                     │ REST API   │ REST API    │ REST API   │ Direct     │ REST API
                     │ (requests) │ (requests)  │ (requests) │ yfinance   │ (requests)
                     ▼            ▼             ▼            ▼            ▼
            ┌──────────────────────────────────────────┐   ┌────────────────────┐
            │     FastAPI Backend  (port 8000)          │   │   Yahoo Finance    │
            │  /api/v1/token  /api/v1/users/            │   │   (via yfinance)   │
            │  /api/v1/chat   /api/v1/reports/          │   │   NSE / BSE data   │
            │  /api/v1/watchlist/                       │   └────────────────────┘
            └──────────┬───────────────────────────────-┘
                       │ JWT auth
                       │ SQLAlchemy
                       ▼
            ┌──────────────────┐
            │   SQLite DB      │    ← users, reports, watchlist
            └──────────────────┘
                       │
                       │ LangGraph ainvoke()
                       ▼
            ┌──────────────────────────────────────────┐
            │      LangGraph Pipeline (7 nodes)         │
            │                                           │
            │  data_retrieval ──► human_review          │
            │       │                 │ (interrupt)     │
            │       │        Command(resume=feedback)   │
            │       │                 │                 │
            │       ▼                 ▼                 │
            │  financial_modeling ──► comparative       │
            │       ──► sentiment ──► chart_viz         │
            │       ──► report_generation               │
            └───────────────┬──────────────────────────-┘
                            │ MultiServerMCPClient (stdio)
                            ▼
            ┌──────────────────────────────────────────┐
            │    MCP Financial Server (subprocess)      │
            │    python -m src.mcp.financial_server     │
            │                                           │
            │  Tool 1: get_stock_info                   │
            │  Tool 2: get_price_history                │
            │  Tool 3: get_financial_statements         │
            │  Tool 4: get_stock_news                   │
            │  Tool 5: get_analyst_recommendations      │
            │  Tool 6: get_institutional_holders        │
            │  Tool 7: get_dividends_history            │
            └───────────────┬──────────────────────────-┘
                            │ yfinance
                            ▼
            ┌──────────────────────────────────────────┐
            │       Yahoo Finance API                   │
            │    NSE/BSE real-time financial data       │
            └──────────────────────────────────────────┘
            ```
            """
        )

        st.markdown("---")
        st.markdown("### AI Pipeline Flow")
        st.markdown(
            """
            ```
            Your Request
                 │
                 ▼
            ┌─────────────────────┐
            │ 1. Data Retrieval   │  ← MCP Financial Server (7 tools / Yahoo Finance)
            └──────────┬──────────┘
                       │
                       ▼
            ┌─────────────────────┐
            │ 2. Human Review     │  ← YOU REVIEW HERE (pipeline pauses)
            └──────────┬──────────┘
                       │ (your feedback OR skill's auto-resume)
                       ▼
            ┌─────────────────────┐
            │ 3. Financial Model  │  ← Claude analyses ratios, DCF, strengths/risks
            └──────────┬──────────┘
                       │
                       ▼
            ┌─────────────────────┐
            │ 4. Peer Comparison  │  ← Claude compares all companies side-by-side
            └──────────┬──────────┘
                       │
                       ▼
            ┌─────────────────────┐
            │ 5. Sentiment        │  ← Claude analyses recent news headlines
            └──────────┬──────────┘
                       │
                       ▼
            ┌─────────────────────┐
            │ 6. Chart Viz        │  ← matplotlib generates price, P/E, revenue charts
            └──────────┬──────────┘
                       │
                       ▼
            ┌─────────────────────┐
            │ 7. Report Generator │  ← Claude writes the full Markdown report
            └──────────┬──────────┘
                       │
                       ▼
                Full Report + Charts
            ```
            """
        )

        st.markdown("#### Agent Descriptions")
        _agent_card(
            "Data Retrieval Agent", "📡",
            "Creates a MultiServerMCPClient connection to the MCP Financial Server "
            "(stdio subprocess). Claude drives an autonomous tool-use loop (up to 15 rounds), "
            "calling the 4 core MCP tools per company: get_stock_info, get_price_history "
            "(3 months), get_financial_statements, and get_stock_news. Extended tools "
            "(analyst recommendations, institutional holders, dividends) are called by "
            "Research Skills when needed.",
            "Stock prices, ratios, financials, price history, news headlines — all as structured JSON.",
        )
        _agent_card(
            "Human Review (You)", "👤",
            "The pipeline pauses so you can verify the companies identified and optionally "
            "add analysis focus areas. Research Skills bypass this step by sending a "
            "preset focus instruction (resume_value) automatically.",
            "Your confirmation or custom instructions (or auto-filled by a skill).",
        )
        _agent_card(
            "Financial Modeling Agent", "📐",
            "Uses Claude to compute key ratio tables, assess valuation vs sector (cheap/fair/"
            "expensive), produce a simplified DCF narrative, and identify the top 3 financial "
            "strengths and risks for each company.",
            "Ratio table, valuation assessment, DCF estimate, strengths & risks.",
        )
        _agent_card(
            "Comparative Analysis Agent", "⚖️",
            "Benchmarks all companies side-by-side on P/E, P/B, ROE, D/E, Revenue Growth, "
            "and Profit Margin. Produces valuation ranking, financial health ranking, and "
            "investment preference ranking with justifications.",
            "Metrics table, valuation ranking, investment preference.",
        )
        _agent_card(
            "Sentiment Analysis Agent", "📰",
            "Analyses the last 10 news headlines per company and classifies sentiment as "
            "Bullish/Bearish/Neutral with a 0–100 confidence score, key themes, potential "
            "market impact, and catalysts to watch.",
            "Sentiment score, themes, market impact, catalysts.",
        )
        _agent_card(
            "Chart Visualisation Agent", "📈",
            "Generates matplotlib charts: a 3-month price history line chart per company, "
            "a P/E comparison bar chart (multi-company), and a Revenue vs Net Income bar "
            "chart for the primary company. Outputs base64-encoded PNGs.",
            "Price chart, P/E comparison chart, Revenue vs Net Income chart.",
        )
        _agent_card(
            "Report Generation Agent", "📝",
            "Synthesises all upstream results into a professional 7-section equity research "
            "report in Markdown, formatted with Indian currency style (₹ X,XX,XXX Cr) and "
            "based entirely on the actual data — no generic filler.",
            "Full structured Markdown report (auto-saved to your account).",
        )

        st.markdown("---")
        st.markdown("#### Data Sources")
        st.markdown(
            """
            | Data | Source | Access method | Freshness |
            |---|---|---|---|
            | Stock prices & ratios | Yahoo Finance (NSE/BSE) | MCP tool / yfinance direct | Real-time / 15-min delay |
            | Price history | Yahoo Finance | MCP tool | Daily OHLCV |
            | Financial statements | Yahoo Finance | MCP tool | Latest annual filing |
            | News headlines | Yahoo Finance News | MCP tool | Last 24–48 hours |
            | Analyst recommendations | Yahoo Finance | MCP tool (extended) | Last 30 reports |
            | Institutional holders | Yahoo Finance | MCP tool (extended) | Quarterly update |
            | Dividend history | Yahoo Finance | MCP tool (extended) | Latest payment |
            | Index / sector data | Yahoo Finance | yfinance direct (Live Market) | 15-min delay |
            | AI analysis | Claude claude-sonnet-4-6 | Anthropic API | Generated fresh each run |
            """
        )

    # -----------------------------------------------------------------------
    # TAB 10 — FAQ
    # -----------------------------------------------------------------------
    with tabs[9]:
        st.subheader("Frequently Asked Questions")

        faqs = [
            (
                "How long does an analysis take?",
                "A single-company analysis typically takes **45–90 seconds**. "
                "Multi-company comparisons (2–3 stocks) take **90–150 seconds** due to "
                "fetching data for each company separately. Research Skills are slightly "
                "faster because they skip the manual human-review wait. "
                "Live Market and Quick Lookup are instantaneous (no AI pipeline)."
            ),
            (
                "What is the difference between Chat/Analysis and Research Skills?",
                "**Chat/Analysis** lets you type any free-form research request. The pipeline "
                "pauses at the human-review step so you can add custom focus instructions.\n\n"
                "**Research Skills** are pre-configured templates (Quick, Report, Compare, Dividend, "
                "Risk, Analyst) that automatically answer the human-review step with a preset focus. "
                "Skills are faster and more structured; Chat gives you more control.\n\n"
                "Slash commands (`/quick`, `/report`, etc.) in the Chat page are a shortcut to run "
                "skills without switching pages."
            ),
            (
                "Can I analyse multiple companies at once?",
                "Yes. Just name them in your request:\n"
                "```\nCompare TCS, Infosys, and Wipro\n```\n"
                "The system fetches data for all three and produces a unified report "
                "with a peer comparison section. You can also use the `/compare` skill."
            ),
            (
                "Why did the pipeline identify the wrong company?",
                "This can happen with ambiguous names (e.g. 'Tata' could mean TCS, "
                "Tata Motors, Tata Steel, etc.). At the **Human Review** step, you will "
                "see which company was identified. If it is wrong, type the correct "
                "company name with the NSE symbol in the feedback box:\n"
                "```\nPlease use TATASTEEL.NS instead of TATAMOTORS.NS\n```"
            ),
            (
                "Is the BUY/HOLD/SELL recommendation reliable?",
                "The recommendation is **AI-generated based on available public data** and "
                "should be treated as a starting point for research, not as financial advice. "
                "Always verify with a licensed financial advisor before making investment decisions. "
                "This tool is for research and educational purposes."
            ),
            (
                "What is MCP and why is it used here?",
                "**Model Context Protocol (MCP)** is an Anthropic open standard for connecting "
                "AI models to external tools. In this app, a FastMCP server (`src/mcp/financial_server.py`) "
                "exposes 7 Yahoo Finance tools that Claude calls autonomously during data retrieval.\n\n"
                "Using MCP means:\n"
                "- Claude decides *which* tool to call and *when* — not hardcoded logic.\n"
                "- New financial tools can be added to the server without changing agent code.\n"
                "- Tool calls are structured, validated, and logged.\n\n"
                "The transport is **stdio** — Claude spawns a Python subprocess and communicates "
                "via stdin/stdout using JSON-RPC messages."
            ),
            (
                "How do I start a fresh analysis (clear conversation history)?",
                "Simply type a new research request in the Chat/Analysis page. The system "
                "generates a new thread ID for each new message, starting a fresh pipeline. "
                "Previous conversations remain in your message history for reference during the session."
            ),
            (
                "What if the data shows N/A or 0 for some fields?",
                "Some companies do not report all financial metrics on Yahoo Finance, especially "
                "smaller or newly-listed companies. The AI will note when data is unavailable "
                "and adjust the analysis accordingly. For best results, use large-cap, "
                "well-established NSE-listed companies."
            ),
            (
                "Can I use BSE symbols?",
                "Yes. Use the format `SCRIP_CODE.BO` (e.g. `500325.BO` for Reliance). "
                "However, NSE symbols (`.NS`) have better data coverage in Yahoo Finance "
                "and are recommended."
            ),
            (
                "What are the Live Market data limitations?",
                "Live Market data comes directly from Yahoo Finance and may be delayed up to "
                "15 minutes per Yahoo's data licence. The Sector ETF symbols used "
                "(e.g. BANKBEES.NS, PHARMABEES.NS) are Indian ETFs listed on NSE — "
                "if Yahoo Finance does not carry a symbol, that sector row will be omitted "
                "from the chart. Top Movers uses a 30-stock large-cap universe — smaller "
                "stocks are not included."
            ),
            (
                "Are my reports and watchlist private?",
                "Yes. Each user account has completely isolated data. Your reports and "
                "watchlist are not visible to other users. Data is stored in a local "
                "SQLite database on the server."
            ),
            (
                "What if I get a 500 Server Error?",
                "This usually means the backend API is not running. Make sure "
                "`uvicorn src.api.main:app --port 8000` is active in a terminal. "
                "If the error persists, check the terminal for the actual error message."
            ),
            (
                "Can I customise the analysis depth?",
                "Yes — at the **Human Review** step, type specific instructions such as:\n"
                "- *'Use a 12% WACC for DCF and a 4% terminal growth rate.'*\n"
                "- *'Focus on FY2024 annual results, not quarterly.'*\n"
                "- *'Compare only with ICICI Bank as the peer benchmark.'*\n"
                "These instructions are passed to all downstream agents.\n\n"
                "Research Skills have built-in focus instructions — use them for standardised analysis."
            ),
        ]

        for question, answer in faqs:
            with st.expander(question):
                st.markdown(answer)

        st.markdown("---")
        st.markdown(
            """
            <div style="background:#f8f9fa;border-radius:10px;padding:20px;text-align:center;">
              <div style="font-size:18px;font-weight:600;margin-bottom:8px;">
                Need more help?
              </div>
              <div style="font-size:14px;color:#555;">
                Check the project documentation in the <code>docs/</code> folder —
                <code>AI_Equity_Research_Assistant_Complete_Guide.md</code> covers
                the full architecture, all API endpoints, database schema, and deployment steps.
              </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
