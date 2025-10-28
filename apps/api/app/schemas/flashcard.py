"""Flashcard schemas"""

from pydantic import BaseModel, Field
from datetime import datetime, date
from typing import Optional


class FlashcardCreate(BaseModel):
    """Schema for creating a flashcard"""
    front: str
    back: str


class FlashcardResponse(BaseModel):
    """Schema for flashcard response"""
    id: int
    lesson_id: int
    front: str
    back: str
    ease_factor: float
    interval: int
    repetitions: int
    due_date: date
    created_at: datetime
    
    class Config:
        from_attributes = True


class SRSReviewCreate(BaseModel):
    """Schema for creating an SRS review"""
    flashcard_id: int
    grade: int = Field(..., ge=0, le=5)
    review_time_seconds: Optional[int] = None


class SRSReviewResponse(BaseModel):
    """Schema for SRS review response"""
    id: int
    flashcard_id: int
    user_id: int
    grade: int
    previous_ease: Optional[float]
    new_ease: float
    previous_interval: Optional[int]
    new_interval: int
    next_due_date: date
    reviewed_at: datetime
    
    class Config:
        from_attributes = True

