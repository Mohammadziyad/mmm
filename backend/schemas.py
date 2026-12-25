from datetime import datetime
from typing import Literal
from pydantic import BaseModel, ConfigDict, Field

PriorityType = Literal["low", "medium", "high", "critical"]
StatusType = Literal["OPEN", "IN_PROGRESS", "RESOLVED"]

class IssueCreate(BaseModel):
    title: str = Field(..., min_length=3, max_length=200)
    priority: PriorityType = "medium"

class IssueUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=3, max_length=200)
    priority: PriorityType | None = None
    status: StatusType | None = None

class IssueResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    priority: str
    status: str
    ai_state: str
    created_at: datetime