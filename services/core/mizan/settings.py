"""All configuration in one typed object, read from environment variables (or .env).

Every module imports `get_settings()` instead of reading os.environ itself, so there is
exactly one place that knows what the app can be configured with.
"""

from functools import lru_cache
from typing import Literal

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    database_url: str = "postgresql+psycopg://mizan:mizan@localhost:5432/mizan"
    redis_url: str = "redis://localhost:6379/0"
    llm_provider: Literal["fake"] = "fake"  # real providers arrive in Phase 3


@lru_cache
def get_settings() -> Settings:
    return Settings()
