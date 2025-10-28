"""Quiz, Question, and Attempt models"""

from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, JSON, Float, Enum
from sqlalchemy.orm import relationship
from datetime import datetime
import enum

from app.core.database import Base


class QuestionTypeEnum(str, enum.Enum):
    """Question type enum"""
    MULTIPLE_CHOICE = "multiple_choice"
    TRUE_FALSE = "true_false"
    SHORT_ANSWER = "short_answer"
    CODE = "code"
    FILL_BLANK = "fill_blank"


class BloomLevelEnum(str, enum.Enum):
    """Bloom's taxonomy level"""
    REMEMBER = "remember"
    UNDERSTAND = "understand"
    APPLY = "apply"
    ANALYZE = "analyze"
    EVALUATE = "evaluate"
    CREATE = "create"


class Quiz(Base):
    """Quiz for a module"""
    
    __tablename__ = "quizzes"
    
    id = Column(Integer, primary_key=True, index=True)
    module_id = Column(Integer, ForeignKey("modules.id"), nullable=False)
    title = Column(String(500), nullable=False)
    description = Column(Text)
    config = Column(JSON)  # Quiz configuration (difficulty distribution, etc.)
    passing_score = Column(Float, default=0.7)  # 70%
    time_limit_minutes = Column(Integer, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    module = relationship("Module", back_populates="quizzes")
    questions = relationship("Question", back_populates="quiz", cascade="all, delete-orphan")
    attempts = relationship("Attempt", back_populates="quiz", cascade="all, delete-orphan")
    
    def __repr__(self):
        return f"<Quiz(id={self.id}, title={self.title})>"


class Question(Base):
    """Individual quiz question"""
    
    __tablename__ = "questions"
    
    id = Column(Integer, primary_key=True, index=True)
    quiz_id = Column(Integer, ForeignKey("quizzes.id"), nullable=False)
    type = Column(Enum(QuestionTypeEnum), nullable=False)
    prompt = Column(Text, nullable=False)  # Question text
    options = Column(JSON, nullable=True)  # For multiple choice
    correct_answer = Column(Text, nullable=False)
    explanation = Column(Text)  # Explanation of correct answer
    bloom_level = Column(Enum(BloomLevelEnum), default=BloomLevelEnum.UNDERSTAND)
    difficulty = Column(String(20), default="medium")  # easy, medium, hard
    points = Column(Integer, default=1)
    suggested_time_seconds = Column(Integer, default=60)
    order = Column(Integer, default=0)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    quiz = relationship("Quiz", back_populates="questions")
    
    def __repr__(self):
        return f"<Question(id={self.id}, type={self.type})>"


class Attempt(Base):
    """Quiz attempt by a user"""
    
    __tablename__ = "attempts"
    
    id = Column(Integer, primary_key=True, index=True)
    quiz_id = Column(Integer, ForeignKey("quizzes.id"), nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    score = Column(Float, nullable=False)  # 0.0 to 1.0
    points_earned = Column(Integer, default=0)
    points_possible = Column(Integer, default=0)
    answers = Column(JSON)  # User's answers
    results = Column(JSON)  # Detailed results per question
    time_spent_seconds = Column(Integer)
    passed = Column(Integer, default=0)  # Boolean as int
    started_at = Column(DateTime, nullable=False)
    finished_at = Column(DateTime, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    quiz = relationship("Quiz", back_populates="attempts")
    user = relationship("User", back_populates="attempts")
    
    def __repr__(self):
        return f"<Attempt(id={self.id}, quiz_id={self.quiz_id}, score={self.score})>"

