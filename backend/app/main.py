from fastapi import FastAPI

app = FastAPI(
    title="Classroom Companion API",
    description="AI-powered classroom management and assignment tracking system",
    version="0.1.0",
)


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
