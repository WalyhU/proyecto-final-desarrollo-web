"""Progress tracking endpoints"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from datetime import datetime
from typing import List

from app.core.database import get_db
from app.api.dependencies import get_current_user
from app.schemas.progress import ProgressUpdate, ProgressResponse
from app.models.user import User
from app.models.progress import Progress
from app.models.curriculum import Lesson
from app.models.goal import Goal

router = APIRouter()


@router.post("", response_model=ProgressResponse)
async def update_progress(
    progress_data: ProgressUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Update lesson progress"""
    
    # Get lesson and verify it exists
    lesson = db.query(Lesson).filter(Lesson.id == progress_data.lesson_id).first()
    
    if not lesson:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Lesson not found",
        )
    
    # Get goal_id from module
    module = lesson.module
    goal_id = module.goal_id
    
    # Verify user owns the goal
    goal = db.query(Goal).filter(
        Goal.id == goal_id,
        Goal.user_id == current_user.id
    ).first()
    
    if not goal:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to update this progress",
        )
    
    # Find or create progress record
    progress = db.query(Progress).filter(
        Progress.user_id == current_user.id,
        Progress.lesson_id == progress_data.lesson_id
    ).first()
    
    if progress:
        # Update existing
        progress.status = progress_data.status
        progress.percent_complete = progress_data.percent_complete
        progress.minutes_spent += progress_data.minutes_spent
        progress.last_accessed = datetime.utcnow()
        
        if progress_data.status == "completed" and not progress.completed_at:
            progress.completed_at = datetime.utcnow()
        
        if progress_data.status == "in_progress" and not progress.started_at:
            progress.started_at = datetime.utcnow()
    else:
        # Create new
        progress = Progress(
            user_id=current_user.id,
            goal_id=goal_id,
            lesson_id=progress_data.lesson_id,
            status=progress_data.status,
            percent_complete=progress_data.percent_complete,
            minutes_spent=progress_data.minutes_spent,
            started_at=datetime.utcnow() if progress_data.status != "not_started" else None,
            completed_at=datetime.utcnow() if progress_data.status == "completed" else None,
        )
        db.add(progress)
    
    db.commit()
    db.refresh(progress)
    
    return ProgressResponse.from_orm(progress)


@router.get("/goal/{goal_id}", response_model=List[ProgressResponse])
async def get_goal_progress(
    goal_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Get all progress for a goal"""
    
    # Verify goal ownership
    goal = db.query(Goal).filter(
        Goal.id == goal_id,
        Goal.user_id == current_user.id
    ).first()
    
    if not goal:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Goal not found",
        )
    
    progress_records = db.query(Progress).filter(
        Progress.goal_id == goal_id,
        Progress.user_id == current_user.id
    ).all()
    
    return [ProgressResponse.from_orm(p) for p in progress_records]


@router.get("/lesson/{lesson_id}", response_model=ProgressResponse)
async def get_lesson_progress(
    lesson_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Get progress for a specific lesson"""
    
    progress = db.query(Progress).filter(
        Progress.lesson_id == lesson_id,
        Progress.user_id == current_user.id
    ).first()
    
    if not progress:
        # Return empty progress
        return ProgressResponse(
            id=0,
            user_id=current_user.id,
            goal_id=0,
            lesson_id=lesson_id,
            status="not_started",
            percent_complete=0.0,
            minutes_spent=0,
            started_at=None,
            completed_at=None,
            last_accessed=datetime.utcnow(),
        )
    
    return ProgressResponse.from_orm(progress)

