"""Resource and Summary models"""

from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, JSON, Boolean, Enum
from sqlalchemy.orm import relationship
from datetime import datetime
import enum

from app.core.database import Base


class ResourceTypeEnum(str, enum.Enum):
    """Resource type enum"""
    VIDEO = "video"
    ARTICLE = "article"
    DOCUMENT = "document"
    INTERACTIVE = "interactive"
    BOOK = "book"


class ResourceSourceEnum(str, enum.Enum):
    """Resource source enum"""
    YOUTUBE = "youtube"
    WEB = "web"
    UPLOAD = "upload"
    CUSTOM = "custom"


class Resource(Base):
    """Learning resource (video, article, etc.)"""
    
    __tablename__ = "resources"
    
    id = Column(Integer, primary_key=True, index=True)
    lesson_id = Column(Integer, ForeignKey("lessons.id"), nullable=False)
    type = Column(Enum(ResourceTypeEnum), nullable=False)
    source = Column(Enum(ResourceSourceEnum), nullable=False)
    title = Column(String(500), nullable=False)
    url = Column(Text, nullable=False)
    external_id = Column(String(255), nullable=True)  # e.g., YouTube video ID
    language = Column(String(10), default="es")
    duration_minutes = Column(Integer, nullable=True)
    captions_available = Column(Boolean, default=False)
    extra_metadata = Column(JSON)  # Additional metadata
    order = Column(Integer, default=0)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    lesson = relationship("Lesson", back_populates="resources")
    summaries = relationship("Summary", back_populates="resource", cascade="all, delete-orphan")
    
    def __repr__(self):
        return f"<Resource(id={self.id}, title={self.title}, type={self.type})>"


class Summary(Base):
    """AI-generated summary of a resource"""
    
    __tablename__ = "summaries"
    
    id = Column(Integer, primary_key=True, index=True)
    resource_id = Column(Integer, ForeignKey("resources.id"), nullable=False)
    text = Column(Text, nullable=False)  # Main summary text
    key_points = Column(JSON)  # List of key points
    glossary = Column(JSON)  # Term definitions
    examples = Column(JSON)  # Practical examples
    level = Column(String(20), default="intermediate")  # Readability level
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    resource = relationship("Resource", back_populates="summaries")
    
    def __repr__(self):
        return f"<Summary(id={self.id}, resource_id={self.resource_id})>"

