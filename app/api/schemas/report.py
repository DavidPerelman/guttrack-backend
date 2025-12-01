from typing import List, Optional
from pydantic import BaseModel
from datetime import date


class SymptomReportCreate(BaseModel):
    user_id: str
    date: date
    bloating: int
    constipation: int
    pain: int
    stool_frequency: int
    stool_quality: str
    appetite: Optional[int] = None
    mood: Optional[int] = None
    notes: Optional[str] = None
    triggers: Optional[List[str]] = None


class SymptomReportOut(SymptomReportCreate):
    id: int

    class Config:
        orm_mode = True
