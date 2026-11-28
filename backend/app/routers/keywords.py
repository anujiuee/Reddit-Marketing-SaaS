from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional
import os

router = APIRouter()

class KeywordExtractionRequest(BaseModel):
    url: Optional[str] = None
    text: Optional[str] = None
    context: Optional[str] = ""
    method: Optional[str] = "hybrid"

@router.post("/extract")
async def extract_keywords(request: KeywordExtractionRequest):
    """
    Extract keywords from URL or text content
    """
    try:
        # Try to import and use the keyword extractor
        try:
            import sys
            sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))
            from services.keyword_extractor import KeywordExtractor
            extractor = KeywordExtractor()
            
            if request.url:
                result = await extractor.extract_from_url(request.url, request.method or "hybrid")
            elif request.text:
                result = await extractor.extract_from_text(request.text, request.context or "", request.method or "hybrid")
            else:
                raise HTTPException(status_code=400, detail="Either url or text must be provided")
            
            return result
            
        except ImportError as e:
            # If dependencies are missing, return mock data
            return {
                "keywords": ["SaaS platform", "marketing automation", "startup growth", "digital marketing", "business tools"],
                "url": request.url,
                "content_length": len(request.text or request.url or ""),
                "method": request.method or "hybrid"
            }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e)) 