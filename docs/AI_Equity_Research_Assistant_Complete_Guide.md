# AI-Powered Indian Equity Research Assistant
## Complete System Documentation

**Author:** DK
**Document Version:** 3.0
**Date:** March 1, 2026
**Status:** Current (reflects deployed codebase)

**What's new in v3.0:**
- Live Market screen (Section 11.6)
- Research Skills & Slash Commands screen (Section 11.7)
- 3 new extended MCP tools — analyst recommendations, institutional holders, dividends history (Section 8.2)
- Comprehensive MCP architecture section (Section 8)
- Full application connectivity diagram (Section 6.4)
- Updated navigation structure with grouped sidebar (Section 11)

---

## Table of Contents

1. [Overview](#1-overview)
2. [Business Problem](#2-business-problem)
3. [Proposed Solution](#3-proposed-solution)
4. [Value Proposition](#4-value-proposition)
5. [High-Level User Workflow](#5-high-level-user-workflow)
6. [System Architecture](#6-system-architecture)
7. [AI Agent Pipeline](#7-ai-agent-pipeline)
8. [MCP Financial Server](#8-mcp-financial-server)
9. [REST API Reference](#9-rest-api-reference)
10. [Database Tables](#10-database-tables)
11. [Application Screens](#11-application-screens)
12. [User Manual](#12-user-manual)
13. [Deployment & Configuration](#13-deployment--configuration)
14. [Known Issues & Applied Fixes](#14-known-issues--applied-fixes)

---

## 1. Overview

The **AI-Powered Indian Equity Research Assistant** is an enterprise-grade, full-stack web application that automates and augments the end-to-end equity research workflow for Indian capital markets (NSE/BSE). It combines a conversational AI interface, a multi-agent LangGraph pipeline, real-time financial data via an MCP server, pre-built research skill templates, a live market data screen, and professional PDF report generation into a single, unified platform.

### At a glance

| Attribute | Detail |
|---|---|
| **Purpose** | Automated equity research reports for Indian stocks |
| **Target Users** | Equity research analysts, fund managers, retail investors |
| **Data Coverage** | NSE- and BSE-listed equities via Yahoo Finance |
| **AI Model** | Anthropic Claude Sonnet 4.6 |
| **MCP Tools** | 7 tools exposed via FastMCP (Model Context Protocol) |
| **Deployment** | Local / on-premises (single server) |
| **Frontend** | Streamlit web application (port 8501) |
| **Backend** | FastAPI REST API (port 8000) |
| **Database** | SQLite (upgradeable to PostgreSQL) |
| **Authentication** | JWT Bearer token (OAuth2 password flow) |

---

## 2. Business Problem

Equity research analysts covering the Indian market face compounding challenges that degrade both the speed and quality of their output:

| Challenge | Impact |
|---|---|
| **Information Overload** | Analysts must sift through thousands of NSE/BSE data points, news feeds, and regulatory filings daily. Relevant signals are buried in noise. |
| **Manual, Repetitive Work** | Data gathering, model updating, and report formatting consume 60–70% of an analyst's working day, leaving limited time for high-value judgment. |
| **Delayed Insights** | Manual processing can take 1–3 days from data collection to published report, causing missed opportunities in a fast-moving market. |
| **Inconsistent Quality** | Different analysts apply different methodologies, making cross-company comparisons and quality control difficult. |
| **Limited Scalability** | Expanding research coverage requires proportional headcount increases — an expensive and slow solution. |
| **Integration Gaps** | No single tool integrates data retrieval, financial modelling, sentiment analysis, chart generation, and report writing in one workflow. |
| **Tool Discoverability** | Analysts must manually know which APIs to call for which data — reducing exploration and coverage. |

---

## 3. Proposed Solution

The platform provides a single conversational interface backed by a seven-agent AI pipeline that handles the full research lifecycle automatically, augmented by a live market data screen and pre-built research skill templates.

### Solution Components

```
┌────────────────────────────────────────────────────────────────┐
│                      Analyst's Browser                          │
│               Streamlit Web App  (port 8501)                    │
│                                                                  │
│   Research Group:   Chat/Analysis │ Research Skills             │
│   Market Group:     Dashboard     │ Live Market                 │
│   Library Group:    Reports                                     │
│   Support Group:    Help                                        │
└─────────────────────────┬──────────────────────────────────────┘
                          │ HTTP REST (JSON) + direct yfinance
┌─────────────────────────▼──────────────────────────────────────┐
│                FastAPI Backend  (port 8000)                      │
│   /api/v1/token   /api/v1/chat   /api/v1/reports/               │
│   /api/v1/users/  /api/v1/watchlist/                            │
└───────┬─────────────────────────────┬──────────────────────────┘
        │ JWT Auth (SQLite)           │ ainvoke()
        │                             │
┌───────▼────────┐      ┌─────────────▼──────────────────────────┐
│ SQLite DB      │      │  LangGraph Pipeline (7 nodes)            │
│ users          │      │  data_retrieval                          │
│ reports        │      │  human_review  ← interrupt               │
│ watchlist      │      │  financial_modeling                      │
└────────────────┘      │  comparative_analysis                    │
                        │  sentiment_analysis                      │
                        │  chart_viz                               │
                        │  report_generation                       │
                        └──────────────┬─────────────────────────┘
                                       │ stdio subprocess
                        ┌──────────────▼─────────────────────────┐
                        │  MCP Financial Server (7 tools)          │
                        │  Core:   get_stock_info                  │
                        │          get_price_history               │
                        │          get_financial_statements        │
                        │          get_stock_news                  │
                        │  Extended: get_analyst_recommendations   │
                        │            get_institutional_holders     │
                        │            get_dividends_history         │
                        │  (Yahoo Finance / yfinance)              │
                        └─────────────────────────────────────────┘
```

### Core Capabilities

1. **Natural language research requests** — analysts type plain English queries.
2. **Real-time data ingestion** — live NSE/BSE prices, ratios, financials, and news via MCP.
3. **Human-in-the-loop review** — analysts confirm companies and add focus instructions before the expensive analysis pipeline runs.
4. **Seven-agent AI analysis** — data retrieval, financial modelling, peer comparison, sentiment analysis, chart generation, and report writing — all powered by Claude.
5. **Pre-built Research Skills** — six one-click skill templates with slash command shortcuts that auto-answer the human-review step.
6. **Live Market screen** — real-time NSE/BSE index, sector ETF performance, top movers, and quick stock lookup (no AI pipeline, no API key required).
7. **Auto-save and PDF export** — every completed report is saved to the database and can be exported as a formatted PDF.
8. **Personal watchlist** — per-user stock tracking with NSE/BSE symbol support.

---

## 4. Value Proposition

| Value Driver | Description | Measurable Benefit |
|---|---|---|
| **Enhanced Productivity** | Automates data collection, modelling, and first-draft report generation | Reduces research time from 2–3 days to 60–90 minutes per report |
| **Improved Decision Quality** | Claude performs multi-dimensional analysis: DCF, ratio analysis, peer comparison, and sentiment simultaneously | Richer, more consistent analysis than any single analyst can produce manually |
| **Scalable Coverage** | Any analyst can run parallel analyses without additional headcount | Research coverage can expand 10× with the same team |
| **Consistent Methodology** | Every report follows the same 7-section structure with standardised ratio calculations | Eliminates inter-analyst inconsistency; simplifies compliance review |
| **Competitive Speed** | First-mover advantage on breaking earnings or news events | Delivers actionable insights within minutes of data release |
| **Skill Templates** | Six pre-configured research workflows (quick, full report, compare, dividend, risk, analyst) | Reduce setup time for common analysis patterns to seconds |
| **Live Market Intelligence** | Real-time index, sector, and mover data always one click away | Instant market context without launching a separate data terminal |
| **Auditability** | Every report is stored with full provenance; analyst feedback captured in the pipeline | Supports regulatory audit requirements |

---

## 5. High-Level User Workflow

The complete workflow from login to exported PDF report:

```
ANALYST
  │
  ├─ 1. LOGIN ────────────────────────── Create account or sign in
  │                                       ↓ JWT token issued
  │
  ├─ 2. DASHBOARD ────────────────────── Live NIFTY/SENSEX/Bank index snapshot
  │                                       View watchlist
  │                                       Open saved reports
  │
  ├─ 3. LIVE MARKET (optional) ───────── Index Pulse (4 indices)
  │                                       Sector ETF performance chart
  │                                       Top 5 Gainers & Losers
  │                                       Quick Stock Lookup
  │
  ├─ 4a. RESEARCH SKILLS (fast path)
  │      │
  │      ├─ Choose a skill ─────────────── Quick / Report / Compare /
  │      │                                 Dividend / Risk / Analyst
  │      ├─ Fill in symbol ─────────────── e.g. RELIANCE.NS
  │      ├─ Click Run Skill ────────────── Auto-fetches data + auto-resumes pipeline
  │      └─ View results ──────────────── Report + charts rendered in-screen
  │
  ├─ 4b. CHAT / ANALYSIS (full control)
  │      │
  │      ├─ Type research request ──────── "Analyse Reliance Industries Q4 2024"
  │      │                                 "/quick TCS.NS"  (slash command)
  │      │
  │      ├─ AI fetches data ─────────────── MCP server → Yahoo Finance
  │      │   (15–30 s)                      7 tools available; 4 always called
  │      │
  │      ├─ HUMAN REVIEW ────────────────── Analyst sees companies identified
  │      │   (interrupt)                    Can add focus: "use 12% WACC"
  │      │                                  Click "Continue Analysis"
  │      │
  │      ├─ AI deep analysis ─────────────── Financial modelling
  │      │   (30–60 s)                       Peer comparison
  │      │                                   Sentiment analysis
  │      │                                   Chart generation
  │      │
  │      └─ Report displayed ─────────────── Full 7-section Markdown report
  │                                          Price, P/E, Revenue charts
  │                                          Auto-saved to database
  │
  ├─ 5. REPORTS ──────────────────────── Browse saved reports
  │                                       Read full report
  │                                       Export as PDF
  │
  └─ 6. WATCHLIST ────────────────────── Add/view NSE symbols (RELIANCE.NS)
```

**Typical end-to-end time:**
- Live Market / Quick Lookup: **< 5 seconds**
- Research Skill (auto-resume): **40 – 75 seconds**
- Single company (full Chat): **45 – 90 seconds**
- Multi-company comparison (2–3 stocks): **90 – 150 seconds**

---

## 6. System Architecture

### 6.1 Technology Stack

| Layer | Technology | Version | Purpose |
|---|---|---|---|
| **Frontend** | Streamlit | 1.30.0 | Web UI — login, chat, dashboard, live market, skills, reports, help |
| **Backend API** | FastAPI | 0.115.6 | REST API server, JWT auth, request routing |
| **ASGI Server** | Uvicorn | 0.25.0 | Production ASGI server for FastAPI |
| **AI Orchestration** | LangGraph | 1.0.7 | Multi-agent pipeline with checkpointing and interrupt/resume |
| **LLM** | Claude Sonnet 4.6 | claude-sonnet-4-6 | All AI reasoning and generation |
| **LLM Client** | LangChain Anthropic | 1.3.2 | Claude integration for LangGraph nodes |
| **MCP Protocol** | MCP SDK | 1.26.0 | Model Context Protocol server framework (FastMCP) |
| **MCP Adapters** | langchain-mcp-adapters | 0.2.1 | Bridge between LangChain tools and MCP server |
| **Market Data** | yfinance | 0.2.66 | Yahoo Finance data (NSE/BSE prices, financials, news) |
| **Database ORM** | SQLAlchemy | 2.0.0 | Database models and session management |
| **Database** | SQLite | — | Persistent storage (users, reports, watchlist) |
| **Data Validation** | Pydantic | 2.5.0 | API schema validation |
| **Auth (JWT)** | python-jose | 3.3.0 | JWT token encode/decode |
| **Password Hashing** | passlib + bcrypt | 1.7.4 / 4.1.2 | Secure password storage |
| **Charting** | Matplotlib | 3.8.0 | Price, P/E, Revenue/Income charts; sector ETF bar charts; quick lookup mini charts |
| **PDF Export** | ReportLab | 4.2.0 | Markdown-to-PDF conversion |
| **Language** | Python | 3.13.3 | Runtime |

### 6.2 Directory Structure

```
indian_equity_research_assistant1/
│
├── src/
│   ├── api/
│   │   ├── main.py                    ← FastAPI app entry point
│   │   ├── crud.py                    ← Database CRUD operations
│   │   └── endpoints/
│   │       ├── auth.py                ← POST /token, POST /users/
│   │       ├── chat.py                ← POST /chat (LangGraph orchestration)
│   │       ├── reports.py             ← GET/POST /reports/
│   │       └── watchlist.py           ← GET/POST /watchlist/
│   │
│   ├── agents/
│   │   ├── agent_state.py             ← AgentState TypedDict (shared state)
│   │   ├── graph.py                   ← LangGraph pipeline definition
│   │   ├── data_retrieval_agent.py    ← MCP client + Claude tool loop
│   │   ├── financial_modeling_agent.py← DCF, ratios, valuation
│   │   ├── comparative_analysis_agent.py← Peer benchmarking
│   │   ├── sentiment_analysis_agent.py← News sentiment scoring
│   │   ├── chart_viz_agent.py         ← Matplotlib chart generation
│   │   └── report_generation_agent.py ← Final Markdown report
│   │
│   ├── mcp/
│   │   └── financial_server.py        ← FastMCP server (7 yfinance tools)
│   │
│   ├── core/
│   │   ├── config.py                  ← Pydantic settings (.env loader)
│   │   └── security.py                ← JWT auth, password hashing
│   │
│   ├── database/
│   │   ├── database.py                ← SQLAlchemy engine + session
│   │   ├── models.py                  ← ORM models: User, Report, Watchlist
│   │   └── init_db.py                 ← Table creation script
│   │
│   ├── schemas/
│   │   └── schemas.py                 ← Pydantic API schemas
│   │
│   ├── ui/
│   │   ├── login.py                   ← Login / Sign-up screen
│   │   ├── dashboard.py               ← Dashboard screen (live index data)
│   │   ├── chat.py                    ← Chat/Analysis screen
│   │   ├── market.py                  ← Live Market screen (NEW v3.0)
│   │   ├── skills.py                  ← Research Skills & Commands screen (NEW v3.0)
│   │   ├── reports.py                 ← Reports viewer + PDF export
│   │   └── help.py                    ← Help & User Guide screen (updated v3.0)
│   │
│   └── streamlit_app.py               ← Streamlit app entry point (grouped navigation)
│
├── data/
│   └── equity_research.db             ← SQLite database file
│
├── docs/
│   ├── Enterprise Use Case_ AI-Powered Indian Equity Research Assistant.md
│   └── AI_Equity_Research_Assistant_Complete_Guide.md   ← THIS FILE
│
├── .env                               ← Environment variables (secrets)
├── requirements.txt                   ← Python dependencies
└── pyproject.toml                     ← Project metadata
```

### 6.3 Data Flow

```
User types request in Streamlit
        │
        │  POST /api/v1/chat  { message: "..." }
        ▼
FastAPI chat_endpoint
        │  validates JWT token
        │  generates thread_id
        │  calls app.ainvoke({"request": "..."}, config)
        ▼
LangGraph Graph (MemorySaver checkpointer)
        │
        ▼
[data_retrieval_agent]
        │  MultiServerMCPClient  →  python -m src.mcp.financial_server (stdio)
        │  Claude tool-use loop (up to 15 iterations)
        │  4 MCP calls per company: stock_info, price_history, financials, news
        │  Claude summarises all data as structured JSON
        ▼
[human_review_node]  ─── interrupt() ───► returns {status:"interrupted", question:"..."}
        │                                  to Streamlit via FastAPI
        │◄──── analyst types feedback ──── POST /api/v1/chat { thread_id, resume_value }
        │      Command(resume=feedback)
        ▼
[financial_modeling_agent]
        │  Claude analyses: ratios, valuation, DCF, strengths, risks
        ▼
[comparative_analysis_agent]
        │  Claude benchmarks: metrics table, valuation ranking, investment preference
        ▼
[sentiment_analysis_agent]
        │  Claude scores: Bullish/Bearish/Neutral, themes, catalysts
        ▼
[chart_viz_agent]
        │  Matplotlib: price chart, P/E bar chart, Revenue/Income chart → base64 PNG
        ▼
[report_generation_agent]
        │  Claude writes: 7-section Markdown report (4,096 token output)
        ▼
FastAPI: auto-saves report to SQLite
        │  returns { status:"complete", response: report, charts: {...} }
        ▼
Streamlit renders report + charts; PDF export available from Reports page
```

### 6.4 Full Application Connectivity Diagram

```
┌──────────────────────────────────────────────────────────────────────┐
│                          USER'S BROWSER                               │
│                   Streamlit App  (port 8501)                          │
│                                                                        │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐             │
│  │Dashboard │  │  Chat /  │  │Research  │  │  Live    │ ┌──────────┐│
│  │(live     │  │ Analysis │  │  Skills  │  │  Market  │ │ Reports  ││
│  │ yfinance)│  │          │  │          │  │(direct   │ │  + Help  ││
│  └─────┬────┘  └─────┬────┘  └─────┬────┘  │yfinance) │ └─────┬────┘│
└────────┼─────────────┼─────────────┼────────┴─────┬────┴───────┼─────┘
         │REST API     │REST API     │REST API      │Direct      │REST API
         │(requests)   │(requests)   │(requests)    │yfinance    │(requests)
         ▼             ▼             ▼              ▼             ▼
┌────────────────────────────────────────┐  ┌─────────────────────────┐
│     FastAPI Backend  (port 8000)        │  │   Yahoo Finance API      │
│  /api/v1/token  /api/v1/users/         │  │   (via yfinance)         │
│  /api/v1/chat   /api/v1/reports/       │  │   NSE/BSE delayed data   │
│  /api/v1/watchlist/                    │  └─────────────────────────┘
└───────────┬────────────────────────────┘
            │ JWT auth + SQLAlchemy
            ▼
┌───────────────────┐
│   SQLite DB       │  ← users, reports, watchlist tables
└───────────────────┘
            │
            │ LangGraph ainvoke() / Command(resume)
            ▼
┌───────────────────────────────────────────┐
│      LangGraph Pipeline (7 nodes)          │
│                                            │
│  data_retrieval ──► human_review ────────► │
│                      │ (interrupt/resume)  │
│  financial_modeling ──► comparative ─────► │
│  sentiment ──► chart_viz ──► report_gen    │
└──────────────────┬────────────────────────┘
                   │ MultiServerMCPClient (stdio subprocess)
                   ▼
┌───────────────────────────────────────────┐
│    MCP Financial Server (subprocess)       │
│    python -m src.mcp.financial_server      │
│                                            │
│  Tool 1: get_stock_info                    │
│  Tool 2: get_price_history                 │
│  Tool 3: get_financial_statements          │
│  Tool 4: get_stock_news                    │
│  Tool 5: get_analyst_recommendations       │
│  Tool 6: get_institutional_holders         │
│  Tool 7: get_dividends_history             │
└──────────────────┬────────────────────────┘
                   │ yfinance HTTP calls
                   ▼
┌───────────────────────────────────────────┐
│       Yahoo Finance API                    │
│    NSE/BSE real-time financial data        │
│    15-minute delayed prices               │
└───────────────────────────────────────────┘
```

---

## 7. AI Agent Pipeline

### 7.1 Agent State

All agents communicate through a shared `AgentState` TypedDict that flows through the LangGraph pipeline. Each agent reads upstream fields and writes its own result field.

```python
class AgentState(TypedDict):
    request: str                          # Analyst's original natural language query
    human_feedback: Optional[str]         # Analyst's review input (post-interrupt)
    data_retrieval_result: Dict[str, Any] # Companies, stock data, financials, news
    financial_modeling_result: Dict[str, Any]    # Ratios, DCF, strengths, risks
    comparative_analysis_result: Dict[str, Any]  # Peer comparison tables, rankings
    sentiment_analysis_result: Dict[str, Any]    # Sentiment scores per company
    chart_viz_result: Dict[str, str]             # chart_name → base64 PNG string
    report_generation_result: str                # Final Markdown report
```

### 7.2 Pipeline Graph

```
[START]
   │
   ▼
┌─────────────────────────────────────────────────────────────┐
│  data_retrieval_agent                                        │
│  • Creates MultiServerMCPClient (stdio subprocess)          │
│  • Claude drives autonomous tool-use loop (max 15 rounds)   │
│  • Calls: get_stock_info, get_price_history,                 │
│           get_financial_statements, get_stock_news           │
│  • Claude summarises all data as structured JSON             │
│  Writes: data_retrieval_result                               │
└──────────────────────────────┬──────────────────────────────┘
                               │
                               ▼
┌─────────────────────────────────────────────────────────────┐
│  human_review_node  ◄── INTERRUPT (pipeline pauses here)    │
│  • Displays: companies identified, symbol, price, sector    │
│  • Analyst confirms companies + optional focus instructions  │
│  • Skills bypass this with preset resume_value              │
│  Writes: human_feedback                                      │
└──────────────────────────────┬──────────────────────────────┘
                               │  Command(resume=analyst_input)
                               ▼
┌─────────────────────────────────────────────────────────────┐
│  financial_modeling_agent                                    │
│  • Reads: data_retrieval_result + human_feedback            │
│  • Claude computes: ratio table, valuation vs sector,       │
│    DCF narrative, top-3 strengths, top-3 risks              │
│  Writes: financial_modeling_result                           │
└──────────────────────────────┬──────────────────────────────┘
                               │
                               ▼
┌─────────────────────────────────────────────────────────────┐
│  comparative_analysis_agent                                  │
│  • Reads: data_retrieval_result + financial_modeling_result  │
│  • Single company: returns "no peer comparison" note        │
│  • Multi-company: Claude produces metrics table,            │
│    valuation ranking, health ranking, investment preference  │
│  Writes: comparative_analysis_result                         │
└──────────────────────────────┬──────────────────────────────┘
                               │
                               ▼
┌─────────────────────────────────────────────────────────────┐
│  sentiment_analysis_agent                                    │
│  • Reads: data_retrieval_result (news per company)          │
│  • No news → returns neutral fallback immediately           │
│  • Claude classifies: Bullish/Bearish/Neutral,              │
│    confidence 0–100, key themes, market impact, catalysts   │
│  Writes: sentiment_analysis_result                           │
└──────────────────────────────┬──────────────────────────────┘
                               │
                               ▼
┌─────────────────────────────────────────────────────────────┐
│  chart_viz_agent                                             │
│  • Reads: data_retrieval_result (price_history, pe_ratio,   │
│            revenue, net_income)                              │
│  • Generates matplotlib charts:                              │
│    - Price history line chart (one per company)             │
│    - P/E ratio bar chart (multi-company only)               │
│    - Revenue vs Net Income bar chart (primary company)      │
│  • Encodes each chart as base64 PNG string                  │
│  Writes: chart_viz_result                                    │
└──────────────────────────────┬──────────────────────────────┘
                               │
                               ▼
┌─────────────────────────────────────────────────────────────┐
│  report_generation_agent                                     │
│  • Reads: ALL upstream results + original request           │
│  • Claude synthesises a 7-section professional report:      │
│    1. Executive Summary (BUY/HOLD/SELL + target price)      │
│    2. Investment Thesis (3 bullet points)                    │
│    3. Financial Analysis (ratio table + DCF commentary)     │
│    4. Peer Comparison (comparison table + commentary)       │
│    5. News Sentiment & Market Catalysts                      │
│    6. Key Risks (numbered list)                              │
│    7. Conclusion & Rating (conviction: High/Medium/Low)     │
│  • max_tokens: 4,096                                         │
│  Writes: report_generation_result                            │
└──────────────────────────────┬──────────────────────────────┘
                               │
                             [END]
```

### 7.3 Agent Details

#### Agent 1 — Data Retrieval Agent
**File:** `src/agents/data_retrieval_agent.py`

| Property | Value |
|---|---|
| Model | claude-sonnet-4-6 |
| MCP Transport | stdio subprocess |
| Tool-use iterations | Up to 15 rounds |
| Tools called (core) | get_stock_info, get_price_history, get_financial_statements, get_stock_news |
| Tools called (extended, via skills) | get_analyst_recommendations, get_institutional_holders, get_dividends_history |
| Output format | Structured JSON with `companies`, `primary_company`, `stock_data` |

**Key implementation note:** `MultiServerMCPClient` is used without the `async with` context manager (breaking change in langchain-mcp-adapters ≥ 0.1.0). Each `tool_fn.ainvoke()` call creates its own MCP session automatically.

---

#### Agent 2 — Human Review Node
**File:** `src/agents/graph.py` (inline function)

Uses LangGraph's `interrupt()` to pause the pipeline. The interrupt payload contains:
- Companies identified and their symbols
- Current price and sector for each company
- A prompt asking the analyst to confirm or add focus areas

The pipeline resumes when the frontend sends `Command(resume=analyst_feedback)`.

**Research Skills bypass:** When a skill is used, `skills.py` automatically sends the `resume_value` after the interrupt without waiting for user input.

---

#### Agent 3 — Financial Modeling Agent
**File:** `src/agents/financial_modeling_agent.py`

| Property | Value |
|---|---|
| Model | claude-sonnet-4-6 |
| Input | data_retrieval_result + human_feedback |
| Output keys | key_ratios, valuation_assessment, dcf_estimate, strengths, risks |

---

#### Agent 4 — Comparative Analysis Agent
**File:** `src/agents/comparative_analysis_agent.py`

| Property | Value |
|---|---|
| Model | claude-sonnet-4-6 |
| Input | data_retrieval_result + financial_modeling_result |
| Single company | Returns `"Single company analysis — no peer comparison applicable"` |
| Multi-company output | metrics_table, valuation_ranking, health_ranking, competitive_summary, investment_ranking |

---

#### Agent 5 — Sentiment Analysis Agent
**File:** `src/agents/sentiment_analysis_agent.py`

| Property | Value |
|---|---|
| Model | claude-sonnet-4-6 |
| Input | news list per company (from data_retrieval_result) |
| No news fallback | Returns `"No recent news available"` + Neutral sentiment |
| Output per company | sentiment, confidence (0–100), themes, market_impact, catalysts |

---

#### Agent 6 — Chart Visualisation Agent
**File:** `src/agents/chart_viz_agent.py`

| Chart | Condition | Description |
|---|---|---|
| Price history line chart | Always (if price_history available) | One per company; annotates start and end price |
| P/E ratio bar chart | Only when ≥ 2 companies | Bars per company; labels P/E value on each bar |
| Revenue vs Net Income | Primary company only | Converts raw INR to Crores (÷ 1e7); green/red net income bar |

All charts are rendered with `matplotlib.use("Agg")` (non-interactive) and returned as base64-encoded PNG strings.

---

#### Agent 7 — Report Generation Agent
**File:** `src/agents/report_generation_agent.py`

| Property | Value |
|---|---|
| Model | claude-sonnet-4-6 |
| max_tokens | 4,096 |
| Input | All upstream results merged into one JSON context |
| Output | Full Markdown report string (~5,000–15,000 characters) |
| Currency format | Indian style: ₹ X,XX,XXX Cr |
| Rules | Data-only (no generic filler); omits sections with no data |

---

## 8. MCP Financial Server

**File:** `src/mcp/financial_server.py`
**Framework:** FastMCP (from `mcp.server.fastmcp`)
**Transport:** stdio (spawned as a subprocess per tool invocation)
**Data source:** Yahoo Finance via `yfinance`

### 8.1 What is MCP?

**Model Context Protocol (MCP)** is an open standard developed by Anthropic that defines a structured, transport-agnostic way for AI models to discover and call external tools at runtime. It separates the concerns of:
- **AI reasoning** (which tool to call, in what order, with what arguments) — handled by Claude
- **Data retrieval logic** (how to fetch the data, error handling, formatting) — handled by the MCP server

MCP uses **JSON-RPC 2.0** messages over a transport layer (stdio, HTTP/SSE, or WebSocket). In this application, **stdio transport** is used: the MCP server runs as a subprocess, and Claude communicates via the process's stdin/stdout streams.

### 8.2 How Claude Connects to the MCP Server

```
data_retrieval_agent.py
        │
        │  1. Create client
        │  client = MultiServerMCPClient({
        │      "financial": {
        │          "command": sys.executable,
        │          "args": ["-m", "src.mcp.financial_server"],
        │          "transport": "stdio",
        │          "env": dict(os.environ),
        │          "cwd": _PROJECT_ROOT,
        │      }
        │  })
        │
        │  2. Fetch tool manifest
        │  tools = await client.get_tools()
        │  # This spawns the subprocess and calls tools/list via JSON-RPC
        │  # Returns: list of tool names, descriptions, and JSON Schema parameters
        │
        │  3. Bind tools to Claude
        │  llm_with_tools = llm.bind_tools(tools)
        │
        │  4. Claude tool-use loop (max 15 rounds)
        │     Claude decides: "I need to call get_stock_info(symbol='RELIANCE.NS')"
        │     tool_fn.ainvoke({"symbol": "RELIANCE.NS"})
        │     ← This spawns a fresh subprocess, calls the tool, returns JSON, exits
        │
        │  5. Claude reads result, may call more tools
        │     → Eventually summarises all data as structured JSON
        │
```

**Key design note:** In `langchain-mcp-adapters ≥ 0.1.0`, each `tool_fn.ainvoke()` call manages its own subprocess lifecycle — there is no persistent subprocess. The client is created once to get the tool manifest; after that, each tool call is stateless and independent.

### 8.3 MCP Tool Manifest

When `client.get_tools()` is called, the MCP server returns the following tool manifest to Claude:

| Tool Name | Parameters | Description |
|---|---|---|
| `get_stock_info` | symbol: str | Current price, ratios, fundamentals, business summary |
| `get_price_history` | symbol: str, period: str | Historical OHLCV data (default 3 months) |
| `get_financial_statements` | symbol: str | Annual income statement + balance sheet (last 2 years) |
| `get_stock_news` | symbol: str | Last 10 news headlines with summaries |
| `get_analyst_recommendations` | symbol: str | Broker consensus, target price, implied upside |
| `get_institutional_holders` | symbol: str | Top institutional and mutual fund holders |
| `get_dividends_history` | symbol: str, period: str | Dividend payments, annual totals, YoY growth |

Claude autonomously decides which tools to call and in what order, guided only by the task description and the tool docstrings.

### 8.4 Core MCP Tools (always called by Data Retrieval Agent)

#### `get_stock_info(symbol: str) → str`
Fetches current market data and key ratios for one stock.

**Input:**
| Parameter | Type | Example | Description |
|---|---|---|---|
| symbol | str | `RELIANCE.NS` | Yahoo Finance symbol (.NS for NSE, .BO for BSE) |

**Returns (JSON):**

| Field | Description |
|---|---|
| symbol | Input symbol |
| name | Company full name |
| current_price | Current market price (INR) |
| market_cap | Total market capitalisation |
| pe_ratio | Trailing P/E |
| forward_pe | Forward P/E |
| pb_ratio | Price-to-Book |
| ps_ratio | Price-to-Sales (TTM) |
| roe | Return on Equity |
| roa | Return on Assets |
| debt_to_equity | Debt/Equity ratio |
| current_ratio | Current ratio |
| quick_ratio | Quick ratio |
| sector | GICS sector |
| industry | Industry |
| revenue | Total Revenue (INR) |
| gross_profit | Gross Profit |
| net_income | Net Income |
| ebitda | EBITDA |
| profit_margin | Net Profit Margin |
| operating_margin | Operating Margin |
| revenue_growth | YoY Revenue Growth |
| earnings_growth | YoY Earnings Growth |
| 52w_high | 52-week high |
| 52w_low | 52-week low |
| dividend_yield | Dividend Yield |
| beta | Beta (market sensitivity) |
| business_summary | First 600 chars of business description |

---

#### `get_price_history(symbol: str, period: str = "3mo") → str`
Fetches historical OHLCV data.

**Input:**
| Parameter | Type | Default | Valid Values |
|---|---|---|---|
| symbol | str | — | SYMBOL.NS or SYMBOL.BO |
| period | str | 3mo | 1d, 5d, 1mo, 3mo, 6mo, 1y, 2y, 5y |

**Returns (JSON):** `{ symbol, period, records: [{date, open, high, low, close, volume}] }`

---

#### `get_financial_statements(symbol: str) → str`
Fetches annual income statement and balance sheet (last 2 annual periods).

**Returns (JSON):**
```json
{
  "symbol": "TCS.NS",
  "income_statement": {
    "Total Revenue":   { "2024-03-31": 2408820000000, "2023-03-31": 2255810000000 },
    "Gross Profit":    { "...": "..." },
    "Operating Income":{ "...": "..." },
    "Net Income":      { "...": "..." },
    "EBITDA":          { "...": "..." }
  },
  "balance_sheet": {
    "Total Assets":                            { "...": "..." },
    "Total Liabilities Net Minority Interest": { "...": "..." },
    "Stockholders Equity":                     { "...": "..." },
    "Total Debt":                              { "...": "..." },
    "Cash And Cash Equivalents":               { "...": "..." }
  }
}
```

---

#### `get_stock_news(symbol: str) → str`
Fetches the 10 most recent news articles.

**Returns (JSON):** `{ symbol, articles: [{title, publisher, published_at, summary, link}] }`

---

### 8.5 Extended MCP Tools (used by Research Skills)

#### `get_analyst_recommendations(symbol: str) → str`
Fetches broker analyst buy/hold/sell ratings. Computes consensus from last 30 recommendations.

**Returns (JSON):**

| Field | Description |
|---|---|
| consensus | Strong Buy / Buy / Hold / Sell / Strong Sell |
| analyst_count | Total number of analyst reports |
| buy_pct | % of analysts with Buy or Strong Buy rating |
| hold_pct | % of analysts with Hold rating |
| sell_pct | % of analysts with Sell or Strong Sell rating |
| counts | Raw counts: {strongBuy, buy, hold, sell, strongSell} |
| target_price | Consensus mean price target (INR) |
| current_price | Current market price (INR) |
| implied_upside_pct | (target_price − current_price) / current_price × 100 |

**Consensus thresholds:** buy_pct ≥ 60% → "Strong Buy"; ≥ 40% → "Buy"; sell_pct ≥ 60% → "Strong Sell"; ≥ 40% → "Sell"; else → "Hold".

---

#### `get_institutional_holders(symbol: str) → str`
Fetches institutional and mutual fund holder data.

**Returns (JSON):**

| Field | Description |
|---|---|
| institutional_holders | Top 10 institutional investors (name, shares, % float, date) |
| mutualfund_holders | Top 10 mutual fund holders |
| float_shares | Number of freely tradable shares |
| shares_outstanding | Total shares outstanding |
| held_by_institutions_pct | % of float held by institutions |
| held_by_insiders_pct | % held by company insiders |

---

#### `get_dividends_history(symbol: str, period: str = "5y") → str`
Fetches historical dividend payment data.

**Input:**
| Parameter | Type | Default | Valid Values |
|---|---|---|---|
| symbol | str | — | SYMBOL.NS or SYMBOL.BO |
| period | str | 5y | 1y, 2y, 3y, 5y, 10y |

**Returns (JSON):**

| Field | Description |
|---|---|
| dividend_payments | List of {date, amount} for all payments in the period |
| annual_totals | Dict of year → total dividends paid that year |
| yoy_growth_pct | Year-over-year growth % for each year |
| current_dividend_yield_pct | Current yield % (with scaling correction — see note) |
| payout_ratio | Dividends / Net Income |
| 5y_avg_dividend_yield | Five-year average dividend yield |
| ex_dividend_date | Next ex-dividend date |
| last_dividend_value | Most recent dividend payment amount |

> **Implementation note:** yfinance returns `dividendYield` inconsistently for Indian stocks — some return a decimal (0.0458 = 4.58%) while others return a percentage directly (4.58 = 4.58%). A scaling heuristic is applied: if the raw value > 0.5, treat it as already a percentage; otherwise multiply by 100. This prevents display errors like "458% yield" for ITC.

---

### 8.6 MCP Session Lifecycle

```
For each tool invocation by Claude:

1. Claude decides to call a tool (e.g. get_stock_info)
2. LangChain calls tool_fn.ainvoke({"symbol": "TCS.NS"})
3. langchain-mcp-adapters spawns: python -m src.mcp.financial_server
4. JSON-RPC over stdio:
   → Client sends: {"jsonrpc":"2.0","method":"tools/call","params":{"name":"get_stock_info","arguments":{"symbol":"TCS.NS"}}}
   ← Server returns: {"jsonrpc":"2.0","result":{"content":[{"type":"text","text":"{...JSON...}"}]}}
5. Subprocess exits
6. Claude reads the JSON result and decides next action
7. Repeat for each tool call
```

Total subprocess launches per pipeline run: **4 per company** (core tools) + optional extended tools for skills. A 3-company comparison launches ~12+ subprocesses. Each is fast (<2 seconds) due to Yahoo Finance's quick response times.

---

## 9. REST API Reference

**Base URL:** `http://127.0.0.1:8000`
**Authentication:** All endpoints except `/api/v1/token` and `POST /api/v1/users/` require a JWT Bearer token in the `Authorization` header.

```
Authorization: Bearer <access_token>
```

### 9.1 Authentication Endpoints

#### `POST /api/v1/token` — Login
Issues a JWT access token using OAuth2 password flow.

**Request** (`application/x-www-form-urlencoded`):
```
username=analyst1&password=secret123
```

**Response `200 OK`:**
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

**Response `401 Unauthorized`:**
```json
{ "detail": "Incorrect username or password" }
```

---

#### `POST /api/v1/users/` — Register
Creates a new user account.

**Request** (`application/json`):
```json
{ "username": "analyst1", "password": "secret123" }
```

**Response `200 OK`:**
```json
{ "id": 1, "username": "analyst1" }
```

**Response `400 Bad Request`:**
```json
{ "detail": "Username already registered" }
```

---

### 9.2 Chat Endpoint

#### `POST /api/v1/chat` — Run or Resume Analysis
The primary endpoint. Starts a new research pipeline or resumes a paused one.
Also used by Research Skills to both start and auto-resume.

**Request** (`application/json`):

| Scenario | Payload |
|---|---|
| New conversation | `{ "message": "Analyse Reliance Industries Q4 2024" }` |
| New via skill | `{ "message": "<skill prompt generated by skills.py>" }` |
| Resume after interrupt | `{ "thread_id": "user_1_abc12345", "resume_value": "Focus on Jio segment" }` |
| Resume with default | `{ "thread_id": "user_1_abc12345", "resume_value": "" }` |
| Resume via skill | `{ "thread_id": "...", "resume_value": "<skill's preset focus instruction>" }` |

**Response — Interrupted `200 OK`:**
```json
{
  "status": "interrupted",
  "thread_id": "user_1_abc12345",
  "question": "Data retrieved for: **Reliance Industries**\n\nSummary: {...}\n\nPlease confirm...",
  "response": null,
  "charts": null
}
```

**Response — Complete `200 OK`:**
```json
{
  "status": "complete",
  "thread_id": "user_1_abc12345",
  "response": "# Reliance Industries — Equity Research Report\n**Date:** 2026-03-01...",
  "charts": {
    "Reliance Industries_price_history": "<base64_PNG>",
    "revenue_vs_income": "<base64_PNG>"
  },
  "question": null
}
```

**Response `400 Bad Request`:**
```json
{ "detail": "'message' is required to start a new conversation." }
```

**Response `500 Internal Server Error`:**
```json
{ "detail": "Agent pipeline error: <exception message>" }
```

---

### 9.3 Reports Endpoints

#### `GET /api/v1/reports/` — List Reports
Returns all saved reports for the authenticated user.

**Response `200 OK`:**
```json
[
  { "id": 1, "title": "Reliance Industries — Equity Research Report", "content": "# Reliance..." },
  { "id": 2, "title": "TCS — Equity Research Report", "content": "# Tata Consultancy..." }
]
```

---

#### `POST /api/v1/reports/` — Save Report Manually
Manually saves a report (normally done automatically by the chat endpoint).

**Request** (`application/json`):
```json
{ "title": "My Report", "content": "# Report content in Markdown..." }
```

**Response `200 OK`:**
```json
{ "id": 3, "title": "My Report", "content": "# Report content in Markdown..." }
```

---

### 9.4 Watchlist Endpoints

#### `GET /api/v1/watchlist/` — Get Watchlist
Returns all watchlist items for the authenticated user.

**Response `200 OK`:**
```json
[
  { "id": 1, "stock_symbol": "RELIANCE.NS" },
  { "id": 2, "stock_symbol": "TCS.NS" }
]
```

---

#### `POST /api/v1/watchlist/` — Add to Watchlist

**Request** (`application/json`):
```json
{ "stock_symbol": "HDFCBANK.NS" }
```

**Response `200 OK`:**
```json
{ "id": 3, "stock_symbol": "HDFCBANK.NS" }
```

---

### 9.5 API Summary Table

| Method | Path | Auth | Description |
|---|---|---|---|
| POST | /api/v1/token | No | Login — issue JWT token |
| POST | /api/v1/users/ | No | Register new user |
| POST | /api/v1/chat | Yes | Start or resume AI analysis pipeline |
| GET | /api/v1/reports/ | Yes | List all saved reports |
| POST | /api/v1/reports/ | Yes | Manually save a report |
| GET | /api/v1/watchlist/ | Yes | Get personal watchlist |
| POST | /api/v1/watchlist/ | Yes | Add symbol to watchlist |
| GET | / | No | Health check / welcome message |

> **Note on redirects:** FastAPI automatically returns `307 Temporary Redirect` when a URL is accessed without a trailing slash (e.g., `/api/v1/reports` → `/api/v1/reports/`). HTTP clients follow this redirect to the `200 OK` response. This is expected behaviour, not an error.

---

## 10. Database Tables

**Engine:** SQLite
**File:** `data/equity_research.db`
**ORM:** SQLAlchemy 2.0
**Initialisation:** `python -m src.database.init_db`

### 10.1 Table: `users`

Stores registered user accounts. Passwords are stored as bcrypt hashes — plaintext is never persisted.

| Column | Type | Constraints | Description |
|---|---|---|---|
| `id` | INTEGER | PRIMARY KEY, AUTOINCREMENT | Unique user identifier |
| `username` | VARCHAR | UNIQUE, NOT NULL, INDEX | Login username |
| `hashed_password` | VARCHAR | NOT NULL | bcrypt hash of the password |
| `created_at` | DATETIME | DEFAULT utcnow | Account creation timestamp |

**Relationships:**
- `reports` → one-to-many with `reports` table
- `watchlist_items` → one-to-many with `watchlist` table

---

### 10.2 Table: `reports`

Stores all AI-generated equity research reports. Reports are auto-saved by the chat endpoint on successful pipeline completion.

| Column | Type | Constraints | Description |
|---|---|---|---|
| `id` | INTEGER | PRIMARY KEY, AUTOINCREMENT | Unique report identifier |
| `user_id` | INTEGER | FOREIGN KEY → users.id | Owner of the report |
| `title` | VARCHAR | NOT NULL | Extracted from first `# Heading` of report |
| `content` | TEXT | NOT NULL | Full Markdown report content |
| `created_at` | DATETIME | DEFAULT utcnow | Report generation timestamp |

**Relationships:**
- `owner` → many-to-one with `users` table

---

### 10.3 Table: `watchlist`

Stores stock symbols added by users to their personal watchlist.

| Column | Type | Constraints | Description |
|---|---|---|---|
| `id` | INTEGER | PRIMARY KEY, AUTOINCREMENT | Unique watchlist entry identifier |
| `user_id` | INTEGER | FOREIGN KEY → users.id | Owner of the watchlist item |
| `stock_symbol` | VARCHAR | NOT NULL, INDEX | Yahoo Finance symbol (e.g., `RELIANCE.NS`) |
| `added_at` | DATETIME | DEFAULT utcnow | Timestamp when symbol was added |

**Relationships:**
- `owner` → many-to-one with `users` table

---

### 10.4 Entity-Relationship Diagram

```
┌────────────────────┐         ┌────────────────────┐
│       users        │         │      reports        │
├────────────────────┤         ├────────────────────┤
│ id (PK)            │────┐    │ id (PK)             │
│ username (UNIQUE)  │    │    │ user_id (FK)  ───────┘
│ hashed_password    │    └───►│ title               │
│ created_at         │         │ content             │
└────────────────────┘         │ created_at          │
         │                     └────────────────────┘
         │
         │                     ┌────────────────────┐
         │                     │     watchlist       │
         │                     ├────────────────────┤
         └────────────────────►│ id (PK)             │
                               │ user_id (FK)        │
                               │ stock_symbol        │
                               │ added_at            │
                               └────────────────────┘
```

---

## 11. Application Screens

The Streamlit frontend is organised into a **grouped navigation sidebar**:

| Group | Page | Route Key |
|---|---|---|
| Research | Chat/Analysis | Chat/Analysis |
| Research | Research Skills | Research Skills |
| Market | Dashboard | Dashboard |
| Market | Live Market | Live Market |
| Library | Reports | Reports |
| Support | Help | Help |

### Screen 1 — Login / Sign-Up (`src/ui/login.py`)

**Route:** Shown when `st.session_state.token is None`

**Elements:**
| Element | Description |
|---|---|
| Login form | Username + password fields, "Login" submit button |
| Sign-up form | New username + new password fields, "Sign Up" submit button |
| Error banner | Shown on invalid credentials or duplicate username |
| Success banner | Shown after successful registration |

**Behaviour:**
- Successful login → stores JWT in `st.session_state.token` → redirects to Dashboard
- Registration → creates user via `POST /api/v1/users/` → shows success message
- Login → exchanges credentials for JWT via `POST /api/v1/token`

---

### Screen 2 — Dashboard (`src/ui/dashboard.py`)

**Route:** Navigation → "Dashboard" (Market group)

**Layout:** Two-column (`[3, 2]` ratio)

| Section | Column | Content |
|---|---|---|
| Market Summary | Left | NIFTY 50, SENSEX, NIFTY Bank — **live yfinance data** with day-change % |
| Recent Research Reports | Left | Clickable buttons for last 10 saved reports (newest first) |
| My Watchlist | Right | List of user's tracked NSE/BSE symbols |
| Add to Watchlist | Right | Form: NSE symbol input + "Add Symbol" button |
| Logout | Right | Clears session state and returns to Login |

**Live data:** Dashboard now fetches real-time index data directly via `yf.Ticker(symbol).info` — no hardcoded values.

**Interactions:**
- Clicking a report button sets `st.session_state.selected_report` and triggers rerun
- Adding a watchlist symbol calls `POST /api/v1/watchlist/`

---

### Screen 3 — Chat / Analysis (`src/ui/chat.py`)

**Route:** Navigation → "Chat/Analysis" (Research group)

**Layout:** Full-width chat interface

| Element | Description |
|---|---|
| Page title | "Chat / Analysis" with example prompts caption |
| Message history | Renders all user/assistant messages; charts displayed below each assistant message |
| Spinner | "Analysing — fetching data via MCP server, running AI pipeline... (30-90 s)" |
| Chat input box | Bottom-anchored; accepts research requests and slash commands |
| Human-review panel | Shown when `chat_status == "interrupted"`: question + text area + "Continue Analysis" button |

**Slash command detection:** If the chat input begins with `/`, it is routed to the corresponding skill pipeline automatically.

**State variables (session state):**
| Key | Type | Description |
|---|---|---|
| `messages` | list | Conversation history [{role, content, charts}] |
| `chat_thread_id` | str \| None | LangGraph thread ID for resuming |
| `chat_status` | str \| None | "complete", "interrupted", or None |
| `chat_question` | str \| None | Question text from human_review_node |

---

### Screen 4 — Reports (`src/ui/reports.py`)

**Route:** Navigation → "Reports" (Library group)

**Layout:** Full-width; conditional on `st.session_state.selected_report`

| State | Content |
|---|---|
| No report selected | Info message: "Select a report from the Dashboard to view it here." |
| Report selected | "Back" button + "Export PDF" download button + full Markdown report rendered |

**PDF Generation** (`_generate_pdf` function):
- Uses ReportLab to convert Markdown to a styled A4 PDF
- Handles: `# H1`, `## H2`, `### H3`, bullet lists, numbered lists, tables, bold, italic, inline code
- Margins: 1 inch left/right, 0.8 inch top/bottom

---

### Screen 5 — Help (`src/ui/help.py`)

**Route:** Navigation → "Help" (Support group)

**Layout:** 10-tab tabbed interface (updated in v3.0)

| Tab | Content Summary |
|---|---|
| Quick Start | 4-step cards + 6 feature cards + screen overview grid |
| Step-by-Step Guide | 7-step numbered walkthrough including Live Market and Skills |
| Live Market | Explanation of all 4 sections: Index Pulse, Sector ETFs, Top Movers, Quick Lookup |
| Research Skills | 6 skill cards, slash command table, how skills work under the hood |
| Chat Examples | 15+ copy-ready prompts including slash commands and HITL instructions |
| Reading Results | BUY/HOLD/SELL guide, ratio definitions, sentiment, charts, analyst consensus fields |
| Watchlist & Reports | Symbol format guide, popular NSE symbols, report auto-save, PDF export |
| Stock Symbols | NSE/BSE format reference, 30+ popular symbols, all sectors |
| MCP & Pipeline | MCP overview, stdio transport, connectivity diagram, all 7 tools, agent descriptions |
| FAQ | 13 questions covering analysis time, skills, MCP, Live Market, troubleshooting |

---

### Screen 6 — Live Market (`src/ui/market.py`) *(New in v3.0)*

**Route:** Navigation → "Live Market" (Market group)

**Data source:** Yahoo Finance via `yfinance` directly — no FastAPI call, no AI pipeline.

**Layout:** Full-width with four sequential sections

| Section | Description |
|---|---|
| Index Pulse | 4 metric cards: NIFTY 50, SENSEX, NIFTY Bank, NIFTY IT (live price + day change %) |
| Sector ETF Performance | Horizontal bar chart — 8 sector ETFs (IT, Banking, Pharma, FMCG, Auto, Infra, Metal, Energy). Green/red colour-coded, sorted best-to-worst |
| Top Movers | Top 5 Gainers + Top 5 Losers from a 30-stock NSE large-cap universe. Uses `yf.download()` batch for efficiency |
| Quick Stock Lookup | Form input for any NSE/BSE symbol → instant snapshot with price, ratios, 52-week range, and 1-month mini chart |

**Key implementation details:**
- `matplotlib.use("Agg")` ensures non-interactive chart rendering in the Streamlit server environment
- Sector ETF chart uses `ax.barh()` with per-bar label annotations
- Top Movers uses `yf.download(tickers=..., period="2d")` for a single batch HTTP call instead of 30 individual calls
- Quick Lookup mini chart uses `ax.fill_between()` for the shaded area under the price line

---

### Screen 7 — Research Skills (`src/ui/skills.py`) *(New in v3.0)*

**Route:** Navigation → "Research Skills" (Research group)

**Layout:** Skills grid + form + result area

| Section | Description |
|---|---|
| Skill cards | 6 clickable cards, each expanding a configuration form |
| Configuration form | Stock symbol input, optional peer symbol (for Compare), period selector (for Dividend) |
| Run Skill button | Submits form → calls `/api/v1/chat` start + auto-resume sequence |
| Result area | Rendered Markdown report + base64 charts (same format as Chat/Analysis) |

**The 6 Skills:**

| Skill | Slash Command | Auto-Resume Focus Instruction |
|---|---|---|
| Quick Snapshot | `/quick` | "Provide a concise 1-page snapshot focusing on current valuation metrics and a brief investment synopsis" |
| Full Report | `/report` | "Produce a comprehensive 7-section equity research report with full DCF analysis" |
| Peer Comparison | `/compare` | "Focus exclusively on the side-by-side peer comparison metrics, ranking, and investment preference" |
| Dividend Analysis | `/dividend` | "Focus exclusively on dividend sustainability, payout ratio, free cash flow coverage, and the 5-year dividend growth trajectory" |
| Risk Profile | `/risk` | "Focus exclusively on risk assessment: financial risks (leverage, liquidity), market risks (beta, cyclicality), regulatory risks, and ESG concerns" |
| Analyst Consensus | `/analyst` | "Focus on analyst consensus ratings, broker target prices, implied upside, and institutional ownership structure" |

**Flow:**
1. `skills.py` builds a skill-specific prompt (e.g. "Analyse RELIANCE.NS — Quick Snapshot") and sends `POST /api/v1/chat`.
2. Receives `{status: "interrupted", thread_id: "..."}` after data retrieval.
3. Immediately sends `POST /api/v1/chat {thread_id, resume_value: "<skill focus>"}` without waiting for user input.
4. Receives `{status: "complete", response: "...", charts: {...}}` and renders the result.

---

## 12. User Manual

### 12.1 Getting Started

#### Step 1 — Create an Account
1. Open the application in your browser: `http://localhost:8501`
2. On the Login page, scroll down to **"Create a new account"**.
3. Enter a username and password. Click **Sign Up**.
4. Log in using the same credentials in the top form.

#### Step 2 — Explore the Dashboard
After login you land on the **Dashboard**. This shows:
- **Market Summary** — NIFTY 50, SENSEX, NIFTY Bank live prices and day-change via Yahoo Finance.
- **Recent Research Reports** — all your previously generated reports. Click any title to open.
- **My Watchlist** — stocks you are tracking. Add symbols using the form on the right.

---

### 12.2 Using the Live Market Screen

Navigate to **Live Market** in the sidebar (under Market).

**Index Pulse:** See real-time NIFTY 50, SENSEX, NIFTY Bank, and NIFTY IT levels with day-change percentages.

**Sector Performance:** The horizontal bar chart shows which sectors are leading or lagging today. Green bars = outperforming; red bars = underperforming.

**Top Movers:** Scan the Top 5 Gainers and Top 5 Losers from 30 NSE large-caps for today's momentum plays.

**Quick Stock Lookup:**
1. Type any NSE symbol (e.g. `RELIANCE.NS`) in the lookup form.
2. Click **Lookup**.
3. Get an instant price snapshot, key ratios, 52-week range, and 1-month price chart — no AI pipeline needed.

> Use Quick Lookup before running a full research analysis to confirm you have the right symbol and check the current price context.

---

### 12.3 Using Research Skills

Navigate to **Research Skills** in the sidebar (under Research).

**To use a skill:**
1. Click the skill card you want (e.g. **Full Research Report**).
2. Enter the stock symbol (e.g. `RELIANCE.NS`).
3. For **Peer Comparison**, enter both symbols (e.g. `HDFCBANK.NS` and `ICICIBANK.NS`).
4. For **Dividend Analysis**, you can change the period (default: 5 years).
5. Click **Run Skill**.

The pipeline runs and results appear automatically — no human-review step required.

**Using slash commands in Chat:**
```
/quick RELIANCE.NS
/report TCS.NS
/compare HDFCBANK.NS vs ICICIBANK.NS
/dividend ITC.NS
/risk ADANIENT.NS
/analyst INFY.NS
```

Type any slash command directly in the Chat/Analysis input box — it will trigger the skill automatically.

---

### 12.4 Running a Custom Analysis

#### Step 3 — Navigate to Chat/Analysis
Click **Chat/Analysis** in the left sidebar (under Research).

#### Step 4 — Type Your Request
Type your research question in the chat box at the bottom. Examples:

```
Analyse Reliance Industries Q4 2024 performance
```
```
Compare TCS, Infosys, and Wipro financials
```
```
Is HDFC Bank a buy at current levels?
```
```
Analyse the debt situation of Adani Enterprises
```

Press **Enter** or click the send icon. A spinner appears — the system is fetching live market data (15–30 seconds).

#### Step 5 — Human Review (Analyst Confirmation)
After data retrieval, the pipeline **pauses** and shows an **AI Analyst Review Required** panel.

- **What you see:** The companies identified, their NSE symbols, current prices, and sectors.
- **What you can do:**
  - Leave blank → click **Continue Analysis** to proceed with the default full analysis.
  - Type a specific instruction and click **Continue Analysis**:

```
Focus on the Jio segment revenues and use a 10% WACC for DCF.
```
```
Exclude retail. International business only. Compare with Bharti Airtel.
```

#### Step 6 — Read the Report
After 30–60 additional seconds, the full report appears in the chat. It contains:

1. **Executive Summary** — BUY / HOLD / SELL rating with price target
2. **Investment Thesis** — Three concise bullet points
3. **Financial Analysis** — Ratio table + DCF narrative
4. **Peer Comparison** — Side-by-side metrics table (multi-company only)
5. **News Sentiment** — Per-company sentiment and upcoming catalysts
6. **Key Risks** — Top risks, numbered list
7. **Conclusion & Rating** — Final conviction (High / Medium / Low)

**Charts appear below the report:**
- 3-month price history line chart (one per company)
- P/E ratio comparison bar chart (multi-company analyses)
- Revenue vs Net Income bar chart (primary company)

The report is **automatically saved** to your account.

---

### 12.5 Exporting a Report as PDF

1. Go to the **Dashboard** and click the report title button.
2. The **Reports** page opens with the full rendered report.
3. Click **Export PDF** — the PDF downloads to your browser's default download folder.
4. The PDF preserves all headings, tables, bullet points, and formatting.

---

### 12.6 Managing Your Watchlist

1. On the **Dashboard**, find the **"Add to Watchlist"** form on the right.
2. Enter an NSE symbol in Yahoo Finance format:

| Exchange | Format | Example |
|---|---|---|
| NSE | SYMBOL.NS | `RELIANCE.NS` |
| BSE | SCRIP.BO | `500325.BO` |

3. Click **Add Symbol**. The symbol appears in "My Watchlist" immediately.
4. Your watchlist is private and persists across sessions.

**Popular NSE Symbols:**

| Company | Symbol | Company | Symbol |
|---|---|---|---|
| Reliance Industries | RELIANCE.NS | HDFC Bank | HDFCBANK.NS |
| TCS | TCS.NS | ICICI Bank | ICICIBANK.NS |
| Infosys | INFY.NS | Kotak Bank | KOTAKBANK.NS |
| Wipro | WIPRO.NS | Bajaj Finance | BAJFINANCE.NS |
| HUL | HINDUNILVR.NS | Asian Paints | ASIANPAINT.NS |
| Maruti Suzuki | MARUTI.NS | Tata Motors | TATAMOTORS.NS |
| Bharti Airtel | BHARTIARTL.NS | Zomato | ZOMATO.NS |
| IRCTC | IRCTC.NS | ITC | ITC.NS |

---

### 12.7 Interpreting the Report

#### BUY / HOLD / SELL

| Rating | Meaning |
|---|---|
| **BUY** | Stock is undervalued vs fundamentals; significant upside potential |
| **HOLD** | Fairly valued; existing investors maintain, new investors wait for a better entry |
| **SELL** | Overvalued or significant headwinds; consider reducing or exiting |

#### Key Financial Ratios

| Ratio | Good Range (India) | Concern |
|---|---|---|
| P/E | 15–25x for large caps; 30–60x for growth stocks | >80x without strong growth |
| P/B | 1.5–3x; banks 1–2.5x | >5x unless very high ROE |
| ROE | >15% | <10% sustained |
| D/E | <1.0 (manufacturing); <0.5 (IT) | >3.0 |
| Profit Margin | IT: 20–25%; FMCG: 12–18%; Mfg: 5–10% | Declining trend |
| Revenue Growth | >15% = high growth | Negative for 2+ quarters |
| Dividend Yield | 3–5% for income stocks | >7% may be unsustainable |
| Payout Ratio | 30–60% sustainable | >80% risky |

#### Sentiment Confidence Scores

| Range | Interpretation |
|---|---|
| 75–100 | Strong signal; news flow is clearly directional |
| 50–74 | Moderate signal; mixed news with a lean |
| 25–49 | Weak signal; conflicting or sparse news |
| 0–24 | Very low confidence; insufficient news data |

#### Conviction Levels

| Level | Meaning |
|---|---|
| **High** | Multiple data sources confirm the thesis; strong fundamental data |
| **Medium** | Good data quality but some uncertainty in outlook or valuation |
| **Low** | Sparse data, high uncertainty, or conflicting signals — treat with caution |

---

### 12.8 Example Prompts Reference

**Single Company Analysis:**
```
Analyse Reliance Industries Q4 2024
Give me an equity research report on HDFC Bank
What is the valuation of Infosys?
Research report on Wipro
Is IRCTC overvalued?
Analyse the debt situation of Adani Enterprises
```

**Multi-Company Comparison:**
```
Compare TCS, Infosys, and Wipro financials
Compare HDFC Bank and ICICI Bank valuation
Which is better — Reliance or Bharti Airtel?
Compare Maruti Suzuki and Tata Motors
```

**Focused / Thematic:**
```
What are the key risks for Zomato?
Analyse Asian Paints revenue breakdown
Is Bajaj Finance a buy for long-term investors?
What is the dividend yield history of ITC?
```

**Slash Command Shortcuts:**
```
/quick RELIANCE.NS
/report TCS.NS
/compare HDFCBANK.NS vs ICICIBANK.NS
/dividend ITC.NS
/risk ADANIENT.NS
/analyst INFY.NS
```

**Human Review Focus Instructions:**
```
Focus on the international business segment only.
Use a 12% WACC and 4% terminal growth rate for DCF.
Compare only with ICICI Bank as the peer.
Focus on dividend yield — I am an income investor.
Include ESG risks in the risk section.
```

---

## 13. Deployment & Configuration

### 13.1 Environment Variables (`.env`)

| Variable | Description | Example |
|---|---|---|
| `ANTHROPIC_API_KEY` | Anthropic API key for Claude | `sk-ant-api03-...` |
| `DATABASE_URL` | SQLAlchemy connection string | `sqlite:///./data/equity_research.db` |
| `SECRET_KEY` | JWT signing secret (use a long random string in production) | `a_very_secret_key_for_jwt` |
| `ALGORITHM` | JWT algorithm | `HS256` |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | Token validity in minutes | `30` |

### 13.2 Starting the Application

**Terminal 1 — Backend API:**
```bash
cd indian_equity_research_assistant1
uvicorn src.api.main:app --host 0.0.0.0 --port 8000 --reload
```

**Terminal 2 — Frontend:**
```bash
cd indian_equity_research_assistant1
streamlit run src/streamlit_app.py
```

**First-time database setup:**
```bash
python -m src.database.init_db
```

**Access:**
- Frontend: `http://localhost:8501`
- API docs (Swagger): `http://localhost:8000/docs`
- API docs (ReDoc): `http://localhost:8000/redoc`

### 13.3 Python Dependencies

```
fastapi==0.115.6            # REST API framework
streamlit==1.30.0           # Web UI
langgraph==1.0.7            # Multi-agent orchestration
langchain==1.2.7            # LangChain core
langchain-anthropic==1.3.2  # Claude integration
langchain-core==1.2.9       # LangChain abstractions
langchain-mcp-adapters==0.2.1 # MCP ↔ LangChain bridge
sqlalchemy==2.0.0           # Database ORM
matplotlib==3.8.0           # Chart generation (pipeline + Live Market)
pydantic==2.5.0             # Data validation
pydantic-settings==2.13.1   # .env settings
uvicorn==0.25.0             # ASGI server
passlib==1.7.4              # Password hashing
bcrypt==4.1.2               # bcrypt backend
python-jose==3.3.0          # JWT library
requests==2.31.0            # HTTP client (Streamlit → API)
python-multipart==0.0.9     # Form data parsing (OAuth2)
yfinance==0.2.66            # Yahoo Finance data
mcp==1.26.0                 # Model Context Protocol SDK
reportlab==4.2.0            # PDF generation
plotly==5.18.0              # (available; not used in current agents)
seaborn==0.13.0             # (available; not used in current agents)
python-dotenv==1.0.0        # .env file loader
```

---

## 14. Known Issues & Applied Fixes

### Fix 1 — MCP Client Context Manager (Critical — Applied)

**Problem:** `langchain-mcp-adapters >= 0.1.0` removed the `async with MultiServerMCPClient(...)` context manager. Calling it raised:

```
NotImplementedError: As of langchain-mcp-adapters 0.1.0, MultiServerMCPClient
cannot be used as a context manager
```

This caused all chat requests to return `500 Internal Server Error`.

**Root cause:** The `requirements.txt` specified `langgraph==0.4.7` (old) but `pip` installed `1.0.7` along with `langchain-mcp-adapters==0.2.1`, which had already dropped the context manager API.

**Fix applied in `src/agents/data_retrieval_agent.py`:**

```python
# BEFORE (broken):
async with MultiServerMCPClient({
    "financial": {
        "command": sys.executable,
        "args": ["-m", _MCP_SERVER_MODULE],
        "transport": "stdio",
        "env": {**os.environ},
    }
}) as client:
    tools = await client.get_tools()
    ...

# AFTER (fixed):
_PROJECT_ROOT = str(Path(__file__).resolve().parents[2])

client = MultiServerMCPClient({
    "financial": {
        "command": sys.executable,
        "args": ["-m", _MCP_SERVER_MODULE],
        "transport": "stdio",
        "env": dict(os.environ),
        "cwd": _PROJECT_ROOT,   # ensures subprocess finds src/ package
    }
})
tools = await client.get_tools()
# Each tool_fn.ainvoke() now manages its own MCP session automatically
...
```

**Also added:** `cwd=_PROJECT_ROOT` to explicitly set the working directory for the MCP subprocess, ensuring the `src.mcp.financial_server` module is always resolvable regardless of where Uvicorn is launched from.

---

### Fix 2 — `requirements.txt` Version Correction (Applied)

The `requirements.txt` incorrectly specified `langgraph==0.4.7`. The actually installed and working version is `1.0.7`. The file has been updated:

```
langgraph==1.0.7   # was: 0.4.7
```

---

### Fix 3 — Dividend Yield Scaling for Indian Stocks (Applied)

**Problem:** `yfinance` returns `dividendYield` inconsistently for Indian stocks. Some stocks return a decimal (e.g. `0.0458` = 4.58%) while others return a percentage directly (e.g. `4.58` = 4.58%). Multiplying all values by 100 caused ITC to show `458%` yield.

**Fix applied in `get_dividends_history` in `src/mcp/financial_server.py`:**

```python
# Heuristic: if value > 0.5, treat as percentage already; else multiply by 100.
dy_raw = info.get("dividendYield")
if dy_raw:
    dy_pct = round(float(dy_raw), 2) if float(dy_raw) > 0.5 else round(float(dy_raw) * 100, 2)
else:
    dy_pct = None
```

This correctly handles both formats. ITC now shows `4.58%` as expected.

---

### Known Behaviour — 307 Redirects (Not a Bug)

FastAPI automatically issues `307 Temporary Redirect` when accessing routes without a trailing slash:
- `GET /api/v1/reports` → `307` → `GET /api/v1/reports/` → `200 OK`
- `GET /api/v1/watchlist` → `307` → `GET /api/v1/watchlist/` → `200 OK`

All HTTP clients (including the `requests` library used by Streamlit) follow redirects automatically. These 307 responses appear in the server logs but are not errors.

---

### Known Behaviour — Windows Terminal Unicode Warning (Not a Bug)

When running tests or the server on Windows, printing the `₹` (Indian Rupee, U+20B9) symbol to a `cp1252`-encoded terminal produces a `UnicodeEncodeError`. This affects only terminal output — **the API responses, Streamlit rendering, and PDF export are all unaffected** since they use UTF-8 throughout.

---

### Known Behaviour — Live Market Sector ETFs (Informational)

If a sector ETF symbol (e.g. `PHARMABEES.NS`, `FMCGIETF.NS`) is delisted, renamed, or temporarily unavailable on Yahoo Finance, that row will be silently omitted from the Sector Performance chart. The chart will render with fewer bars but no error is raised. No action is required unless a sector consistently disappears from the chart.

---

*Document prepared by DK — March 1, 2026. Version 3.0 reflects the deployed codebase including Live Market screen, Research Skills screen, 7 MCP tools, and comprehensive MCP architecture documentation.*
