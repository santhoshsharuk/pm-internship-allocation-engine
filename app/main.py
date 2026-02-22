"""FastAPI application entry point."""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pathlib import Path

from app.routes import match, health
from app.utils.logger import logger

# ── Initialize App ──
app = FastAPI(
    title="AI Smart Internship Matching Engine",
    description="AI-powered system matching candidate resumes with internship opportunities",
    version="1.0.0",
)

# ── CORS ──
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ── Routes ──
app.include_router(health.router, tags=["Health"])
app.include_router(match.router, tags=["Matching"])

# ── Static Files (Frontend) ──
frontend_dir = Path(__file__).parent.parent / "frontend"
if frontend_dir.exists():
    app.mount("/static", StaticFiles(directory=str(frontend_dir)), name="static")


@app.get("/")
async def serve_frontend():
    """Serve the frontend application."""
    index_path = frontend_dir / "index.html"
    if index_path.exists():
        return FileResponse(str(index_path))
    return {"message": "AI Internship Matching Engine API", "docs": "/docs"}


@app.on_event("startup")
async def startup_event():
    """Pre-load data on startup."""
    from app.services.internship_service import load_internships
    from app.config.settings import is_gemini_available

    try:
        internships = load_internships()
        logger.info(f"✅ Loaded {len(internships)} internships at startup")
    except Exception as e:
        logger.error(f"❌ Failed to load internships: {e}")

    if is_gemini_available():
        logger.info("✅ Gemini API key configured")
    else:
        logger.warning("⚠️  Gemini API key not set — running in rule-based mode only")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
