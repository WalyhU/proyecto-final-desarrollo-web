"""Goal and Skill models"""

from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, Date, Enum
from sqlalchemy.orm import relationship
from datetime import datetime
import enum

from app.core.database import Base


class LevelEnum(str, enum.Enum):
    """Learning level enum"""
    BEGINNER = "beginner"
    INTERMEDIATE = "intermediate"
    ADVANCED = "advanced"


class Goal(Base):
    """Learning goal model"""
    
    __tablename__ = "goals"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    title = Column(String(500), nullable=False)
    description = Column(Text)
    domain = Column(String(255))  # e.g., "Python", "Data Science", etc.
    level = Column(Enum(LevelEnum), default=LevelEnum.BEGINNER)
    deadline = Column(Date, nullable=True)
    weekly_hours = Column(Integer, default=10)
    status = Column(String(50), default="active")  # active, completed, paused, abandoned
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    user = relationship("User", back_populates="goals")
    skills = relationship("Skill", back_populates="goal", cascade="all, delete-orphan")
    modules = relationship("Module", back_populates="goal", cascade="all, delete-orphan")
    progress = relationship("Progress", back_populates="goal", cascade="all, delete-orphan")
    
    def __repr__(self):
        return f"<Goal(id={self.id}, title={self.title})>"


class Skill(Base):
    """Skill/competency within a goal"""
    
    __tablename__ = "skills"
    
    id = Column(Integer, primary_key=True, index=True)
    goal_id = Column(Integer, ForeignKey("goals.id"), nullable=False)
    name = Column(String(255), nullable=False)
    description = Column(Text)
    order = Column(Integer, default=0)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    goal = relationship("Goal", back_populates="skills")
    
    def __repr__(self):
        return f"<Skill(id={self.id}, name={self.name})>"

