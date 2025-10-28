"""Planner endpoints - Generate learning plans"""

from fastapi import APIRouter, Depends, HTTPException, status, BackgroundTasks
from sqlalchemy.orm import Session
from datetime import datetime, date

from app.core.database import get_db
from app.api.dependencies import get_current_user
from app.schemas.planner import PlannerRequest, PlannerResponse
from app.models.user import User
from app.models.goal import Goal
from app.models.curriculum import Module, Lesson
from app.models.resource import Resource
from app.services.openai_service import openai_service
from app.services.youtube_service import youtube_service
from app.core.logging import logger

router = APIRouter()


@router.post("/generate", response_model=PlannerResponse)
async def generate_plan(
    request: PlannerRequest,
    background_tasks: BackgroundTasks,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Generate a learning plan for a goal"""
    
    # Get goal
    goal = db.query(Goal).filter(
        Goal.id == request.goal_id,
        Goal.user_id == current_user.id
    ).first()
    
    if not goal:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Goal not found",
        )
    
    # Check if plan already exists
    existing_modules = db.query(Module).filter(Module.goal_id == goal.id).count()
    if existing_modules > 0 and not request.force_regenerate:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Plan already exists. Use force_regenerate=true to regenerate",
        )
    
    # Calculate weeks
    deadline_weeks = None
    if goal.deadline:
        days_until_deadline = (goal.deadline - date.today()).days
        deadline_weeks = max(1, days_until_deadline // 7)
    
    # Generate plan with AI
    try:
        logger.info(f"Generating plan for goal {goal.id}: {goal.title}")
        
        plan_data = await openai_service.generate_plan(
            goal_title=goal.title,
            goal_description=goal.description or "",
            level=goal.level.value,
            weekly_hours=goal.weekly_hours,
            deadline_weeks=deadline_weeks,
        )
        
        # If regenerating, delete existing modules
        if request.force_regenerate:
            db.query(Module).filter(Module.goal_id == goal.id).delete()
            db.commit()
        
        # Create modules and lessons from plan
        created_modules = []
        
        for module_idx, module_data in enumerate(plan_data.get("modules", [])):
            module = Module(
                goal_id=goal.id,
                title=module_data["title"],
                description=module_data.get("description"),
                outcomes=module_data.get("outcomes", []),
                week_number=module_data.get("week_number", module_idx + 1),
                order=module_idx,
            )
            db.add(module)
            db.flush()
            
            # Create lessons
            for lesson_idx, lesson_data in enumerate(module_data.get("lessons", [])):
                lesson = Lesson(
                    module_id=module.id,
                    title=lesson_data["title"],
                    description=lesson_data.get("description"),
                    outcomes=lesson_data.get("outcomes", []),
                    estimated_minutes=lesson_data.get("estimated_minutes", 30),
                    order=lesson_idx,
                )
                db.add(lesson)
                db.flush()
                
                # Create resources
                for resource_idx, resource_data in enumerate(lesson_data.get("resources", [])):
                    # If YouTube video, try to get actual video
                    if resource_data["source"] == "youtube":
                        try:
                            # Extract search query from title
                            search_query = f"{lesson.title} {resource_data['title']}"
                            videos = await youtube_service.search_videos(
                                query=search_query,
                                max_results=1,
                                language="es" if current_user.locale == "es" else "en",
                            )
                            
                            if videos:
                                video = videos[0]
                                resource = Resource(
                                    lesson_id=lesson.id,
                                    type="video",
                                    source="youtube",
                                    title=video["title"],
                                    url=video["url"],
                                    external_id=video["video_id"],
                                    language=video["language"],
                                    captions_available=video["captions_available"],
                                    extra_metadata=video,
                                    order=resource_idx,
                                )
                            else:
                                # Fallback to planned resource
                                resource = Resource(
                                    lesson_id=lesson.id,
                                    type=resource_data["type"],
                                    source=resource_data["source"],
                                    title=resource_data["title"],
                                    url=resource_data.get("url", "#"),
                                    order=resource_idx,
                                )
                        except Exception as youtube_error:
                            logger.warning(f"YouTube search failed: {youtube_error}. Using fallback.")
                            # Fallback to planned resource if YouTube fails
                            resource = Resource(
                                lesson_id=lesson.id,
                                type=resource_data["type"],
                                source=resource_data["source"],
                                title=resource_data["title"],
                                url=resource_data.get("url", "https://www.youtube.com/results?search_query=" + resource_data["title"].replace(" ", "+")),
                                order=resource_idx,
                            )
                    else:
                        resource = Resource(
                            lesson_id=lesson.id,
                            type=resource_data["type"],
                            source=resource_data["source"],
                            title=resource_data["title"],
                            url=resource_data.get("url", "#"),
                            order=resource_idx,
                        )
                    
                    db.add(resource)
            
            created_modules.append(module)
        
        db.commit()
        
        logger.info(f"Plan created successfully for goal {goal.id}")
        
        return PlannerResponse(
            goal_id=goal.id,
            total_weeks=plan_data.get("total_weeks", len(created_modules)),
            total_hours=plan_data.get("total_hours", goal.weekly_hours * len(created_modules)),
            modules=[],  # Will be populated by separate endpoint
            metadata=plan_data,
        )
    
    except Exception as e:
        logger.error(f"Failed to generate plan: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to generate plan: {str(e)}",
        )


@router.get("/{goal_id}")
async def get_plan(
    goal_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Get the plan for a goal"""
    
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
    
    # Get modules with lessons and resources
    modules = db.query(Module).filter(Module.goal_id == goal_id).order_by(Module.order).all()
    
    if not modules:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No plan found for this goal. Generate one first.",
        )
    
    # Calculate totals
    total_weeks = max([m.week_number for m in modules]) if modules else 0
    total_lessons = sum([len(m.lessons) for m in modules])
    
    # Calculate deadline
    deadline_weeks = None
    if goal.deadline:
        from datetime import date
        days_until = (goal.deadline - date.today()).days
        deadline_weeks = max(1, days_until // 7)
    
    return {
        "goal_id": goal_id,
        "goal": goal,
        "modules": modules,
        "total_weeks": total_weeks or deadline_weeks or len(modules),
        "total_hours": goal.weekly_hours * (deadline_weeks or len(modules)) if goal.weekly_hours else 0,
        "total_lessons": total_lessons,
    }

