from fastapi import FastAPI
from src.api.endpoints import auth, chat, reports, watchlist

app = FastAPI(
    title="Indian Equity Research Assistant API",
    description="API for the AI-Powered Indian Equity Research Assistant",
    version="1.0.0"
)

app.include_router(auth.router, prefix="/api/v1", tags=["auth"])
app.include_router(chat.router, prefix="/api/v1", tags=["chat"])
app.include_router(reports.router, prefix="/api/v1/reports", tags=["reports"])
app.include_router(watchlist.router, prefix="/api/v1/watchlist", tags=["watchlist"])

@app.get("/", tags=["Root"])
async def read_root():
    return {"message": "Welcome to the Indian Equity Research Assistant API"}
