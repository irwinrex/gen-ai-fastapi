from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", case_sensitive=False)

    app_name: str = "GenAI FastAPI"
    environment: str = "development"
    debug: bool = True

    jwt_secret: str = "change-me-to-a-random-secret-string"
    jwt_algorithm: str = "HS256"
    jwt_expiration_minutes: int = 60

    openai_api_key: str = ""
    anthropic_api_key: str = ""
    ollama_base_url: str = ""

    default_llm_provider: str = "openai"
    default_llm_model: str = "gpt-4o-mini"

    database_url: str = "sqlite:///./data/app.db"

    cors_origins: str = "*"


settings = Settings()
