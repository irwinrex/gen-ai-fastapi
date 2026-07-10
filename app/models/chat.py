from pydantic import BaseModel


class ChatMessage(BaseModel):
    role: str  # user, assistant, system
    content: str


class ChatRequest(BaseModel):
    messages: list[ChatMessage]
    stream: bool = False
    temperature: float | None = None
    max_tokens: int | None = None


class ChatResponse(BaseModel):
    message: ChatMessage
    usage: dict | None = None


class SummarizeRequest(BaseModel):
    text: str
    max_length: int | None = None
    language: str = "en"


class SummarizeResponse(BaseModel):
    summary: str
    model: str


class GenerateRequest(BaseModel):
    prompt: str
    temperature: float | None = None
    max_tokens: int | None = None
    system_prompt: str | None = None


class GenerateResponse(BaseModel):
    text: str
    model: str
