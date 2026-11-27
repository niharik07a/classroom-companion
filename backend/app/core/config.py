
from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    APP_NAME: str = "Classroom Companion"
    APP_VERSION: str = "0.1.0"
    DEBUG: bool = True

    # PostgreSQL connection is supplied through the root .env file.
    DATABASE_URL: str

    GROQ_API_KEY: str = ""
    TELEGRAM_BOT_TOKEN: str = ""

    SCHOOL_TIMEZONE: str = "Asia/Kolkata"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )


@lru_cache
def get_settings() -> Settings:
    return Settings()
