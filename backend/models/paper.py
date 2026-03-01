"""
Scientific Paper Data Models
"""
from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
from datetime import datetime
from enum import Enum


class PaperSource(str, Enum):
    """Source of the paper"""
    ARXIV = "arxiv"
    PUBMED = "pubmed"
    SEMANTIC_SCHOLAR = "semantic_scholar"
    MANUAL = "manual"


class Author(BaseModel):
    """Author information"""
    name: str
    affiliation: Optional[str] = None
    email: Optional[str] = None


class Paper(BaseModel):
    """Scientific paper model"""
    id: str = Field(..., description="Unique identifier")
    title: str
    abstract: str
    authors: List[Author]
    source: PaperSource
    source_id: str = Field(..., description="ID from source (e.g., ArXiv ID)")
    url: Optional[str] = None
    pdf_url: Optional[str] = None
    published_date: Optional[datetime] = None
    updated_date: Optional[datetime] = None
    categories: List[str] = Field(default_factory=list)
    keywords: List[str] = Field(default_factory=list)
    citations: List[str] = Field(default_factory=list, description="List of paper IDs")
    cited_by: List[str] = Field(default_factory=list, description="List of paper IDs")
    embedding: Optional[List[float]] = Field(None, exclude=True)
    metadata: Dict[str, Any] = Field(default_factory=dict)
    
    class Config:
        json_schema_extra = {
            "example": {
                "id": "arxiv_2301.12345",
                "title": "Novel Approach to Protein Folding",
                "abstract": "We present a new method...",
                "authors": [{"name": "Jane Doe", "affiliation": "MIT"}],
                "source": "arxiv",
                "source_id": "2301.12345",
                "categories": ["q-bio.BM", "cs.LG"],
                "published_date": "2023-01-15T00:00:00Z"
            }
        }


class PaperSearchQuery(BaseModel):
    """Search query for papers"""
    query: str = Field(..., description="Search query text")
    source: Optional[PaperSource] = None
    categories: Optional[List[str]] = None
    date_from: Optional[datetime] = None
    date_to: Optional[datetime] = None
    max_results: int = Field(default=20, ge=1, le=100)


class PaperSearchResult(BaseModel):
    """Search result"""
    papers: List[Paper]
    total: int
    query: str
    search_time: float = Field(..., description="Search time in seconds")


class PaperSummary(BaseModel):
    """Summarized paper information"""
    id: str
    title: str
    authors: List[str]
    summary: str = Field(..., description="AI-generated summary")
    key_findings: List[str]
    methodology: str
    limitations: List[str]
    future_work: List[str]
