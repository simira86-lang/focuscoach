from sqlalchemy import Column, Integer, String, DateTime, Float
from sqlalchemy.sql import func
from app.database import Base

class Child(Base):
    __tablename__ = "children"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    grade = Column(String, nullable=False)
    created_at = Column(DateTime, server_default=func.now())

class ActivityEvent(Base):
    __tablename__ = "activity_events"

    id = Column(Integer, primary_key=True, index=True)
    child_id = Column(Integer, nullable=False)
    event_type = Column(String, nullable=False)
    app_name = Column(String, nullable=False)
    timestamp = Column(DateTime, server_default=func.now())

class DailyReport(Base):
    __tablename__ = "daily_reports"

    id = Column(Integer, primary_key=True, index=True)
    child_id = Column(Integer, nullable=False)
    date = Column(String, nullable=False)
    focus_pct = Column(Float, nullable=False)
    learn_seconds = Column(Integer, default=0)
    off_seconds = Column(Integer, default=0)
    switch_count = Column(Integer, default=0)