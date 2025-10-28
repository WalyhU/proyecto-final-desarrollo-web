"""Pydantic schemas"""

from app.schemas.user import UserCreate, UserLogin, UserResponse, TokenResponse
from app.schemas.goal import GoalCreate, GoalResponse, SkillResponse
from app.schemas.curriculum import ModuleResponse, LessonResponse
from app.schemas.resource import ResourceResponse, SummaryResponse
from app.schemas.flashcard import FlashcardResponse, SRSReviewCreate
from app.schemas.quiz import QuizResponse, QuestionResponse, AttemptCreate, AttemptResponse
from app.schemas.progress import ProgressUpdate, ProgressResponse
from app.schemas.planner import PlannerRequest, PlannerResponse

__all__ = [
    "UserCreate",
    "UserLogin",
    "UserResponse",
    "TokenResponse",
    "GoalCreate",
    "GoalResponse",
    "SkillResponse",
    "ModuleResponse",
    "LessonResponse",
    "ResourceResponse",
    "SummaryResponse",
    "FlashcardResponse",
    "SRSReviewCreate",
    "QuizResponse",
    "QuestionResponse",
    "AttemptCreate",
    "AttemptResponse",
    "ProgressUpdate",
    "ProgressResponse",
    "PlannerRequest",
    "PlannerResponse",
]

