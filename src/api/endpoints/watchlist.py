from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List

from src.api import crud
from src.schemas import schemas
from src.database.database import get_db
from src.core.security import get_current_user

router = APIRouter()

@router.post("/", response_model=schemas.Watchlist)
def add_to_watchlist(
    item: schemas.WatchlistCreate,
    db: Session = Depends(get_db),
    current_user: schemas.User = Depends(get_current_user)
):
    return crud.add_to_watchlist(db=db, item=item, user_id=current_user.id)

@router.get("/", response_model=List[schemas.Watchlist])
def read_watchlist(
    db: Session = Depends(get_db),
    current_user: schemas.User = Depends(get_current_user)
):
    return crud.get_watchlist(db, user_id=current_user.id)
