from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from src.api import crud
from src.schemas import schemas
from src.database.database import get_db
from src.core.security import get_current_user

router = APIRouter()

@router.post("/", response_model=schemas.Report)
def create_report(
    report: schemas.ReportCreate,
    db: Session = Depends(get_db),
    current_user: schemas.User = Depends(get_current_user)
):
    return crud.create_report(db=db, report=report, user_id=current_user.id)

@router.get("/", response_model=List[schemas.Report])
def read_reports(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user: schemas.User = Depends(get_current_user)
):
    reports = crud.get_reports(db, user_id=current_user.id, skip=skip, limit=limit)
    return reports
