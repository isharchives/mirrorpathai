from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.db.database import engine
from app.db.base import Base

from app.routers.auth import router as auth_router

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="MirrorPathAI API",
    version="1.0.0",
    description="Backend API for MirrorPathAI"
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://localhost:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Root
@app.get("/")
def root():
    return {
        "message": "Welcome to MirrorPathAI Backend 🚀"
    }

# Health Check
@app.get("/health")
def health():
    return {
        "status": "healthy"
    }

# Routers
app.include_router(auth_router)