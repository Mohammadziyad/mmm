from datetime import datetime, timezone
from sqlalchemy import Column, Integer, String, DateTime
from .database import Base

class Issue(Base):
    __tablename__ = "issues"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200), nullable=False)
    priority = Column(String(20), nullable=False, default="medium")
    status = Column(String(30), nullable=False, default="OPEN")
    ai_state = Column(String(30), nullable=False, default="PENDING_RETRY")
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), nullable=False)