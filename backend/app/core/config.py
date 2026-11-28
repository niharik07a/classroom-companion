
from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    APP_NAME: str = "Classroom Companion"
    APP_VERSION: str = "0.1.0"
    DEBUG: bool = True

    # Database configuration
    DATABASE_URL: str

    # AI and Telegram configuration
    GROQ_API_KEY: str = ""
    TELEGRAM_BOT_TOKEN: str = ""

    # School configuration
    SCHOOL_TIMEZONE: str = "Asia/Kolkata"

    # JWT authentication configuration
    JWT_SECRET_KEY: str
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )


@lru_cache
def get_settings() -> Settings:
    return Settings()
