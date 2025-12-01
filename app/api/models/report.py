from sqlalchemy import Column, Integer, String, Date, Text, JSON
from backend.app.api.database import Base


class SymptomReport(Base):
    __tablename__ = "symptom_reports"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(String, nullable=False)
    date = Column(Date, nullable=False)
    bloating = Column(Integer, nullable=False)
    constipation = Column(Integer, nullable=False)
    pain = Column(Integer, nullable=False)
    stool_frequency = Column(Integer, nullable=False)
    stool_quality = Column(String, nullable=False)
    appetite = Column(Integer, nullable=True)
    mood = Column(Integer, nullable=True)
    notes = Column(Text, nullable=True)
    triggers = Column(JSON, nullable=True)  # שומר רשימת סטרינגים כ־JSON
