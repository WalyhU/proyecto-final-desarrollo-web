"""Planner schemas for curriculum generation"""

from pydantic import BaseModel, Field
from datetime import date
from typing import Optional, List, Dict, Any


class PlannerRequest(BaseModel):
    """Schema for plan generation request"""
    goal_id: int
    force_regenerate: bool = False


class ResourcePlan(BaseModel):
    """Planned resource"""
    type: str
    source: str
    title: str
    url: str
    rationale: Optional[str] = None
    estimated_minutes: Optional[int] = None


class LessonPlan(BaseModel):
    """Planned lesson"""
    title: str
    description: Optional[str] = None
    outcomes: List[str]
    estimated_minutes: int
    resources: List[ResourcePlan]


class ModulePlan(BaseModel):
    """Planned module"""
    title: str
    description: Optional[str] = None
    week_number: int
    outcomes: List[str]
    lessons: List[LessonPlan]


class PlannerResponse(BaseModel):
    """Schema for plan generation response"""
    goal_id: int
    total_weeks: int
    total_hours: int
    modules: List[ModulePlan]
    schedule: Optional[Dict[str, Any]] = None
    metadata: Optional[Dict[str, Any]] = None

