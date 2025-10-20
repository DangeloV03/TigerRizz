"""
main.py - FastAPI Application Entry Point

This is the main FastAPI application that handles all our API routes.
It includes CORS middleware for mobile app communication.
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Import our routers
from routers import users, swipes

# Global database session (we'll set this up)
database = None

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan manager - handles startup and shutdown"""
    # Startup
    print("🚀 Starting TigerRizz API...")
    print(f"Environment: {'Development' if os.getenv('DEBUG', 'False') == 'True' else 'Production'}")
    
    # Initialize database connection here
    from database.connection import init_database
    init_database()
    
    yield
    
    # Shutdown
    print("🛑 Shutting down TigerRizz API...")

# Create FastAPI app
app = FastAPI(
    title="TigerRizz API",
    description="Backend API for TigerRizz dating app",
    version="1.0.0",
    lifespan=lifespan
)

# CORS middleware - allows mobile app to communicate with backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify your mobile app's origin
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(users.router, prefix="/api/users", tags=["users"])
app.include_router(swipes.router, prefix="/api/swipes", tags=["swipes"])

@app.get("/")
async def root():
    """Root endpoint - API health check"""
    return {
        "message": "🐯 TigerRizz API is running!",
        "version": "1.0.0",
        "status": "healthy"
    }

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "message": "API is running"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True  # Auto-reload on code changes
    )
