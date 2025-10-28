"""SRS (Spaced Repetition System) endpoints"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from datetime import date
from typing import List

from app.core.database import get_db
from app.api.dependencies import get_current_user
from app.schemas.flashcard import FlashcardResponse, SRSReviewCreate, SRSReviewResponse
from app.models.user import User
from app.models.flashcard import Flashcard, SRSReview
from app.services.srs_service import srs_service

router = APIRouter()


@router.get("/due", response_model=List[FlashcardResponse])
async def get_due_cards(
    limit: int = 20,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Get flashcards due for review"""
    
    # Get cards due today or earlier
    due_cards = db.query(Flashcard).filter(
        Flashcard.due_date <= date.today()
    ).order_by(Flashcard.due_date).limit(limit).all()
    
    return [FlashcardResponse.from_orm(card) for card in due_cards]


@router.post("/review", response_model=SRSReviewResponse)
async def record_review(
    review_data: SRSReviewCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Record a flashcard review"""
    
    # Get flashcard
    flashcard = db.query(Flashcard).filter(Flashcard.id == review_data.flashcard_id).first()
    
    if not flashcard:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Flashcard not found",
        )
    
    # Calculate next review using SRS algorithm
    new_ease, new_interval, new_repetitions, next_due_date = srs_service.calculate_next_review(
        grade=review_data.grade,
        current_ease=flashcard.ease_factor,
        current_interval=flashcard.interval,
        current_repetitions=flashcard.repetitions,
    )
    
    # Update flashcard
    previous_ease = flashcard.ease_factor
    previous_interval = flashcard.interval
    
    flashcard.ease_factor = new_ease
    flashcard.interval = new_interval
    flashcard.repetitions = new_repetitions
    flashcard.due_date = next_due_date
    
    # Create review record
    review = SRSReview(
        flashcard_id=flashcard.id,
        user_id=current_user.id,
        grade=review_data.grade,
        previous_ease=previous_ease,
        new_ease=new_ease,
        previous_interval=previous_interval,
        new_interval=new_interval,
        next_due_date=next_due_date,
        review_time_seconds=review_data.review_time_seconds,
    )
    
    db.add(review)
    db.commit()
    db.refresh(review)
    
    return SRSReviewResponse.from_orm(review)


@router.get("/stats")
async def get_srs_stats(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Get SRS statistics"""
    
    total_cards = db.query(Flashcard).count()
    due_today = db.query(Flashcard).filter(Flashcard.due_date == date.today()).count()
    overdue = db.query(Flashcard).filter(Flashcard.due_date < date.today()).count()
    
    total_reviews = db.query(SRSReview).filter(SRSReview.user_id == current_user.id).count()
    
    return {
        "total_cards": total_cards,
        "due_today": due_today,
        "overdue": overdue,
        "total_reviews": total_reviews,
    }


@router.get("/lesson/{lesson_id}", response_model=List[FlashcardResponse])
async def get_lesson_flashcards(
    lesson_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Get all flashcards for a lesson"""
    
    flashcards = db.query(Flashcard).filter(Flashcard.lesson_id == lesson_id).all()
    
    return [FlashcardResponse.from_orm(card) for card in flashcards]

