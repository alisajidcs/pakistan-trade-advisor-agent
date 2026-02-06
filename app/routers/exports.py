from fastapi import APIRouter, Depends, HTTPException
from app.schemas.export import QueryRequest, QueryResponse
from app.services.llm_service import LLMService
from openai import RateLimitError

router = APIRouter()


@router.post("/query", response_model=QueryResponse)
def query_exports(request: QueryRequest, llm_service: LLMService = Depends(LLMService)):
    try:
        response = llm_service.get_response(request.query)
        return QueryResponse(response=response)
    except RateLimitError:
        raise HTTPException(
            status_code=429,
            detail="You have exceeded your API quota. Please check your plan and billing details.",
        )
    except Exception:
        raise HTTPException(
            status_code=500,
            detail="An unexpected error occurred while processing your request.",
        )
