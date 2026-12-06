"""Environment-based application settings."""

from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Settings are read from environment variables prefixed with ``MEDICALL_``."""

    model_config = SettingsConfigDict(
        env_prefix="MEDICALL_",
        env_file=None,
        extra="ignore",
    )

    app_name: str = "MediCall AI"
    environment: str = "development"


@lru_cache
def get_settings() -> Settings:
    """Return one cached settings instance for the application process."""

    return Settings()
