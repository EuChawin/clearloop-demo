"""Application settings loaded from environment variables."""

from functools import lru_cache
from pydantic import AliasChoices, Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Configuration for the ClearLoop API service."""

    app_name: str = "ClearLoop API"
    app_version: str = "0.1.0"
    app_env: str = "development"
    api_v1_prefix: str = "/api/v1"

    database_url: str = Field(
        default="sqlite+pysqlite:///./clearloop_dev.db",
        validation_alias=AliasChoices("DATABASE_URL", "POSTGRES_URL"),
    )
    cors_origins: str = "http://localhost:3000"

    llm_provider: str = "none"
    ollama_base_url: str = "http://127.0.0.1:11434"
    ollama_model: str = "qwen2.5:7b-instruct"
    auth_secret_key: str = "clearloop-dev-secret-change-in-prod"
    auth_token_expire_minutes: int = 480
    synthetic_dev_only: bool = True
    auto_bootstrap_demo_db: bool = False

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    @property
    def cors_origin_list(self) -> list[str]:
        """Parse comma-separated CORS origins into a clean list."""
        return [origin.strip() for origin in self.cors_origins.split(",") if origin.strip()]


@lru_cache
def get_settings() -> Settings:
    """Return cached application settings."""
    return Settings()


settings = get_settings()
