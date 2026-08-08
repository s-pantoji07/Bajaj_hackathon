
import os

from dotenv import load_dotenv
from pydantic_settings import BaseSettings, SettingsConfigDict


load_dotenv()


class Settings(BaseSettings):

    # ========================================================
    # Application
    # ========================================================

    APP_ENV: str = os.getenv(
        "APP_ENV",
        "development"
    )

    APP_NAME: str = os.getenv(
        "APP_NAME",
        "Bajaj Conversational AI"
    )

    # ========================================================
    # MongoDB
    # ========================================================

    MONGODB_URI: str = os.getenv(
        "MONGODB_URI",
        ""
    )

    MONGODB_DATABASE: str = os.getenv(
        "MONGODB_DATABASE",
        "bajaj_conversational_ai"
    )

    # ========================================================
    # Groq
    # ========================================================

    GROQ_API_KEY: str

    GROQ_MODEL: str = "llama-3.1-8b-instant"

    # ========================================================
    # Environment configuration
    # ========================================================

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )


settings = Settings()

