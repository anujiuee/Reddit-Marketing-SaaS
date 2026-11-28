from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Optional
import os

router = APIRouter()

class RedditSearchRequest(BaseModel):
    keywords: List[str]
    subreddits: Optional[List[str]] = None
    sort: Optional[str] = "new"
    limit: Optional[int] = 50
    time_filter: Optional[str] = "week"

@router.post("/search")
async def search_reddit_posts(request: RedditSearchRequest):
    """
    Search Reddit for relevant posts
    """
    try:
        # Try to use real Reddit service
        try:
            client_id = os.getenv("REDDIT_CLIENT_ID")
            client_secret = os.getenv("REDDIT_CLIENT_SECRET")
            
            if client_id and client_secret:
                import sys
                sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))
                from services.reddit_service import RedditService
                
                reddit_service = RedditService(
                    client_id=client_id,
                    client_secret=client_secret
                )
                
                results = await reddit_service.search_posts(
                    keywords=request.keywords,
                    subreddits=request.subreddits,
                    sort=request.sort or "new",
                    limit=request.limit or 50,
                    time_filter=request.time_filter or "week"
                )
                
                return results
            else:
                # Return mock data if no Reddit credentials
                return [
                    {
                        "id": "1",
                        "title": f"Looking for tools related to {', '.join(request.keywords[:2])}",
                        "content": "I've been searching for solutions that help with productivity and automation...",
                        "subreddit": "entrepreneur",
                        "author": "business_owner",
                        "score": 156,
                        "comments": 23,
                        "created": "2 hours ago",
                        "sentiment": "neutral",
                        "relevanceScore": 85,
                        "url": "https://reddit.com/r/entrepreneur/comments/example1"
                    },
                    {
                        "id": "2", 
                        "title": f"Best {request.keywords[0] if request.keywords else 'business'} tools?",
                        "content": "My startup needs better tools for growth and marketing automation...",
                        "subreddit": "startups",
                        "author": "startup_founder",
                        "score": 89,
                        "comments": 15,
                        "created": "4 hours ago",
                        "sentiment": "positive",
                        "relevanceScore": 92,
                        "url": "https://reddit.com/r/startups/comments/example2"
                    }
                ]
                
        except ImportError:
            # Fallback mock data
            return [
                {
                    "id": "mock1",
                    "title": "Discussion about business tools and automation",
                    "content": "Looking for recommendations on the best tools for...",
                    "subreddit": "entrepreneur",
                    "author": "business_user",
                    "score": 45,
                    "comments": 12,
                    "created": "1 hour ago",
                    "sentiment": "neutral",
                    "relevanceScore": 75,
                    "url": "https://reddit.com/r/entrepreneur/comments/mock1"
                }
            ]
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/posts/{post_id}/comments")
async def get_post_comments(post_id: str, limit: int = 50):
    """
    Get comments from a specific Reddit post
    """
    # Return mock comments for now
    return [
        {
            "id": "comment1",
            "body": "Great question! I've been looking for similar solutions.",
            "author": "helpful_user",
            "score": 12,
            "created_utc": "2024-01-20T10:00:00Z"
        }
    ] 