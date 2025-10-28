"""Quiz schemas"""

from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional, List, Dict, Any


class QuestionResponse(BaseModel):
    """Schema for question response"""
    id: int
    quiz_id: int
    type: str
    prompt: str
    options: Optional[List[str]]
    explanation: Optional[str]
    bloom_level: str
    difficulty: str
    points: int
    suggested_time_seconds: int
    order: int
    
    class Config:
        from_attributes = True


class QuizResponse(BaseModel):
    """Schema for quiz response"""
    id: int
    module_id: int
    title: str
    description: Optional[str]
    passing_score: float
    time_limit_minutes: Optional[int]
    created_at: datetime
    questions: List[QuestionResponse] = []
    
    class Config:
        from_attributes = True


class AttemptCreate(BaseModel):
    """Schema for creating a quiz attempt"""
    quiz_id: int
    answers: Dict[int, str]  # question_id -> answer
    time_spent_seconds: int


class AttemptResponse(BaseModel):
    """Schema for attempt response"""
    id: int
    quiz_id: int
    user_id: int
    score: float
    points_earned: int
    points_possible: int
    passed: bool
    time_spent_seconds: int
    started_at: datetime
    finished_at: Optional[datetime]
    results: Optional[Dict[str, Any]]
    
    class Config:
        from_attributes = True

