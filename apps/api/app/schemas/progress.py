"""Progress schemas"""

from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional


class ProgressUpdate(BaseModel):
    """Schema for updating progress"""
    lesson_id: int
    status: str = Field(..., pattern="^(not_started|in_progress|completed)$")
    percent_complete: float = Field(..., ge=0.0, le=1.0)
    minutes_spent: int = Field(..., ge=0)


class ProgressResponse(BaseModel):
    """Schema for progress response"""
    id: int
    user_id: int
    goal_id: int
    lesson_id: int
    status: str
    percent_complete: float
    minutes_spent: int
    started_at: Optional[datetime]
    completed_at: Optional[datetime]
    last_accessed: datetime
    
    class Config:
        from_attributes = True

