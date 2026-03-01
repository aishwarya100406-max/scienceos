"""
Hypothesis Generation API endpoints
"""
from fastapi import APIRouter, HTTPException
from typing import List
import logging

from models.hypothesis import (
    Hypothesis, HypothesisGenerationRequest, 
    HypothesisGenerationResponse, ResearchGap
)
from services.hypothesis_service import HypothesisService

router = APIRouter()
logger = logging.getLogger(__name__)

# Initialize service
hypothesis_service = HypothesisService()


@router.post("/generate", response_model=HypothesisGenerationResponse)
async def generate_hypotheses(request: HypothesisGenerationRequest):
    """
    Generate hypotheses based on research question and literature
    """
    try:
        logger.info(f"Generating hypotheses for: {request.research_question}")
        response = await hypothesis_service.generate_hypotheses(request)
        return response
    except Exception as e:
        logger.error(f"Error generating hypotheses: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/hypotheses/{hypothesis_id}", response_model=Hypothesis)
async def get_hypothesis(hypothesis_id: str):
    """
    Get detailed information about a specific hypothesis
    """
    try:
        hypothesis = await hypothesis_service.get_hypothesis(hypothesis_id)
        if not hypothesis:
            raise HTTPException(status_code=404, detail="Hypothesis not found")
        return hypothesis
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error fetching hypothesis: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/gaps/identify", response_model=List[ResearchGap])
async def identify_research_gaps(
    domain: str,
    paper_ids: List[str] = None
):
    """
    Identify gaps in research literature
    """
    try:
        logger.info(f"Identifying research gaps in: {domain}")
        gaps = await hypothesis_service.identify_gaps(domain, paper_ids)
        return gaps
    except Exception as e:
        logger.error(f"Error identifying gaps: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/hypotheses")
async def list_hypotheses(
    domain: str = None,
    min_novelty: float = 0.0,
    min_feasibility: float = 0.0,
    limit: int = 20
):
    """
    List generated hypotheses with filters
    """
    try:
        hypotheses = await hypothesis_service.list_hypotheses(
            domain=domain,
            min_novelty=min_novelty,
            min_feasibility=min_feasibility,
            limit=limit
        )
        return {"hypotheses": hypotheses, "total": len(hypotheses)}
    except Exception as e:
        logger.error(f"Error listing hypotheses: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))
