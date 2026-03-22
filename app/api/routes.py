from fastapi import APIRouter
from app.models.schemas import QueryRequest, QueryResponse
from app.services.rag_service import RAGService

router = APIRouter()
rag_service = RAGService()

@router.post("/ask", response_model=QueryResponse)
def ask(query: QueryRequest):
    return rag_service.query(query.question)