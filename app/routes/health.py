"""Health check endpoint."""

from fastapi import APIRouter
from app.services.internship_service import get_internship_count
from app.config.settings import is_gemini_available

router = APIRouter()


@router.get("/api/health")
async def health_check():
    """Return system health status."""
    return {
        "status": "ok",
        "internship_count": get_internship_count(),
        "gemini_available": is_gemini_available(),
        "version": "1.0.0",
    }
