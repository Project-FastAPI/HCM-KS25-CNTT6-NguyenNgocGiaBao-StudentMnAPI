from pydantic import BaseModel
from datetime import datetime

class ActivityBase(BaseModel):
    title: str
    description: str
    priority: str = "MEDIUM"
    due_date: datetime

class ActivityCreate(ActivityBase):
    assignee_id: int

class ActivityUpdate(BaseModel):
    title: str | None = None
    description: str | None = None
    status: str | None = None
    priority: str | None = None
    due_date: datetime | None = None
    assignee_id: int | None = None

class ActivityResponse(ActivityBase):
    id: int
    club_id: int
    assignee_id: int
    status: str
    created_at: datetime

    class Config:
        from_attributes = True