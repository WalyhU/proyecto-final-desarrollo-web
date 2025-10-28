"""Quiz endpoints"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from datetime import datetime
from typing import List

from app.core.database import get_db
from app.api.dependencies import get_current_user
from app.schemas.quiz import QuizResponse, AttemptCreate, AttemptResponse
from app.models.user import User
from app.models.quiz import Quiz, Question, Attempt
from app.models.curriculum import Module
from app.services.openai_service import openai_service
from app.core.logging import logger

router = APIRouter()


@router.post("/{module_id}/generate", response_model=QuizResponse)
async def generate_quiz(
    module_id: int,
    num_questions: int = 10,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Generate a quiz for a module"""
    
    # Get module
    module = db.query(Module).filter(Module.id == module_id).first()
    
    if not module:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Module not found",
        )
    
    # Check if quiz already exists
    existing_quiz = db.query(Quiz).filter(Quiz.module_id == module_id).first()
    if existing_quiz:
        return QuizResponse.from_orm(existing_quiz)
    
    # Generate quiz with AI
    try:
        logger.info(f"Generating quiz for module {module_id}")
        
        topic = f"{module.title} - {module.description or ''}"
        
        quiz_data = await openai_service.generate_quiz(
            topic=topic,
            num_questions=num_questions,
        )
        
        # Create quiz
        quiz = Quiz(
            module_id=module_id,
            title=f"Quiz: {module.title}",
            description=f"Evaluación del módulo {module.title}",
            passing_score=0.7,
        )
        db.add(quiz)
        db.flush()
        
        # Create questions
        for idx, question_data in enumerate(quiz_data.get("questions", [])):
            question = Question(
                quiz_id=quiz.id,
                type=question_data.get("type", "multiple_choice"),
                prompt=question_data["prompt"],
                options=question_data.get("options"),
                correct_answer=question_data["correct"],
                explanation=question_data.get("explanation"),
                bloom_level=question_data.get("bloom", "understand"),
                difficulty=question_data.get("difficulty", "medium"),
                suggested_time_seconds=question_data.get("suggested_seconds", 60),
                order=idx,
            )
            db.add(question)
        
        db.commit()
        db.refresh(quiz)
        
        logger.info(f"Quiz created for module {module_id}")
        
        return QuizResponse.from_orm(quiz)
    
    except Exception as e:
        logger.error(f"Failed to generate quiz: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to generate quiz: {str(e)}",
        )


@router.get("/{quiz_id}", response_model=QuizResponse)
async def get_quiz(
    quiz_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Get quiz details"""
    
    quiz = db.query(Quiz).filter(Quiz.id == quiz_id).first()
    
    if not quiz:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Quiz not found",
        )
    
    return QuizResponse.from_orm(quiz)


@router.post("/{quiz_id}/attempt", response_model=AttemptResponse)
async def submit_attempt(
    quiz_id: int,
    attempt_data: AttemptCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Submit a quiz attempt"""
    
    # Get quiz with questions
    quiz = db.query(Quiz).filter(Quiz.id == quiz_id).first()
    
    if not quiz:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Quiz not found",
        )
    
    # Grade the attempt
    questions = db.query(Question).filter(Question.quiz_id == quiz_id).all()
    
    results = []
    points_earned = 0
    points_possible = 0
    
    for question in questions:
        points_possible += question.points
        user_answer = attempt_data.answers.get(question.id, "")
        is_correct = user_answer.strip().lower() == question.correct_answer.strip().lower()
        
        if is_correct:
            points_earned += question.points
        
        results.append({
            "question_id": question.id,
            "user_answer": user_answer,
            "correct_answer": question.correct_answer,
            "is_correct": is_correct,
            "explanation": question.explanation,
            "points": question.points if is_correct else 0,
        })
    
    score = points_earned / points_possible if points_possible > 0 else 0
    passed = score >= quiz.passing_score
    
    # Create attempt
    attempt = Attempt(
        quiz_id=quiz_id,
        user_id=current_user.id,
        score=score,
        points_earned=points_earned,
        points_possible=points_possible,
        answers=attempt_data.answers,
        results={"questions": results},
        time_spent_seconds=attempt_data.time_spent_seconds,
        passed=1 if passed else 0,
        started_at=datetime.utcnow(),
        finished_at=datetime.utcnow(),
    )
    
    db.add(attempt)
    db.commit()
    db.refresh(attempt)
    
    return AttemptResponse.from_orm(attempt)


@router.get("/{quiz_id}/attempts", response_model=List[AttemptResponse])
async def get_attempts(
    quiz_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Get user's attempts for a quiz"""
    
    attempts = db.query(Attempt).filter(
        Attempt.quiz_id == quiz_id,
        Attempt.user_id == current_user.id
    ).order_by(Attempt.created_at.desc()).all()
    
    return [AttemptResponse.from_orm(attempt) for attempt in attempts]

