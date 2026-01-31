from fastapi import APIRouter

router = APIRouter()


@router.get("/", tags=["root"])
async def root():
    """Root endpoint"""
    return {
        "message": "Portfolio Admin API",
        "version": "1.0.0",
        "endpoints": {
            "profile": "/api/admin/profile",
            "projects": "/api/admin/projects",
            "skills": "/api/admin/skills",
            "resume": "/api/admin/resume"
        }
    }


@router.get("/health", tags=["health"])
async def health():
    """Health check endpoint"""
    return {"status": "ok"}
