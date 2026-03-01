"""
Health check endpoints
"""
from fastapi import APIRouter
from datetime import datetime
from core.config import settings

router = APIRouter()


@router.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat(),
        "version": settings.APP_VERSION,
        "environment": settings.ENVIRONMENT
    }


@router.get("/status")
async def status():
    """Detailed status endpoint"""
    return {
        "application": {
            "name": settings.APP_NAME,
            "version": settings.APP_VERSION,
            "environment": settings.ENVIRONMENT
        },
        "services": {
            "api": "operational",
            "vector_db": "operational",  # TODO: Check actual status
            "llm": "operational"  # TODO: Check actual status
        },
        "timestamp": datetime.utcnow().isoformat()
    }
