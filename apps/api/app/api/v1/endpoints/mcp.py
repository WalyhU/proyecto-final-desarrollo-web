
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List, Dict, Any

from app.core.database import get_db
from app.api.dependencies import get_current_user
from app.models.user import User
from app.services.youtube_service import youtube_service
from app.core.logging import logger

router = APIRouter()


@router.post("/youtube/search")
async def youtube_search(
    query: str,
    max_results: int = 10,
    language: str = "es",
    captions_only: bool = True,
    current_user: User = Depends(get_current_user),
):
    """
    MCP Tool: Search YouTube videos
    
    Params:
        query: Search query
        max_results: Maximum number of results (default: 10)
        language: Language filter (default: "es")
        captions_only: Only return videos with captions (default: True)
    
    Returns:
        List of video metadata
    """
    
    try:
        logger.info(f"YouTube search: {query}")
        
        results = await youtube_service.search_videos(
            query=query,
            max_results=max_results,
            language=language,
            captions_only=captions_only,
        )
        
        return {
            "query": query,
            "count": len(results),
            "results": results,
        }
    
    except Exception as e:
        logger.error(f"YouTube search failed: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"YouTube search failed: {str(e)}",
        )


@router.post("/youtube/captions")
async def youtube_captions(
    video_id: str,
    language: str = "es",
    current_user: User = Depends(get_current_user),
):
    """
    MCP Tool: Get YouTube video captions
    
    Params:
        video_id: YouTube video ID
        language: Caption language (default: "es")
    
    Returns:
        Video captions/transcript
    """
    
    try:
        logger.info(f"Fetching captions for video: {video_id}")
        
        captions = await youtube_service.get_captions(
            video_id=video_id,
            language=language,
        )
        
        if not captions:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Captions not available for this video",
            )
        
        return captions
    
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Failed to get captions: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to get captions: {str(e)}",
        )


@router.get("/youtube/metadata/{video_id}")
async def youtube_metadata(
    video_id: str,
    current_user: User = Depends(get_current_user),
):
    """
    MCP Tool: Get YouTube video metadata
    
    Params:
        video_id: YouTube video ID
    
    Returns:
        Video metadata
    """
    
    try:
        metadata = await youtube_service.get_video_metadata(video_id)
        
        if not metadata:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Video not found",
            )
        
        return metadata
    
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Failed to get metadata: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to get metadata: {str(e)}",
        )


@router.get("/tools")
async def list_mcp_tools(current_user: User = Depends(get_current_user)):
    """List available MCP tools"""
    
    return {
        "tools": [
            {
                "name": "youtube.search",
                "description": "Search for YouTube videos",
                "params": {
                    "query": {"type": "string", "required": True},
                    "maxResults": {"type": "number", "default": 10},
                    "lang": {"type": "string", "default": "es"},
                    "captionsOnly": {"type": "boolean", "default": True},
                },
                "endpoint": "/api/v1/mcp/youtube/search",
            },
            {
                "name": "youtube.get_captions",
                "description": "Get video captions/transcript",
                "params": {
                    "videoId": {"type": "string", "required": True},
                    "lang": {"type": "string", "default": "es"},
                },
                "endpoint": "/api/v1/mcp/youtube/captions",
            },
            {
                "name": "youtube.get_metadata",
                "description": "Get video metadata",
                "params": {
                    "videoId": {"type": "string", "required": True},
                },
                "endpoint": "/api/v1/mcp/youtube/metadata/{videoId}",
            },
        ]
    }

