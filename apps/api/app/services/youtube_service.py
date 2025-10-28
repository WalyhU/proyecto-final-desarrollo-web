"""YouTube Service (MCP Tool)"""

from googleapiclient.discovery import build
from youtube_transcript_api import YouTubeTranscriptApi
from typing import List, Dict, Any, Optional
from datetime import datetime

from app.core.config import settings
from app.core.logging import logger
from app.core.redis import redis_client


class YouTubeService:
    """Service for YouTube Data API"""
    
    def __init__(self):
        self._youtube = None
        self._api_key = settings.YOUTUBE_API_KEY
    
    @property
    def youtube(self):
        """Lazy initialization of YouTube client"""
        if self._youtube is None:
            if not self._api_key or self._api_key == "":
                logger.warning("YOUTUBE_API_KEY not configured. YouTube features will be disabled.")
                return None
            try:
                self._youtube = build('youtube', 'v3', developerKey=self._api_key)
            except Exception as e:
                logger.error(f"Failed to initialize YouTube client: {e}")
                return None
        return self._youtube
    
    async def search_videos(
        self,
        query: str,
        max_results: int = 10,
        language: str = "es",
        captions_only: bool = True,
    ) -> List[Dict[str, Any]]:
        """Search for YouTube videos"""
        
        if not self.youtube:
            logger.warning("YouTube client not configured. Returning empty results.")
            return []
        
        # Check cache
        cache_key = f"youtube:search:{query}:{max_results}:{language}"
        cached = redis_client.get(cache_key)
        if cached:
            logger.info("Returning cached YouTube search results")
            return cached
        
        try:
            # Search request
            search_params = {
                "q": query,
                "part": "snippet",
                "type": "video",
                "maxResults": max_results,
                "relevanceLanguage": language,
                "videoCaption": "closedCaption" if captions_only else "any",
                "order": "relevance",
            }
            
            search_response = self.youtube.search().list(**search_params).execute()
            
            video_ids = [item["id"]["videoId"] for item in search_response.get("items", [])]
            
            if not video_ids:
                return []
            
            # Get video details
            videos_response = self.youtube.videos().list(
                part="snippet,contentDetails,statistics",
                id=",".join(video_ids)
            ).execute()
            
            results = []
            for item in videos_response.get("items", []):
                video_data = {
                    "video_id": item["id"],
                    "title": item["snippet"]["title"],
                    "description": item["snippet"]["description"],
                    "channel_id": item["snippet"]["channelId"],
                    "channel_name": item["snippet"]["channelTitle"],
                    "published_at": item["snippet"]["publishedAt"],
                    "thumbnail_url": item["snippet"]["thumbnails"]["high"]["url"],
                    "duration": item["contentDetails"]["duration"],
                    "view_count": int(item["statistics"].get("viewCount", 0)),
                    "like_count": int(item["statistics"].get("likeCount", 0)),
                    "captions_available": True,  # We filtered for captions
                    "language": language,
                    "url": f"https://www.youtube.com/watch?v={item['id']}",
                }
                results.append(video_data)
            
            # Cache for 24 hours
            redis_client.set(cache_key, results, ttl=settings.YOUTUBE_CACHE_TTL)
            
            return results
        
        except Exception as e:
            logger.error(f"YouTube search error: {e}")
            logger.warning("YouTube API failed, returning empty results")
            return []  # Return empty instead of raising
    
    async def get_captions(
        self,
        video_id: str,
        language: str = "es",
    ) -> Optional[Dict[str, Any]]:
        """Get video captions/transcript"""
        
        # Check cache
        cache_key = f"youtube:captions:{video_id}:{language}"
        cached = redis_client.get(cache_key)
        if cached:
            logger.info("Returning cached captions")
            return cached
        
        try:
            # Try to get transcript
            transcript_list = YouTubeTranscriptApi.list_transcripts(video_id)
            
            # Try to find requested language
            try:
                transcript = transcript_list.find_transcript([language, 'en'])
                captions = transcript.fetch()
                
                # Format captions
                full_text = " ".join([item["text"] for item in captions])
                
                result = {
                    "video_id": video_id,
                    "language": transcript.language_code,
                    "is_generated": transcript.is_generated,
                    "text": full_text,
                    "segments": captions,
                }
                
                # Cache for 7 days
                redis_client.set(cache_key, result, ttl=604800)
                
                return result
            
            except Exception as e:
                logger.warning(f"Could not find transcript for {video_id}: {e}")
                return None
        
        except Exception as e:
            logger.error(f"Failed to get captions for {video_id}: {e}")
            return None
    
    async def get_video_metadata(self, video_id: str) -> Optional[Dict[str, Any]]:
        """Get video metadata"""
        
        cache_key = f"youtube:metadata:{video_id}"
        cached = redis_client.get(cache_key)
        if cached:
            return cached
        
        try:
            response = self.youtube.videos().list(
                part="snippet,contentDetails,statistics",
                id=video_id
            ).execute()
            
            if not response.get("items"):
                return None
            
            item = response["items"][0]
            metadata = {
                "video_id": video_id,
                "title": item["snippet"]["title"],
                "description": item["snippet"]["description"],
                "channel_id": item["snippet"]["channelId"],
                "channel_name": item["snippet"]["channelTitle"],
                "published_at": item["snippet"]["publishedAt"],
                "thumbnail_url": item["snippet"]["thumbnails"]["high"]["url"],
                "duration": item["contentDetails"]["duration"],
                "view_count": int(item["statistics"].get("viewCount", 0)),
            }
            
            redis_client.set(cache_key, metadata, ttl=settings.YOUTUBE_CACHE_TTL)
            
            return metadata
        
        except Exception as e:
            logger.error(f"Failed to get metadata for {video_id}: {e}")
            return None


# Global instance
youtube_service = YouTubeService()

