"""Resource endpoints"""

from fastapi import APIRouter, Depends, HTTPException, status, BackgroundTasks
from sqlalchemy.orm import Session
from redis import Redis

from app.core.database import get_db
from app.api.dependencies import get_current_user
from app.models.user import User
from app.models.resource import Resource, Summary
from app.models.curriculum import Lesson
from app.models.flashcard import Flashcard
from app.services.openai_service import openai_service
from app.services.youtube_service import youtube_service
from app.core.config import settings
from app.core.logging import logger

router = APIRouter()


@router.post("/{resource_id}/summarize")
async def generate_summary(
    resource_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Generate AI summary for a resource"""
    
    # Get resource
    resource = db.query(Resource).join(Lesson).filter(Resource.id == resource_id).first()
    
    if not resource:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Resource not found",
        )
    
    # Check if summary already exists
    existing_summary = db.query(Summary).filter(Summary.resource_id == resource_id).first()
    if existing_summary:
        return {"message": "Summary already exists", "summary": existing_summary}
    
    # Get content
    content = ""
    if resource.source == "youtube" and resource.external_id:
        logger.info(f"Fetching captions for video {resource.external_id}")
        try:
            captions_data = await youtube_service.get_captions(
                video_id=resource.external_id,
                language=resource.language or "es",
            )
            if captions_data:
                content = captions_data["text"]
            else:
                # Use placeholder content if captions not available
                logger.warning(f"Captions not available for video {resource.external_id}, using placeholder")
                content = f"""
                Video: {resource.title}
                
                Este es un video educativo sobre el tema propuesto. 
                Para un resumen completo, habilita YouTube API en Google Cloud Console.
                
                Mientras tanto, aquí tienes los conceptos clave basados en el título:
                - Introducción al tema
                - Conceptos fundamentales
                - Ejemplos prácticos
                - Ejercicios recomendados
                
                Descripción del recurso: {resource.extra_metadata.get('description', 'No disponible') if resource.extra_metadata else 'Video educativo'}
                """
        except Exception as e:
            logger.warning(f"Error fetching captions: {e}, using placeholder")
            content = f"Video educativo: {resource.title}. Contenido relacionado con el tema de la lección."
    else:
        # For other sources, use description or fetch content
        content = resource.extra_metadata.get("description", "") if resource.extra_metadata else ""
        if not content:
            content = f"Recurso: {resource.title}. Tipo: {resource.type}. Fuente: {resource.source}."
    
    if not content or len(content) < 50:
        content = f"""
        Recurso de aprendizaje: {resource.title}
        
        Este es un material educativo importante para tu objetivo de aprendizaje.
        Te recomendamos estudiarlo cuidadosamente y tomar notas de los conceptos clave.
        """
    
    # Generate summary
    try:
        logger.info(f"Generating summary for resource {resource_id}")
        
        summary_data = await openai_service.generate_summary(
            content=content,
            level="intermediate",  # TODO: use user's level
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
        
        # Create flashcards from summary
        for card_data in summary_data.get("flashcards", []):
            flashcard = Flashcard(
                lesson_id=resource.lesson_id,
                front=card_data["front"],
                back=card_data["back"],
            )
            db.add(flashcard)
        
        db.commit()
        db.refresh(summary)
        
        logger.info(f"Summary created for resource {resource_id}")
        
        return {
            "message": "Summary generated successfully",
            "summary": summary,
        }
    
    except Exception as e:
        logger.error(f"Failed to generate summary: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to generate summary: {str(e)}",
        )


@router.get("/{resource_id}")
async def get_resource(
    resource_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Get resource details"""
    
    resource = db.query(Resource).filter(Resource.id == resource_id).first()
    
    if not resource:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Resource not found",
        )
    
    # Get summary if exists
    summary = db.query(Summary).filter(Summary.resource_id == resource_id).first()
    
    return {
        "resource": resource,
        "summary": summary,
    }


@router.get("/{resource_id}/summary")
async def get_resource_summary(
    resource_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Get summary for a resource if it exists"""
    
    # Get summary
    summary = db.query(Summary).filter(Summary.resource_id == resource_id).first()
    
    if not summary:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Summary not found for this resource",
        )
    
    return summary

