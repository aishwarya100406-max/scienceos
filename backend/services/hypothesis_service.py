"""
Hypothesis Generation Service
Generates and manages research hypotheses
"""
import logging
import uuid
from typing import List, Optional, Dict, Any
from datetime import datetime

from models.hypothesis import (
    Hypothesis, HypothesisGenerationRequest, HypothesisGenerationResponse,
    ResearchGap, HypothesisType, EvidenceStrength, Evidence
)
from engines.llm_engine import LLMEngine
from services.literature_service import LiteratureService

logger = logging.getLogger(__name__)


class HypothesisService:
    """Service for hypothesis generation and management"""
    
    def __init__(self):
        self.llm_engine = LLMEngine()
        self.literature_service = LiteratureService()
        self._hypotheses_store: Dict[str, Hypothesis] = {}
    
    async def generate_hypotheses(
        self, 
        request: HypothesisGenerationRequest
    ) -> HypothesisGenerationResponse:
        """Generate hypotheses based on research question"""
        logger.info(f"Generating hypotheses for: {request.research_question}")
        
        start_time = datetime.utcnow()
        
        # Step 1: Search relevant literature
        from models.paper import PaperSearchQuery
        search_query = PaperSearchQuery(
            query=request.research_question,
            max_results=50
        )
        search_results = await self.literature_service.search_papers(search_query)
        
        # Step 2: Analyze papers and identify gaps
        gaps = await self._analyze_literature_gaps(
            search_results.papers,
            request.research_question
        )
        
        # Step 3: Generate hypotheses using LLM
        hypotheses = await self._generate_hypotheses_from_gaps(
            gaps,
            request
        )
        
        # Step 4: Score and rank hypotheses
        scored_hypotheses = await self._score_hypotheses(hypotheses, request)
        
        # Store hypotheses
        for hyp in scored_hypotheses:
            self._hypotheses_store[hyp.id] = hyp
        
        generation_time = (datetime.utcnow() - start_time).total_seconds()
        
        return HypothesisGenerationResponse(
            hypotheses=scored_hypotheses[:request.num_hypotheses],
            research_question=request.research_question,
            total_papers_analyzed=len(search_results.papers),
            generation_time=generation_time,
            insights=[
                f"Analyzed {len(search_results.papers)} papers",
                f"Identified {len(gaps)} research gaps",
                f"Generated {len(scored_hypotheses)} hypotheses"
            ]
        )
    
    async def _analyze_literature_gaps(
        self, 
        papers: List[Any],
        research_question: str
    ) -> List[str]:
        """Analyze literature to identify research gaps"""
        
        # Create context from papers
        papers_context = "\n\n".join([
            f"Paper: {p.title}\nAbstract: {p.abstract[:300]}..."
            for p in papers[:10]  # Limit to avoid token limits
        ])
        
        gap_analysis_prompt = f"""
        Research Question: {research_question}
        
        Based on these recent papers:
        {papers_context}
        
        Identify 5 key research gaps or unexplored areas. For each gap, explain:
        1. What is missing or unexplored
        2. Why it's important
        3. What could be investigated
        
        Format as a numbered list.
        """
        
        gaps_text = await self.llm_engine.generate(gap_analysis_prompt)
        
        # Parse gaps (simplified - would use structured output)
        gaps = [line.strip() for line in gaps_text.split('\n') if line.strip() and line[0].isdigit()]
        
        return gaps
    
    async def _generate_hypotheses_from_gaps(
        self,
        gaps: List[str],
        request: HypothesisGenerationRequest
    ) -> List[Hypothesis]:
        """Generate hypotheses from identified gaps"""
        
        gaps_text = "\n".join(gaps)
        
        hypothesis_prompt = f"""
        Research Question: {request.research_question}
        Domain: {request.domain or 'General Science'}
        
        Research Gaps Identified:
        {gaps_text}
        
        Generate {request.num_hypotheses} testable hypotheses that address these gaps.
        
        For each hypothesis, provide:
        1. Clear hypothesis statement
        2. Type (causal/correlational/mechanistic/predictive)
        3. Why it's novel
        4. How to test it (2-3 experiments)
        5. Required resources
        
        Focus on {'novelty' if request.focus_on_novelty else 'feasibility'}.
        """
        
        hypotheses_text = await self.llm_engine.generate(hypothesis_prompt)
        
        # Parse and create Hypothesis objects (simplified)
        hypotheses = []
        for i in range(request.num_hypotheses):
            hyp = Hypothesis(
                id=f"hyp_{uuid.uuid4().hex[:8]}",
                statement=f"Hypothesis {i+1} from analysis",  # Would parse from LLM
                type=HypothesisType.CAUSAL,
                domain=request.domain or "general",
                novelty_score=0.7 + (i * 0.05),  # Placeholder
                feasibility_score=0.6 + (i * 0.03),
                impact_score=0.8 - (i * 0.05),
                confidence_score=0.65,
                supporting_evidence=[],
                contradicting_evidence=[],
                evidence_strength=EvidenceStrength.MODERATE,
                testable=True,
                suggested_experiments=[
                    "Experiment 1: Description",
                    "Experiment 2: Description"
                ],
                required_resources=["Resource 1", "Resource 2"],
                estimated_cost="$50k-$100k",
                estimated_duration="6-12 months",
                source_papers=[],
                related_hypotheses=[],
                tags=[request.domain] if request.domain else []
            )
            hypotheses.append(hyp)
        
        return hypotheses
    
    async def _score_hypotheses(
        self,
        hypotheses: List[Hypothesis],
        request: HypothesisGenerationRequest
    ) -> List[Hypothesis]:
        """Score and rank hypotheses"""
        
        # Sort by composite score
        def composite_score(h: Hypothesis) -> float:
            weights = {
                'novelty': 0.4 if request.focus_on_novelty else 0.2,
                'feasibility': 0.2 if request.focus_on_feasibility else 0.4,
                'impact': 0.3,
                'confidence': 0.1
            }
            return (
                h.novelty_score * weights['novelty'] +
                h.feasibility_score * weights['feasibility'] +
                h.impact_score * weights['impact'] +
                h.confidence_score * weights['confidence']
            )
        
        return sorted(hypotheses, key=composite_score, reverse=True)
    
    async def get_hypothesis(self, hypothesis_id: str) -> Optional[Hypothesis]:
        """Get a specific hypothesis"""
        return self._hypotheses_store.get(hypothesis_id)
    
    async def identify_gaps(
        self,
        domain: str,
        paper_ids: Optional[List[str]] = None
    ) -> List[ResearchGap]:
        """Identify research gaps in a domain"""
        
        # Placeholder implementation
        gaps = [
            ResearchGap(
                id=f"gap_{uuid.uuid4().hex[:8]}",
                description="Gap in understanding mechanism X",
                domain=domain,
                importance_score=0.85,
                related_papers=[],
                potential_hypotheses=[],
                why_gap_exists="Limited experimental techniques available"
            )
        ]
        
        return gaps
    
    async def list_hypotheses(
        self,
        domain: Optional[str] = None,
        min_novelty: float = 0.0,
        min_feasibility: float = 0.0,
        limit: int = 20
    ) -> List[Hypothesis]:
        """List hypotheses with filters"""
        
        filtered = [
            h for h in self._hypotheses_store.values()
            if (not domain or h.domain == domain) and
               h.novelty_score >= min_novelty and
               h.feasibility_score >= min_feasibility
        ]
        
        return filtered[:limit]
