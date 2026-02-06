from pydantic import BaseModel
from typing import List, Optional

class ChatRequest(BaseModel):
    query: str

class Source(BaseModel):
    source: str
    content: str
    score: Optional[float] = None

class ChatResponse(BaseModel):
    answer: str
    sources: List[Source] = [] # Debug info, useful for Phase 2 UI