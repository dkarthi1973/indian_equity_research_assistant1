from pydantic import BaseModel
from typing import Dict, List, Optional


class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    username: Optional[str] = None


class UserCreate(BaseModel):
    username: str
    password: str


class User(BaseModel):
    id: int
    username: str

    class Config:
        from_attributes = True


class ReportCreate(BaseModel):
    title: str
    content: str


class Report(BaseModel):
    id: int
    title: str
    content: str

    class Config:
        from_attributes = True


class WatchlistCreate(BaseModel):
    stock_symbol: str


class Watchlist(BaseModel):
    id: int
    stock_symbol: str

    class Config:
        from_attributes = True


# ---------------------------------------------------------------------------
# Chat schemas — support human-in-the-loop via thread_id / resume_value
# ---------------------------------------------------------------------------

class ChatRequest(BaseModel):
    message: Optional[str] = None       # required for new conversations
    thread_id: Optional[str] = None     # required when resuming
    resume_value: Optional[str] = None  # analyst's reply to an interrupt


class ChatResponse(BaseModel):
    status: str                              # "complete" | "interrupted"
    response: Optional[str] = None          # final report (when complete)
    charts: Optional[Dict[str, str]] = None  # chart_name -> base64 PNG
    thread_id: Optional[str] = None          # pass back to client for resuming
    question: Optional[str] = None           # human-in-the-loop question
