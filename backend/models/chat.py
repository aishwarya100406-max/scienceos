"""
Chat Data Models
"""
from pydantic import BaseModel, Field
from typing import List, Optional


class Message(BaseModel):
    """Chat message"""
    role: str = Field(..., description="'user' or 'assistant'")
    content: str


class ChatRequest(BaseModel):
    """Chat request"""
    message: str
    conversation_id: Optional[str] = None
    context: Optional[List[str]] = Field(None, description="Paper IDs for context")
    history: Optional[List[Message]] = Field(default_factory=list)


class ChatResponse(BaseModel):
    """Chat response"""
    message: str
    conversation_id: str
    sources: List[dict] = Field(default_factory=list)
    suggested_actions: List[str] = Field(default_factory=list)
