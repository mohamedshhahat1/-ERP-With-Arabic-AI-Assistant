from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    database_url: str = "postgresql://postgres:password@localhost:5432/ceramic_erp"
    redis_url: str = "redis://localhost:6379/0"
    celery_broker_url: str = "redis://localhost:6379/1"
    celery_result_backend: str = "redis://localhost:6379/1"
    secret_key: str = "change-me"
    access_token_expire_minutes: int = 480
    anthropic_api_key: str = ""
    ai_model: str = "claude-sonnet-4-20250514"
    openai_api_key: str = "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"
    elevenlabs_api_key: str = "sk_a91218776faf4213a445a95ab131a3ec66d3bd4e3fdd1bd5"
    elevenlabs_voice_id: str = "21m00Tcm4TlvDq8ikWAM"
    debug: bool = False
    allowed_origins: str = "http://localhost:3000,http://localhost:5173"

    @property
    def cors_origins(self) -> list[str]:
        return [o.strip() for o in self.allowed_origins.split(",") if o.strip()]

    class Config:
        env_file = ".env"


settings = Settings()
