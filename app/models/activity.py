from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime, timezone
from app.db.database import Base

class ClubActivity(Base):
    __tablename__ = "club_activities"

    id = Column(Integer, primary_key=True, index=True)
    club_id = Column(Integer, ForeignKey("clubs.id"), nullable=False)
    title = Column(String(255), nullable=False)
    description = Column(Text, nullable=False)
    assignee_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    
    status = Column(String(50), default="TODO", nullable=False) # TODO / IN_PROGRESS / DONE
    priority = Column(String(50), default="MEDIUM", nullable=False) # LOW / MEDIUM / HIGH
    
    due_date = Column(DateTime, nullable=False)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))

    # Relationships
    club = relationship("Club", back_populates="activities")
    assignee = relationship("User", back_populates="activities_assigned")