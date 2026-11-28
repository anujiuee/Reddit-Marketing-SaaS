from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Optional

router = APIRouter()

class CampaignCreate(BaseModel):
    name: str
    description: Optional[str] = None
    target_url: str
    keywords: Optional[List[str]] = []

class CampaignResponse(BaseModel):
    id: int
    name: str
    description: Optional[str]
    target_url: str
    keywords: Optional[List[str]]
    status: str
    created_at: str
    comments_generated: int = 0
    engagement: float = 0.0

@router.get("/")
async def get_campaigns():
    """
    Get all campaigns (mock data for now)
    """
    # Mock data - in real implementation, this would query the database
    return [
        {
            "id": 1,
            "name": "SaaS Launch Campaign",
            "description": "Promote our new SaaS product",
            "target_url": "https://mywebsite.com",
            "keywords": ["SaaS", "productivity", "startup"],
            "status": "active",
            "created_at": "2024-01-15T10:00:00Z",
            "comments_generated": 23,
            "engagement": 15.2
        }
    ]

@router.post("/")
async def create_campaign(campaign: CampaignCreate):
    """
    Create a new campaign
    """
    # Mock response - in real implementation, this would save to database
    return {
        "id": 1,
        "name": campaign.name,
        "description": campaign.description,
        "target_url": campaign.target_url,
        "keywords": campaign.keywords,
        "status": "active",
        "created_at": "2024-01-20T10:00:00Z",
        "comments_generated": 0,
        "engagement": 0.0
    }

@router.get("/{campaign_id}")
async def get_campaign(campaign_id: int):
    """
    Get a specific campaign
    """
    # Mock response
    if campaign_id == 1:
        return {
            "id": 1,
            "name": "SaaS Launch Campaign",
            "description": "Promote our new SaaS product",
            "target_url": "https://mywebsite.com",
            "keywords": ["SaaS", "productivity", "startup"],
            "status": "active",
            "created_at": "2024-01-15T10:00:00Z",
            "comments_generated": 23,
            "engagement": 15.2
        }
    else:
        raise HTTPException(status_code=404, detail="Campaign not found") 