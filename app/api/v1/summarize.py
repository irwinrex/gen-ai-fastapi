from fastapi import APIRouter, Depends

from app.dependencies import get_current_user
from app.models.chat import SummarizeRequest, SummarizeResponse
from app.models.user import User
from app.services.llm_service import llm_service
from app.config import settings

router = APIRouter(prefix="/summarize", tags=["summarize"])


@router.post("", response_model=SummarizeResponse)
async def summarize(body: SummarizeRequest, user: User = Depends(get_current_user)):
    summary = await llm_service.summarize(
        text=body.text,
        max_length=body.max_length,
    )
    return SummarizeResponse(summary=summary, model=settings.default_llm_model)
