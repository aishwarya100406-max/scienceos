"""
Literature Intelligence Service
Handles paper search, ingestion, and analysis
"""
import logging
import time
from typing import List, Optional, Dict, Any
from datetime import datetime
import arxiv

from models.paper import (
    Paper, PaperSearchQuery, PaperSearchResult,
    PaperSummary, PaperSource, Author
)
from engines.vector_store import VectorStore
from engines.llm_engine import LLMEngine

logger = logging.getLogger(__name__)


class LiteratureService:
    """Service for literature intelligence operations"""
    
    def __init__(self):
        self.vector_store = VectorStore()
        self.llm_engine = LLMEngine()
        self._papers_cache: Dict[str, Paper] = {}
    
    async def search_papers(self, query: PaperSearchQuery) -> PaperSearchResult:
        """Search for papers using vector similarity"""
        start_time = time.time()
        
        try:
            # Search in vector store
            results = await self.vector_store.search(
                query.query,
                limit=query.max_results,
                filters={
                    "source": query.source.value if query.source else None,
                    "categories": query.categories
                }
            )
            
            papers = [self._result_to_paper(r) for r in results]
            
            search_time = time.time() - start_time
            
            return PaperSearchResult(
                papers=papers,
                total=len(papers),
                query=query.query,
                search_time=search_time
            )
        except Exception as e:
            logger.error(f"Error searching papers: {str(e)}")
            raise
    
    async def get_paper(self, paper_id: str) -> Optional[Paper]:
        """Get a specific paper by ID"""
        # Check cache first
        if paper_id in self._papers_cache:
            return self._papers_cache[paper_id]
        
        # Query vector store
        paper = await self.vector_store.get_by_id(paper_id)
        if paper:
            self._papers_cache[paper_id] = paper
        
        return paper
    
    async def summarize_paper(self, paper_id: str) -> PaperSummary:
        """Generate AI summary of a paper"""
        paper = await self.get_paper(paper_id)
        if not paper:
            raise ValueError(f"Paper {paper_id} not found")
        
        # Use LLM to generate structured summary
        summary_prompt = f"""
        Analyze this scientific paper and provide a structured summary:
        
        Title: {paper.title}
        Abstract: {paper.abstract}
        
        Provide:
        1. A concise summary (2-3 sentences)
        2. Key findings (bullet points)
        3. Methodology used
        4. Limitations
        5. Future work suggestions
        """
        
        summary_text = await self.llm_engine.generate(summary_prompt)
        
        # Parse the response (simplified - would use structured output in production)
        return PaperSummary(
            id=paper.id,
            title=paper.title,
            authors=[a.name for a in paper.authors],
            summary=summary_text[:500],  # Simplified
            key_findings=["Finding 1", "Finding 2"],  # Would parse from LLM
            methodology="Methodology description",
            limitations=["Limitation 1"],
            future_work=["Future work 1"]
        )
    
    async def find_similar_papers(self, paper_id: str, limit: int = 10) -> List[Paper]:
        """Find papers similar to the given paper"""
        paper = await self.get_paper(paper_id)
        if not paper:
            raise ValueError(f"Paper {paper_id} not found")
        
        # Use paper's embedding to find similar papers
        results = await self.vector_store.find_similar(paper_id, limit=limit + 1)
        
        # Filter out the original paper
        similar_papers = [
            self._result_to_paper(r) for r in results 
            if r.get("id") != paper_id
        ][:limit]
        
        return similar_papers
    
    async def ingest_arxiv(
        self, 
        query: str, 
        max_results: int = 100,
        categories: Optional[List[str]] = None
    ) -> Dict[str, Any]:
        """Ingest papers from ArXiv"""
        logger.info(f"Ingesting from ArXiv: {query}, max_results={max_results}")
        
        try:
            # Search ArXiv
            search = arxiv.Search(
                query=query,
                max_results=max_results,
                sort_by=arxiv.SortCriterion.SubmittedDate
            )
            
            papers_ingested = 0
            
            for result in search.results():
                try:
                    # Convert ArXiv result to Paper model
                    paper = Paper(
                        id=f"arxiv_{result.entry_id.split('/')[-1]}",
                        title=result.title,
                        abstract=result.summary,
                        authors=[Author(name=str(author)) for author in result.authors],
                        source=PaperSource.ARXIV,
                        source_id=result.entry_id.split('/')[-1],
                        url=result.entry_id,
                        pdf_url=result.pdf_url,
                        published_date=result.published,
                        updated_date=result.updated,
                        categories=[cat for cat in result.categories],
                        citations=[],
                        cited_by=[]
                    )
                    
                    # Store in vector database
                    await self.vector_store.add_paper(paper)
                    papers_ingested += 1
                    
                except Exception as e:
                    logger.error(f"Error processing paper {result.entry_id}: {str(e)}")
                    continue
            
            logger.info(f"Successfully ingested {papers_ingested} papers from ArXiv")
            return {"count": papers_ingested, "query": query}
            
        except Exception as e:
            logger.error(f"Error ingesting from ArXiv: {str(e)}")
            raise
    
    async def get_statistics(self) -> Dict[str, Any]:
        """Get database statistics"""
        stats = await self.vector_store.get_stats()
        return {
            "total_papers": stats.get("total_papers", 0),
            "sources": stats.get("sources", {}),
            "categories": stats.get("categories", {}),
            "date_range": stats.get("date_range", {})
        }
    
    def _result_to_paper(self, result: Dict[str, Any]) -> Paper:
        """Convert vector store result to Paper model"""
        # This would be more sophisticated in production
        return Paper(**result)
