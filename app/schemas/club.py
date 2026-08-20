from pydantic import BaseModel
from datetime import datetime

# --- SCHEMAS CHO CLUB ---
class ClubBase(BaseModel):
    name: str
    description: str

class ClubCreate(ClubBase):
    pass

class ClubUpdate(BaseModel):
    name: str | None = None
    description: str | None = None

class ClubResponse(ClubBase):
    id: int
    owner_id: int
    created_at: datetime

    class Config:
        from_attributes = True

# --- SCHEMAS CHO CLUB MEMBER ---
class ClubMemberResponse(BaseModel):
    club_id: int
    user_id: int
    role: str
    joined_at: datetime

    class Config:
        from_attributes = True