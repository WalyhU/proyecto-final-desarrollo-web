"""Curriculum schemas"""

from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional, List, Any


class LessonResponse(BaseModel):
    """Schema for lesson response"""
    id: int
    module_id: int
    title: str
    description: Optional[str]
    outcomes: Optional[List[str]]
    estimated_minutes: int
    order: int
    created_at: datetime
    
    class Config:
        from_attributes = True


class ModuleCreate(BaseModel):
    """Schema for creating a module"""
    title: str
    description: Optional[str] = None
    outcomes: Optional[List[str]] = None
    week_number: Optional[int] = None


class ModuleResponse(BaseModel):
    """Schema for module response"""
    id: int
    goal_id: int
    title: str
    description: Optional[str]
    outcomes: Optional[List[str]]
    week_number: Optional[int]
    order: int
    created_at: datetime
    lessons: List[LessonResponse] = []
    
    class Config:
        from_attributes = True

