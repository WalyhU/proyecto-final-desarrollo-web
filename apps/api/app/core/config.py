"""
Application Configuration
"""

from pydantic_settings import BaseSettings
from typing import List
import os


class Settings(BaseSettings):
    """Application settings"""
    
    # Project
    PROJECT_NAME: str = "Asistente Inteligente de Aprendizaje"
    VERSION: str = "1.0.0"
    ENVIRONMENT: str = "development"
    DEBUG: bool = True
    
    # API
    API_HOST: str = "0.0.0.0"
    API_PORT: int = 8000
    
    # Database
    DATABASE_URL: str
    DATABASE_POOL_SIZE: int = 20
    DATABASE_MAX_OVERFLOW: int = 10
    
    # Redis
    REDIS_URL: str
    REDIS_MAX_CONNECTIONS: int = 50
    
    # CORS
    CORS_ORIGINS: List[str] = [
        "http://localhost:3000",
        "http://localhost:3001",
    ]
    
    # Authentication
    JWT_SECRET: str
    JWT_ALGORITHM: str = "HS256"
    JWT_EXPIRE_MINUTES: int = 60
    JWT_REFRESH_EXPIRE_DAYS: int = 30
    BCRYPT_ROUNDS: int = 12
    
    # OpenAI
    OPENAI_API_KEY: str = ""  # Optional - features will be disabled if not set
    OPENAI_MODEL: str = "gpt-4-turbo-preview"
    OPENAI_MAX_TOKENS: int = 4000
    OPENAI_TEMPERATURE: float = 0.7
    OPENAI_TIMEOUT: int = 60
    OPENAI_RATE_LIMIT_RPM: int = 500
    OPENAI_RATE_LIMIT_TPM: int = 90000
    OPENAI_FALLBACK_MODEL: str = "gpt-3.5-turbo"
    
    # YouTube
    YOUTUBE_API_KEY: str = ""  # Optional - will use fallback URLs if not set
    YOUTUBE_RATE_LIMIT: int = 100
    YOUTUBE_CACHE_TTL: int = 86400
    
    # MCP
    MCP_ENABLED: bool = True
    MCP_TIMEOUT: int = 30
    MCP_RETRY_ATTEMPTS: int = 3
    
    # Worker
    WORKER_QUEUES: str = "default,high,low"
    WORKER_CONCURRENCY: int = 4
    WORKER_TIMEOUT: int = 600
    JOB_RESULT_TTL: int = 500
    JOB_FAILURE_TTL: int = 86400
    
    # Rate Limiting
    RATE_LIMIT_PER_MINUTE: int = 60
    RATE_LIMIT_BURST: int = 100
    
    # Features
    FEATURE_YOUTUBE_INTEGRATION: bool = True
    FEATURE_SRS_SYSTEM: bool = True
    FEATURE_ADAPTIVE_QUIZZES: bool = True
    FEATURE_SOCIAL_AUTH: bool = True
    FEATURE_NOTIFICATIONS: bool = False
    FEATURE_ANALYTICS: bool = True
    
    # Limits
    MAX_GOALS_PER_USER: int = 10
    MAX_MODULES_PER_GOAL: int = 20
    MAX_LESSONS_PER_MODULE: int = 50
    MAX_RESOURCES_PER_LESSON: int = 10
    MAX_FLASHCARDS_PER_LESSON: int = 100
    
    # SRS
    SRS_INITIAL_EASE: float = 2.5
    SRS_MINIMUM_EASE: float = 1.3
    SRS_MAXIMUM_INTERVAL: int = 365
    SRS_GRADUATING_INTERVAL: int = 1
    SRS_EASY_INTERVAL: int = 4
    
    # Cache
    CACHE_DEFAULT_TTL: int = 300
    CACHE_AI_RESPONSES_TTL: int = 3600
    CACHE_YOUTUBE_METADATA_TTL: int = 86400
    CACHE_USER_PROGRESS_TTL: int = 60
    
    # Storage
    STORAGE_TYPE: str = "local"
    STORAGE_PATH: str = "./uploads"
    
    # Localization
    DEFAULT_TIMEZONE: str = "UTC"
    SUPPORTED_LOCALES: List[str] = ["es", "en"]
    
    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()

