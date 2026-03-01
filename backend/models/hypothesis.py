"""
Hypothesis Generation Models
"""
from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
from datetime import datetime
from enum import Enum


class HypothesisType(str, Enum):
    """Type of hypothesis"""
    CAUSAL = "causal"
    CORRELATIONAL = "correlational"
    MECHANISTIC = "mechanistic"
    PREDICTIVE = "predictive"


class EvidenceStrength(str, Enum):
    """Strength of supporting evidence"""
    STRONG = "strong"
    MODERATE = "moderate"
    WEAK = "weak"
    SPECULATIVE = "speculative"


class Evidence(BaseModel):
    """Supporting evidence for hypothesis"""
    paper_id: str
    excerpt: str
    relevance_score: float = Field(..., ge=0.0, le=1.0)
    evidence_type: str


class Hypothesis(BaseModel):
    """Generated hypothesis"""
    id: str
    statement: str = Field(..., description="Clear hypothesis statement")
    type: HypothesisType
    domain: str = Field(..., description="Scientific domain")
    
    # Scoring
    novelty_score: float = Field(..., ge=0.0, le=1.0, description="How novel is this hypothesis")
    feasibility_score: float = Field(..., ge=0.0, le=1.0, description="How feasible to test")
    impact_score: float = Field(..., ge=0.0, le=1.0, description="Potential impact if true")
    confidence_score: float = Field(..., ge=0.0, le=1.0, description="Confidence in hypothesis")
    
    # Evidence
    supporting_evidence: List[Evidence]
    contradicting_evidence: List[Evidence]
    evidence_strength: EvidenceStrength
    
    # Testing
    testable: bool
    suggested_experiments: List[str]
    required_resources: List[str]
    estimated_cost: Optional[str] = None
    estimated_duration: Optional[str] = None
    
    # Metadata
    generated_at: datetime = Field(default_factory=datetime.utcnow)
    source_papers: List[str] = Field(default_factory=list)
    related_hypotheses: List[str] = Field(default_factory=list)
    tags: List[str] = Field(default_factory=list)
    
    class Config:
        json_schema_extra = {
            "example": {
                "id": "hyp_001",
                "statement": "Gut microbiome composition influences cancer drug efficacy through metabolite production",
                "type": "causal",
                "domain": "oncology",
                "novelty_score": 0.85,
                "feasibility_score": 0.70,
                "impact_score": 0.90,
                "confidence_score": 0.65,
                "testable": True,
                "suggested_experiments": [
                    "Compare microbiome profiles of drug responders vs non-responders",
                    "Test drug efficacy in germ-free mice with different microbiome transplants"
                ]
            }
        }


class HypothesisGenerationRequest(BaseModel):
    """Request to generate hypotheses"""
    research_question: str = Field(..., description="Research question or area of interest")
    domain: Optional[str] = None
    num_hypotheses: int = Field(default=5, ge=1, le=20)
    focus_on_novelty: bool = Field(default=True)
    focus_on_feasibility: bool = Field(default=False)
    include_evidence: bool = Field(default=True)
    paper_ids: Optional[List[str]] = Field(None, description="Specific papers to analyze")


class HypothesisGenerationResponse(BaseModel):
    """Response with generated hypotheses"""
    hypotheses: List[Hypothesis]
    research_question: str
    total_papers_analyzed: int
    generation_time: float
    insights: List[str] = Field(default_factory=list, description="Additional insights")


class ResearchGap(BaseModel):
    """Identified gap in research"""
    id: str
    description: str
    domain: str
    importance_score: float = Field(..., ge=0.0, le=1.0)
    related_papers: List[str]
    potential_hypotheses: List[str]
    why_gap_exists: str
