from fastapi import APIRouter
from typing import Optional

router = APIRouter()

@router.get("/dashboard")
async def get_dashboard_stats():
    """
    Get dashboard statistics
    """
    return {
        "total_campaigns": 3,
        "active_campaigns": 2,
        "total_comments": 142,
        "engagement_rate": 24.5,
        "subreddits_monitored": 18,
        "recent_activity": [
            {
                "action": "Comment posted",
                "target": "r/entrepreneur - Looking for SaaS alternatives",
                "time": "2 minutes ago",
                "status": "success"
            },
            {
                "action": "Keywords extracted", 
                "target": "competitor-website.com",
                "time": "1 hour ago",
                "status": "success"
            }
        ]
    }

@router.get("/campaigns")
async def get_campaign_performance(campaign_id: Optional[int] = None):
    """
    Get campaign performance analytics
    """
    return {
        "campaign_id": campaign_id,
        "comments_generated": 45,
        "engagement_rate": 18.3,
        "upvotes_received": 234,
        "replies_generated": 12,
        "subreddits_engaged": 8
    }

@router.get("/engagement")
async def get_engagement_trends(period: str = "7d"):
    """
    Get engagement trends over time
    """
    return {
        "period": period,
        "trends": {
            "comments": [12, 15, 18, 22, 19, 25, 28],
            "upvotes": [45, 52, 61, 58, 67, 74, 82],
            "engagement_rate": [12.3, 14.1, 16.8, 15.9, 18.2, 19.7, 21.4]
        },
        "labels": ["Day 1", "Day 2", "Day 3", "Day 4", "Day 5", "Day 6", "Day 7"]
    } 