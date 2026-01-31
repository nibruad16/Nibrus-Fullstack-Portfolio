from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.routes import admin, profile, projects, skills, resume

# Create FastAPI app
app = FastAPI(
    title="Portfolio Admin API",
    description="Admin API for managing portfolio content",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(admin.router)
app.include_router(profile.router)
app.include_router(projects.router)
app.include_router(skills.router)
app.include_router(resume.router)


@app.on_event("startup")
async def startup_event():
    """Startup event"""
    print("🚀 FastAPI server starting...")


@app.on_event("shutdown")
async def shutdown_event():
    """Shutdown event"""
    print("🛑 FastAPI server shutting down...")


if __name__ == "__main__":
    import uvicorn
    
    uvicorn.run(
        "app.main:app",
        host=settings.api_host,
        port=settings.api_port,
        reload=True if settings.environment == "development" else False
    )
