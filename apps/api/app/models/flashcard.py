"""Flashcard and SRS Review models"""

from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, Float, Date
from sqlalchemy.orm import relationship
from datetime import datetime, date

from app.core.database import Base


class Flashcard(Base):
    """Flashcard for spaced repetition"""
    
    __tablename__ = "flashcards"
    
    id = Column(Integer, primary_key=True, index=True)
    lesson_id = Column(Integer, ForeignKey("lessons.id"), nullable=False)
    front = Column(Text, nullable=False)  # Question/prompt
    back = Column(Text, nullable=False)  # Answer/explanation
    ease_factor = Column(Float, default=2.5)  # SM-2 algorithm ease
    interval = Column(Integer, default=0)  # Days until next review
    repetitions = Column(Integer, default=0)  # Number of successful reviews
    due_date = Column(Date, default=date.today)  # Next review date
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    lesson = relationship("Lesson", back_populates="flashcards")
    reviews = relationship("SRSReview", back_populates="flashcard", cascade="all, delete-orphan")
    
    def __repr__(self):
        return f"<Flashcard(id={self.id}, front={self.front[:50]})>"


class SRSReview(Base):
    """Spaced Repetition System review record"""
    
    __tablename__ = "srs_reviews"
    
    id = Column(Integer, primary_key=True, index=True)
    flashcard_id = Column(Integer, ForeignKey("flashcards.id"), nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    grade = Column(Integer, nullable=False)  # 0-5 (SM-2 scale)
    previous_ease = Column(Float)
    new_ease = Column(Float)
    previous_interval = Column(Integer)
    new_interval = Column(Integer)
    next_due_date = Column(Date)
    review_time_seconds = Column(Integer)
    reviewed_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    flashcard = relationship("Flashcard", back_populates="reviews")
    user = relationship("User", back_populates="srs_reviews")
    
    def __repr__(self):
        return f"<SRSReview(id={self.id}, flashcard_id={self.flashcard_id}, grade={self.grade})>"

