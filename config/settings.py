import logging
from pathlib import Path

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

DOTENV_FILE = Path(".env")  # .env file in main project directory: parrot/.env


class Settings(BaseSettings):
    VERSION: str = Field("0.0.1")
    PROJECT_NAME: str = Field("NLTK library for parrot client")
    # API should use subdomain for PROJECT_DOMAIN ex. for example.com API should be api.example.com
    PROJECT_DOMAIN: str = Field("localhost")
    SSL_ENABLED: bool = Field(False)
    # This is for development environment, ex. localhost:8000
    PROJECT_DOMAIN_PORT: int | None = Field(None)
    ENVIRONMENT_TYPE: str = Field("dev")
    SSL_ENABLED: bool = Field(False)
    SECRET_KEY: str | None = Field(None)

    # Configuration vocabulary container
    VOCABULARY_BASE: str = Field(".venv/nltk_data/vocabulary.pkl")
    NLTK_DATA_PREFIX: str = Field(".venv/nltk_data")

    LOGGING_LEVEL: int = logging.INFO
    model_config = SettingsConfigDict(env_file=DOTENV_FILE)

settings = Settings()
