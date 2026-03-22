from pydantic import BaseModel
from typing import List, Dict

class QueryRequest(BaseModel):
    question: str

class Source(BaseModel):
    source: str
    content: str

class QueryResponse(BaseModel):
    answer: str
    sources: List[Source]