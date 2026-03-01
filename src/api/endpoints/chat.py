"""
Chat API endpoint.

Manages the full LangGraph invocation lifecycle:
  - New conversation  → invoke graph, may pause at human_review interrupt
  - Resume            → continue graph with analyst's feedback
  - Auto-save report  → persist completed reports to the database
"""

import uuid

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from src.agents.graph import app
from src.schemas.schemas import ChatRequest, ChatResponse, ReportCreate
from src.core.security import get_current_user
from src.database.database import get_db
from src.database import models
from src.api import crud

router = APIRouter()


@router.post("/chat", response_model=ChatResponse)
async def chat_endpoint(
    request: ChatRequest,
    current_user: models.User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    # Determine thread id — reuse existing or create new
    thread_id = request.thread_id or f"user_{current_user.id}_{uuid.uuid4().hex[:8]}"
    config = {"configurable": {"thread_id": thread_id}}

    # Build inputs
    if request.resume_value is not None:
        # Resuming from a human-in-the-loop interrupt
        from langgraph.types import Command
        inputs = Command(resume=request.resume_value)
    else:
        if not request.message:
            raise HTTPException(
                status_code=400, detail="'message' is required to start a new conversation."
            )
        inputs = {"request": request.message}

    try:
        result = await app.ainvoke(inputs, config=config)
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Agent pipeline error: {exc}")

    # Check for human-in-the-loop interrupt
    interrupts = result.get("__interrupt__", [])
    if interrupts:
        interrupt_val = interrupts[0]
        val = getattr(interrupt_val, "value", interrupt_val)
        question = val.get("question", "Please provide your input to continue.") \
            if isinstance(val, dict) else str(val)

        return ChatResponse(
            status="interrupted",
            thread_id=thread_id,
            question=question,
        )

    # Normal completion — extract report and charts
    report = result.get("report_generation_result", "")
    charts = result.get("chart_viz_result", {})

    # Auto-save the report to the database
    if report:
        title = next(
            (line[2:].strip() for line in report.split("\n") if line.startswith("# ")),
            "Equity Research Report",
        )
        try:
            crud.create_report(
                db,
                ReportCreate(title=title, content=report),
                user_id=current_user.id,
            )
        except Exception:
            pass  # report-saving failure must not break the response

    return ChatResponse(
        status="complete",
        response=report,
        charts=charts,
        thread_id=thread_id,
    )
