from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from backend.app.api import models
from backend.app.api.schemas.report import SymptomReportCreate, SymptomReportOut
from backend.app.api.deps import get_db
from typing import List

router = APIRouter()


@router.post("/reports")
def create_report(report: SymptomReportCreate, db: Session = Depends(get_db)):
    db_report = models.SymptomReport(**report.dict())
    db.add(db_report)
    db.commit()
    db.refresh(db_report)
    return {"message": "Report saved", "id": db_report.id}


@router.get("/reports", response_model=List[SymptomReportOut])
def get_reports(db: Session = Depends(get_db)):
    return (
        db.query(models.SymptomReport).order_by(models.SymptomReport.date.desc()).all()
    )
