
from fastapi import FastAPI

from app.api.auth import router as auth_router


app = FastAPI(
    title="Classroom Companion API",
    description="AI-powered classroom management and assignment tracking system",
    version="0.1.0",
)

# Register authentication routes.
app.include_router(auth_router, prefix="/api/v1")


@app.get("/")
async def root():
    return {
        "message": "Welcome to Classroom Companion API",
        "status": "running",
        "version": "0.1.0",
    }


@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "service": "classroom-companion",
    }
