from langchain_openai import ChatOpenAI
from langchain_anthropic import ChatAnthropic
from langchain_core.language_models.chat_models import BaseChatModel
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage

from app.config import settings


class LLMService:
    def __init__(self):
        self._model: BaseChatModel | None = None

    def _get_model(self) -> BaseChatModel:
        provider = settings.default_llm_provider
        model_name = settings.default_llm_model

        if provider == "openai":
            if not settings.openai_api_key:
                raise ValueError("OPENAI_API_KEY is not set")
            return ChatOpenAI(model=model_name, api_key=settings.openai_api_key)

        if provider == "anthropic":
            if not settings.anthropic_api_key:
                raise ValueError("ANTHROPIC_API_KEY is not set")
            return ChatAnthropic(model=model_name, api_key=settings.anthropic_api_key)

        raise ValueError(f"Unsupported LLM provider: {provider}")

    def _to_langchain_messages(self, messages: list[dict]) -> list:
        lc_messages = []
        for msg in messages:
            role = msg.get("role", "user")
            content = msg.get("content", "")
            if role == "system":
                lc_messages.append(SystemMessage(content=content))
            elif role == "assistant":
                lc_messages.append(AIMessage(content=content))
            else:
                lc_messages.append(HumanMessage(content=content))
        return lc_messages

    async def chat(
        self,
        messages: list[dict],
        temperature: float | None = None,
        max_tokens: int | None = None,
        stream: bool = False,
    ) -> dict:
        model = self._get_model()
        kwargs = {}
        if temperature is not None:
            kwargs["temperature"] = temperature
        if max_tokens is not None:
            kwargs["max_tokens"] = max_tokens

        model_with_config = model.bind(**kwargs) if kwargs else model
        lc_messages = self._to_langchain_messages(messages)
        response = await model_with_config.ainvoke(lc_messages)
        return {
            "message": {"role": "assistant", "content": response.content},
            "usage": response.response_metadata.get("usage") if hasattr(response, "response_metadata") else None,
        }

    async def summarize(self, text: str, max_length: int | None = None) -> str:
        prompt = f"Please provide a concise summary of the following text"
        if max_length:
            prompt += f" in at most {max_length} words"
        prompt += f":\n\n{text}"

        model = self._get_model()
        response = await model.ainvoke([HumanMessage(content=prompt)])
        return response.content.strip()

    async def generate(
        self,
        prompt: str,
        temperature: float | None = None,
        max_tokens: int | None = None,
        system_prompt: str | None = None,
    ) -> str:
        model = self._get_model()
        kwargs = {}
        if temperature is not None:
            kwargs["temperature"] = temperature
        if max_tokens is not None:
            kwargs["max_tokens"] = max_tokens

        model_with_config = model.bind(**kwargs) if kwargs else model
        messages = []
        if system_prompt:
            messages.append(SystemMessage(content=system_prompt))
        messages.append(HumanMessage(content=prompt))

        response = await model_with_config.ainvoke(messages)
        return response.content.strip()


llm_service = LLMService()
