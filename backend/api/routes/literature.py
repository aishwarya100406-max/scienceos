"""
Literature Intelligence API endpoints
"""
from fastapi import APIRouter, HTTPException, Query
from typing import List, Optional
import logging

from models.paper import (
    Paper, PaperSearchQuery, PaperSearchResult, 
    PaperSummary, PaperSource
)
from services.literature_service import LiteratureService

router = APIRouter()
logger = logging.getLogger(__name__)

# Initialize service (will be dependency injected in production)
literature_service = LiteratureService()


@router.post("/search", response_model=PaperSearchResult)
async def search_papers(query: PaperSearchQuery):
    """
    Search for scientific papers across multiple sources
    """
    try:
        logger.info(f"Searching papers: {query.query}")
        result = await literature_service.search_papers(query)
        return result
    except Exception as e:
        logger.error(f"Error searching papers: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/papers/{paper_id}", response_model=Paper)
async def get_paper(paper_id: str):
    """
    Get detailed information about a specific paper
    """
    try:
        paper = await literature_service.get_paper(paper_id)
        if not paper:
            raise HTTPException(status_code=404, detail="Paper not found")
        return paper
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error fetching paper {paper_id}: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/papers/{paper_id}/summarize", response_model=PaperSummary)
async def summarize_paper(paper_id: str):
    """
    Generate AI summary of a paper
    """
    try:
        summary = await literature_service.summarize_paper(paper_id)
        return summary
    except Exception as e:
        logger.error(f"Error summarizing paper {paper_id}: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/papers/{paper_id}/similar", response_model=List[Paper])
async def find_similar_papers(
    paper_id: str,
    limit: int = Query(default=10, ge=1, le=50)
):
    """
    Find papers similar to the given paper
    """
    try:
        similar = await literature_service.find_similar_papers(paper_id, limit)
        return similar
    except Exception as e:
        logger.error(f"Error finding similar papers: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/ingest/arxiv")
async def ingest_arxiv_papers(
    query: str,
    max_results: int = Query(default=100, ge=1, le=1000),
    categories: Optional[List[str]] = None
):
    """
    Ingest papers from ArXiv
    """
    try:
        logger.info(f"Ingesting ArXiv papers: {query}")
        result = await literature_service.ingest_arxiv(query, max_results, categories)
        return {
            "status": "success",
            "papers_ingested": result["count"],
            "message": f"Successfully ingested {result['count']} papers from ArXiv"
        }
    except Exception as e:
        logger.error(f"Error ingesting ArXiv papers: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/stats")
async def get_statistics():
    """
    Get literature database statistics
    """
    try:
        stats = await literature_service.get_statistics()
        return stats
    except Exception as e:
        logger.error(f"Error fetching statistics: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))
