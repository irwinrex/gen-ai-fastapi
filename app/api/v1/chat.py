from fastapi import APIRouter, Depends
from sse_starlette.sse import EventSourceResponse

from app.dependencies import get_current_user
from app.models.chat import ChatRequest, ChatResponse
from app.models.user import User
from app.services.llm_service import llm_service

router = APIRouter(prefix="/chat", tags=["chat"])


@router.post("", response_model=ChatResponse)
async def chat(body: ChatRequest, user: User = Depends(get_current_user)):
    messages_dict = [m.model_dump() for m in body.messages]
    result = await llm_service.chat(
        messages=messages_dict,
        temperature=body.temperature,
        max_tokens=body.max_tokens,
        stream=body.stream,
    )
    return ChatResponse(
        message={"role": result["message"]["role"], "content": result["message"]["content"]},
        usage=result.get("usage"),
    )
