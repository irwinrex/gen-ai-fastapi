from fastapi import APIRouter, Depends

from app.dependencies import get_current_user
from app.models.chat import GenerateRequest, GenerateResponse
from app.models.user import User
from app.services.llm_service import llm_service
from app.config import settings

router = APIRouter(prefix="/generate", tags=["generate"])


@router.post("", response_model=GenerateResponse)
async def generate(body: GenerateRequest, user: User = Depends(get_current_user)):
    text = await llm_service.generate(
        prompt=body.prompt,
        temperature=body.temperature,
        max_tokens=body.max_tokens,
        system_prompt=body.system_prompt,
    )
    return GenerateResponse(text=text, model=settings.default_llm_model)
