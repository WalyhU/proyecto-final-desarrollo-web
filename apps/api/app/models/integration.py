"""Integration and YouTube Catalog models"""

from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, JSON, Boolean
from sqlalchemy.orm import relationship
from datetime import datetime

from app.core.database import Base


class Integration(Base):
    """External integrations (OAuth, etc.)"""
    
    __tablename__ = "integrations"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    provider = Column(String(50), nullable=False)  # google, github, etc.
    provider_user_id = Column(String(255))
    access_token = Column(Text)  # Encrypted
    refresh_token = Column(Text)  # Encrypted
    token_expires_at = Column(DateTime, nullable=True)
    extra_metadata = Column(JSON)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    user = relationship("User", back_populates="integrations")
    
    def __repr__(self):
        return f"<Integration(id={self.id}, provider={self.provider})>"


class YoutubeCatalog(Base):
    """Cache of YouTube video metadata"""
    
    __tablename__ = "youtube_catalog"
    
    id = Column(Integer, primary_key=True, index=True)
    video_id = Column(String(255), unique=True, nullable=False, index=True)
    title = Column(String(500))
    description = Column(Text)
    channel_id = Column(String(255))
    channel_name = Column(String(255))
    duration_seconds = Column(Integer)
    view_count = Column(Integer)
    published_at = Column(DateTime)
    language = Column(String(10))
    captions_available = Column(Boolean, default=False)
    captions_languages = Column(JSON)  # List of available caption languages
    thumbnail_url = Column(Text)
    extra_metadata = Column(JSON)  # Full API response
    query = Column(String(500))  # Original search query (if from search)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f"<YoutubeCatalog(id={self.id}, video_id={self.video_id}, title={self.title})>"

