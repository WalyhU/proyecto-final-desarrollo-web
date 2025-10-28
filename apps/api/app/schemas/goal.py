"""Goal schemas"""

from pydantic import BaseModel, Field
from datetime import datetime, date
from typing import Optional, List


class SkillCreate(BaseModel):
    """Schema for creating a skill"""
    name: str
    description: Optional[str] = None


class SkillResponse(BaseModel):
    """Schema for skill response"""
    id: int
    goal_id: int
    name: str
    description: Optional[str]
    order: int
    created_at: datetime
    
    class Config:
        from_attributes = True


class GoalCreate(BaseModel):
    """Schema for creating a goal"""
    title: str = Field(..., min_length=5, max_length=500)
    description: Optional[str] = None
    domain: Optional[str] = None
    level: str = Field(default="beginner", pattern="^(beginner|intermediate|advanced)$")
    deadline: Optional[date] = None
    weekly_hours: int = Field(default=10, ge=1, le=168)


class GoalResponse(BaseModel):
    """Schema for goal response"""
    id: int
    user_id: int
    title: str
    description: Optional[str]
    domain: Optional[str]
    level: str
    deadline: Optional[date]
    weekly_hours: int
    status: str
    created_at: datetime
    updated_at: datetime
    skills: List[SkillResponse] = []
    
    class Config:
        from_attributes = True

