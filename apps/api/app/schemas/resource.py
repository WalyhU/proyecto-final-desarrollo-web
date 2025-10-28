"""Resource schemas"""

from pydantic import BaseModel, HttpUrl
from datetime import datetime
from typing import Optional, List, Dict, Any


class ResourceCreate(BaseModel):
    """Schema for creating a resource"""
    type: str
    source: str
    title: str
    url: str
    external_id: Optional[str] = None
    language: str = "es"
    duration_minutes: Optional[int] = None


class ResourceResponse(BaseModel):
    """Schema for resource response"""
    id: int
    lesson_id: int
    type: str
    source: str
    title: str
    url: str
    external_id: Optional[str]
    language: str
    duration_minutes: Optional[int]
    captions_available: bool
    metadata: Optional[Dict[str, Any]]
    order: int
    created_at: datetime
    
    class Config:
        from_attributes = True


class SummaryResponse(BaseModel):
    """Schema for summary response"""
    id: int
    resource_id: int
    text: str
    key_points: Optional[List[str]]
    glossary: Optional[Dict[str, str]]
    examples: Optional[List[str]]
    level: str
    created_at: datetime
    
    class Config:
        from_attributes = True

