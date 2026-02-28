"""
Query API endpoint for RAG chatbot.
Handles POST /api/query requests.
"""
import logging
from fastapi import APIRouter, Request

from app.schemas import ChatQueryRequest, ChatQueryResponse
from app.services.rag_service import rag_service

logger = logging.getLogger(__name__)

router = APIRouter()


@router.post(
    "/api/query",
    response_model=ChatQueryResponse,
    tags=["Query"]
)
async def query_textbook(request: Request, query: ChatQueryRequest):
    """
    Query the textbook using RAG.

    **Example Request**:
    ```json
    {
      "question": "What is Physical AI?",
      "top_k": 5
    }
    ```
    """
    logger.info(f"Received query: {query.question[:50]}...")

    # Process query through RAG pipeline
    answer, sources, query_time_ms = rag_service.process_query(
        question=query.question,
        top_k=query.top_k
    )
    
    logger.info(f"Query processed successfully, answer length: {len(answer)}")

    # Return response
    return ChatQueryResponse(
        answer=answer,
        sources=sources,
        query_time_ms=query_time_ms
    )
