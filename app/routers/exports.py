from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import StreamingResponse
from app.schemas.export import QueryRequest, QueryResponse
from app.schemas.error import ErrorResponse
from app.services.llm_service import LLMService

router = APIRouter()


@router.post(
    "/query",
    response_model=QueryResponse,
    responses={
        500: {
            "model": ErrorResponse,
            "description": "Internal server error. This can include issues like model decommissioning, rate limits, or other unexpected problems.",
        },
    },
)
def query_exports(request: QueryRequest, llm_service: LLMService = Depends(LLMService)):
    try:
        return StreamingResponse(
            llm_service.get_response_stream(request.query),
            media_type="text/event-stream",
        )
    except Exception as e:
        detail = str(e)

        raise HTTPException(
            status_code=500,
            detail=f"An error occurred. Detail: {detail}",
        )
