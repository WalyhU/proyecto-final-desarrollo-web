"""Lesson endpoints"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.core.database import get_db
from app.api.dependencies import get_current_user
from app.models.user import User
from app.models.curriculum import Lesson, Module
from app.models.goal import Goal
from app.core.logging import logger

router = APIRouter()


@router.get("/{lesson_id}")
async def get_lesson(
    lesson_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Get a specific lesson with its resources"""
    
    # Get lesson with resources
    lesson = db.query(Lesson).filter(Lesson.id == lesson_id).first()
    
    if not lesson:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Lesson not found",
        )
    
    # Verify user has access to this lesson
    module = db.query(Module).filter(Module.id == lesson.module_id).first()
    if not module:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Module not found",
        )
    
    goal = db.query(Goal).filter(
        Goal.id == module.goal_id,
        Goal.user_id == current_user.id
    ).first()
    
    if not goal:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to access this lesson",
        )
    
    # Get resources for this lesson
    resources = lesson.resources
    
    # Build response
    return {
        "id": lesson.id,
        "module_id": lesson.module_id,
        "title": lesson.title,
        "description": lesson.description,
        "outcomes": lesson.outcomes,
        "estimated_minutes": lesson.estimated_minutes,
        "order": lesson.order,
        "resources": [
            {
                "id": r.id,
                "type": r.type.value if hasattr(r.type, 'value') else r.type,
                "source": r.source.value if hasattr(r.source, 'value') else r.source,
                "title": r.title,
                "url": r.url,
                "external_id": r.external_id,
                "language": r.language,
                "duration_minutes": r.duration_minutes,
                "captions_available": r.captions_available,
            }
            for r in resources
        ],
    }


@router.get("/module/{module_id}/lessons")
async def get_module_lessons(
    module_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Get all lessons for a module"""
    
    # Verify module exists and user has access
    module = db.query(Module).filter(Module.id == module_id).first()
    
    if not module:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Module not found",
        )
    
    goal = db.query(Goal).filter(
        Goal.id == module.goal_id,
        Goal.user_id == current_user.id
    ).first()
    
    if not goal:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to access this module",
        )
    
    lessons = db.query(Lesson).filter(Lesson.module_id == module_id).order_by(Lesson.order).all()
    
    return {
        "module_id": module_id,
        "lessons": [
            {
                "id": lesson.id,
                "title": lesson.title,
                "description": lesson.description,
                "estimated_minutes": lesson.estimated_minutes,
                "order": lesson.order,
                "resource_count": len(lesson.resources),
            }
            for lesson in lessons
        ],
    }

