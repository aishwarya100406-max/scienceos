"""
Chat Service for conversational interface
"""
import logging
import uuid
from typing import Dict, List, Optional
from datetime import datetime

from models.chat import ChatRequest, ChatResponse, Message
from engines.llm_engine import LLMEngine
from services.literature_service import LiteratureService

logger = logging.getLogger(__name__)


class ChatService:
    """Service for chat/conversational interface"""
    
    def __init__(self):
        self.llm_engine = LLMEngine()
        self.literature_service = LiteratureService()
        self._conversations: Dict[str, List[Message]] = {}
    
    async def process_message(self, request: ChatRequest) -> ChatResponse:
        """Process a chat message"""
        
        # Get or create conversation
        conversation_id = request.conversation_id or str(uuid.uuid4())
        
        if conversation_id not in self._conversations:
            self._conversations[conversation_id] = []
        
        # Add user message to history
        user_message = Message(role="user", content=request.message)
        self._conversations[conversation_id].append(user_message)
        
        # Build context from papers if provided
        context = ""
        sources = []
        
        if request.context:
            papers = []
            for paper_id in request.context[:5]:  # Limit context
                paper = await self.literature_service.get_paper(paper_id)
                if paper:
                    papers.append(paper)
                    sources.append({
                        "id": paper.id,
                        "title": paper.title,
                        "url": paper.url
                    })
            
            if papers:
                context = "\n\n".join([
                    f"Paper: {p.title}\nAbstract: {p.abstract[:500]}..."
                    for p in papers
                ])
        
        # Build prompt with conversation history
        system_prompt = """You are ScienceOS, an AI assistant for scientific research.
        You help researchers by:
        - Answering questions about scientific literature
        - Suggesting research directions
        - Explaining complex concepts
        - Identifying research gaps
        
        Be precise, cite sources when available, and acknowledge uncertainty."""
        
        conversation_context = "\n".join([
            f"{msg.role}: {msg.content}"
            for msg in self._conversations[conversation_id][-5:]  # Last 5 messages
        ])
        
        full_prompt = f"""{system_prompt}
        
        {f"Relevant Papers:\n{context}\n" if context else ""}
        
        Conversation:
        {conversation_context}
        
        Provide a helpful, accurate response."""
        
        # Generate response
        response_text = await self.llm_engine.generate(full_prompt)
        
        # Add assistant message to history
        assistant_message = Message(role="assistant", content=response_text)
        self._conversations[conversation_id].append(assistant_message)
        
        # Generate suggested actions
        suggested_actions = self._generate_suggested_actions(request.message, response_text)
        
        return ChatResponse(
            message=response_text,
            conversation_id=conversation_id,
            sources=sources,
            suggested_actions=suggested_actions
        )
    
    def _generate_suggested_actions(self, user_message: str, response: str) -> List[str]:
        """Generate suggested follow-up actions"""
        actions = []
        
        # Simple keyword-based suggestions (would use LLM in production)
        if "hypothesis" in user_message.lower():
            actions.append("Generate hypotheses for this topic")
        
        if "paper" in user_message.lower() or "research" in user_message.lower():
            actions.append("Search for related papers")
        
        if "experiment" in user_message.lower():
            actions.append("Design an experiment")
        
        return actions[:3]  # Limit to 3 suggestions
    
    async def get_conversation(self, conversation_id: str) -> Optional[Dict]:
        """Get conversation history"""
        if conversation_id not in self._conversations:
            return None
        
        return {
            "id": conversation_id,
            "messages": self._conversations[conversation_id],
            "created_at": datetime.utcnow().isoformat()
        }
    
    async def delete_conversation(self, conversation_id: str):
        """Delete a conversation"""
        if conversation_id in self._conversations:
            del self._conversations[conversation_id]
