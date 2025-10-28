"""Goal endpoints"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.core.database import get_db
from app.api.dependencies import get_current_user
from app.schemas.goal import GoalCreate, GoalResponse
from app.models.user import User
from app.models.goal import Goal
from app.core.config import settings

router = APIRouter()


@router.post("", response_model=GoalResponse, status_code=status.HTTP_201_CREATED)
async def create_goal(
    goal_data: GoalCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Create a new learning goal"""
    
    # Check limit
    user_goals_count = db.query(Goal).filter(Goal.user_id == current_user.id).count()
    if user_goals_count >= settings.MAX_GOALS_PER_USER:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Maximum {settings.MAX_GOALS_PER_USER} goals per user",
        )
    
    # Create goal
    goal = Goal(
        user_id=current_user.id,
        title=goal_data.title,
        description=goal_data.description,
        domain=goal_data.domain,
        level=goal_data.level,
        deadline=goal_data.deadline,
        weekly_hours=goal_data.weekly_hours,
    )
    
    db.add(goal)
    db.commit()
    db.refresh(goal)
    
    return GoalResponse.from_orm(goal)


@router.get("", response_model=List[GoalResponse])
async def list_goals(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """List user's goals"""
    goals = db.query(Goal).filter(Goal.user_id == current_user.id).all()
    return [GoalResponse.from_orm(goal) for goal in goals]


@router.get("/{goal_id}", response_model=GoalResponse)
async def get_goal(
    goal_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Get a specific goal"""
    goal = db.query(Goal).filter(
        Goal.id == goal_id,
        Goal.user_id == current_user.id
    ).first()
    
    if not goal:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Goal not found",
        )
    
    return GoalResponse.from_orm(goal)

