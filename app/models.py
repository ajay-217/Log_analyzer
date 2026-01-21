from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime
from app.database import Base

class LogAnalysis(Base):
    __tablename__ = "log_analysis"

    id = Column(Integer, primary_key=True, index=True)
    filename = Column(String, index=True)
    total_requests = Column(Integer)
    total_errors = Column(Integer)
    created_at = Column(DateTime, default=datetime.utcnow)
