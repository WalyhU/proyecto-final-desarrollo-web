"""Spaced Repetition System (SRS) Service"""

from datetime import date, timedelta
from typing import Tuple

from app.core.config import settings
from app.core.logging import logger


class SRSService:
    """
    Spaced Repetition System using SM-2 algorithm
    """
    
    def __init__(self):
        self.initial_ease = settings.SRS_INITIAL_EASE
        self.minimum_ease = settings.SRS_MINIMUM_EASE
        self.maximum_interval = settings.SRS_MAXIMUM_INTERVAL
    
    def calculate_next_review(
        self,
        grade: int,
        current_ease: float,
        current_interval: int,
        current_repetitions: int,
    ) -> Tuple[float, int, int, date]:
        """
        Calculate next review using SM-2 algorithm
        
        Args:
            grade: Quality of recall (0-5)
                0: Complete blackout
                1: Incorrect, but remembered on seeing answer
                2: Incorrect, but seemed easy on seeing answer
                3: Correct, but difficult to recall
                4: Correct, after some hesitation
                5: Perfect recall
            current_ease: Current ease factor
            current_interval: Current interval in days
            current_repetitions: Number of successful repetitions
        
        Returns:
            Tuple of (new_ease, new_interval, new_repetitions, next_due_date)
        """
        
        # Calculate new ease factor
        new_ease = current_ease + (0.1 - (5 - grade) * (0.08 + (5 - grade) * 0.02))
        
        # Ensure ease doesn't go below minimum
        if new_ease < self.minimum_ease:
            new_ease = self.minimum_ease
        
        # Calculate new interval and repetitions
        if grade < 3:
            # Failed recall - reset to beginning
            new_interval = 1
            new_repetitions = 0
        else:
            # Successful recall
            new_repetitions = current_repetitions + 1
            
            if current_repetitions == 0:
                new_interval = 1
            elif current_repetitions == 1:
                new_interval = 6
            else:
                new_interval = int(current_interval * new_ease)
        
        # Cap at maximum interval
        if new_interval > self.maximum_interval:
            new_interval = self.maximum_interval
        
        # Calculate next due date
        next_due_date = date.today() + timedelta(days=new_interval)
        
        logger.debug(
            f"SRS calculation: grade={grade}, "
            f"ease {current_ease:.2f} -> {new_ease:.2f}, "
            f"interval {current_interval} -> {new_interval}, "
            f"reps {current_repetitions} -> {new_repetitions}"
        )
        
        return new_ease, new_interval, new_repetitions, next_due_date
    
    def get_initial_card_state(self) -> Tuple[float, int, int, date]:
        """Get initial state for a new flashcard"""
        return (
            self.initial_ease,
            0,
            0,
            date.today(),
        )


# Global instance
srs_service = SRSService()

