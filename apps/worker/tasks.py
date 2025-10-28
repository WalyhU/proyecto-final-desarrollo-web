"""
Background tasks
"""

import sys
import os

# Add API app to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../api'))

from app.core.database import SessionLocal
from app.models.resource import Resource, Summary
from app.models.flashcard import Flashcard
from app.services.openai_service import openai_service
from app.services.youtube_service import youtube_service
from app.core.logging import logger


def generate_resource_summary(resource_id: int):
    """
    Task: Generate AI summary for a resource
    """
    logger.info(f"Task: Generating summary for resource {resource_id}")
    
    db = SessionLocal()
    
    try:
        # Get resource
        resource = db.query(Resource).filter(Resource.id == resource_id).first()
        
        if not resource:
            logger.error(f"Resource {resource_id} not found")
            return {"error": "Resource not found"}
        
        # Get content
        content = ""
        if resource.source == "youtube" and resource.external_id:
            captions_data = youtube_service.get_captions(
                video_id=resource.external_id,
                language=resource.language,
            )
            if captions_data:
                content = captions_data["text"]
        
        if not content:
            logger.warning(f"No content available for resource {resource_id}")
            return {"error": "No content available"}
        
        # Generate summary
        summary_data = openai_service.generate_summary(
            content=content,
            level="intermediate",
            max_length=600,
        )
        
        # Create summary
        summary = Summary(
            resource_id=resource_id,
            text=summary_data["summary"],
            key_points=summary_data.get("key_points", []),
            glossary=summary_data.get("glossary", {}),
            examples=summary_data.get("examples", []),
        )
        db.add(summary)
        db.flush()
        
        # Create flashcards
        flashcard_count = 0
        for card_data in summary_data.get("flashcards", []):
            flashcard = Flashcard(
                lesson_id=resource.lesson_id,
                front=card_data["front"],
                back=card_data["back"],
            )
            db.add(flashcard)
            flashcard_count += 1
        
        db.commit()
        
        logger.info(f"Summary created for resource {resource_id} with {flashcard_count} flashcards")
        
        return {
            "resource_id": resource_id,
            "summary_id": summary.id,
            "flashcard_count": flashcard_count,
        }
    
    except Exception as e:
        logger.error(f"Failed to generate summary: {e}")
        db.rollback()
        return {"error": str(e)}
    
    finally:
        db.close()


def generate_module_quiz(module_id: int, num_questions: int = 10):
    """
    Task: Generate quiz for a module
    """
    logger.info(f"Task: Generating quiz for module {module_id}")
    
    db = SessionLocal()
    
    try:
        from app.models.curriculum import Module
        from app.models.quiz import Quiz, Question
        
        # Get module
        module = db.query(Module).filter(Module.id == module_id).first()
        
        if not module:
            logger.error(f"Module {module_id} not found")
            return {"error": "Module not found"}
        
        # Generate quiz
        topic = f"{module.title} - {module.description or ''}"
        
        quiz_data = openai_service.generate_quiz(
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
        question_count = 0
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
            question_count += 1
        
        db.commit()
        
        logger.info(f"Quiz created for module {module_id} with {question_count} questions")
        
        return {
            "module_id": module_id,
            "quiz_id": quiz.id,
            "question_count": question_count,
        }
    
    except Exception as e:
        logger.error(f"Failed to generate quiz: {e}")
        db.rollback()
        return {"error": str(e)}
    
    finally:
        db.close()


def index_youtube_video(video_id: str):
    """
    Task: Index a YouTube video in catalog
    """
    logger.info(f"Task: Indexing YouTube video {video_id}")
    
    db = SessionLocal()
    
    try:
        from app.models.integration import YoutubeCatalog
        
        # Check if already indexed
        existing = db.query(YoutubeCatalog).filter(YoutubeCatalog.video_id == video_id).first()
        if existing:
            logger.info(f"Video {video_id} already indexed")
            return {"video_id": video_id, "status": "already_indexed"}
        
        # Get metadata
        metadata = youtube_service.get_video_metadata(video_id)
        
        if not metadata:
            logger.error(f"Could not fetch metadata for video {video_id}")
            return {"error": "Could not fetch metadata"}
        
        # Create catalog entry
        catalog_entry = YoutubeCatalog(
            video_id=video_id,
            title=metadata.get("title"),
            description=metadata.get("description"),
            channel_id=metadata.get("channel_id"),
            channel_name=metadata.get("channel_name"),
            duration_seconds=0,  # Parse from ISO duration if needed
            view_count=metadata.get("view_count"),
            published_at=metadata.get("published_at"),
            thumbnail_url=metadata.get("thumbnail_url"),
            metadata=metadata,
        )
        
        db.add(catalog_entry)
        db.commit()
        
        logger.info(f"Video {video_id} indexed successfully")
        
        return {
            "video_id": video_id,
            "status": "indexed",
            "title": metadata.get("title"),
        }
    
    except Exception as e:
        logger.error(f"Failed to index video: {e}")
        db.rollback()
        return {"error": str(e)}
    
    finally:
        db.close()


def schedule_srs_reviews():
    """
    Task: Schedule SRS reviews for due flashcards
    """
    logger.info("Task: Scheduling SRS reviews")
    
    from datetime import date
    from app.models.flashcard import Flashcard
    
    db = SessionLocal()
    
    try:
        # Get flashcards due for review
        due_cards = db.query(Flashcard).filter(Flashcard.due_date <= date.today()).count()
        
        logger.info(f"Found {due_cards} flashcards due for review")
        
        return {"due_cards": due_cards}
    
    except Exception as e:
        logger.error(f"Failed to schedule SRS reviews: {e}")
        return {"error": str(e)}
    
    finally:
        db.close()

