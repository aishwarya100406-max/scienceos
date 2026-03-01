"""
ScienceOS - Main FastAPI Application
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
import logging

from api.routes import literature, hypothesis, chat, health
from core.config import settings
from core.logging_config import setup_logging

# Setup logging
setup_logging()
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan events"""
    logger.info(f"Starting {settings.APP_NAME} v{settings.APP_VERSION}")
    logger.info(f"Environment: {settings.ENVIRONMENT}")
    logger.info("=" * 60)
    logger.info(f"🚀 Backend API: http://{settings.API_HOST}:{settings.API_PORT}")
    logger.info(f"📚 API Docs: http://{settings.API_HOST}:{settings.API_PORT}/docs")
    logger.info(f"🌐 Frontend: http://localhost:5173")
    logger.info("=" * 60)
    
    # Initialize services here
    # await initialize_vector_db()
    # await initialize_knowledge_graph()
    
    yield
    
    # Cleanup
    logger.info("Shutting down ScienceOS")


# Create FastAPI app
app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="AI-Powered Scientific Discovery Platform",
    lifespan=lifespan
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS.split(","),
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(health.router, prefix="/api", tags=["health"])
app.include_router(literature.router, prefix="/api/literature", tags=["literature"])
app.include_router(hypothesis.router, prefix="/api/hypothesis", tags=["hypothesis"])
app.include_router(chat.router, prefix="/api/chat", tags=["chat"])


@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "name": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "status": "running",
        "docs": "/docs"
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host=settings.API_HOST,
        port=settings.API_PORT,
        reload=settings.DEBUG
    )
