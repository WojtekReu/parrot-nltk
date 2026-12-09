import logging
from pathlib import Path

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

DOTENV_FILE = Path(".env")  # .env file in main project directory: parrot/.env


class Settings(BaseSettings):
    VERSION: str = Field("0.0.1")
    PROJECT_NAME: str = Field("NLTK library for parrot client")
    # API should use subdomain for PROJECT_DOMAIN ex. for example.com API should be api.example.com
    PROJECT_DOMAIN: str = Field("localhost", env="PROJECT_DOMAIN")
    SSL_ENABLED: bool = Field(False, env="SSL_ENABLED")
    # This is for development environment, ex. localhost:8000
    PROJECT_DOMAIN_PORT: int | None = Field(None, env="PROJECT_DOMAIN_PORT")
    ENVIRONMENT_TYPE: str = Field("dev", env="ENVIRONMENT_TYPE")
    SSL_ENABLED: bool = Field(False, env="SSL_ENABLED")
    SECRET_KEY: str | None = Field(None, env="SECRET_KEY")

    # Configuration vocabulary container
    VOCABULARY_BASE: str = Field(".venv/nltk_data/vocabulary.pkl", env="VOCABULARY_BASE")
    NLTK_DATA_PREFIX: str = Field(".venv/nltk_data", env="NLTK_DATA_PREFIX")

    LOGGING_LEVEL: int = logging.INFO
    model_config = SettingsConfigDict(env_file=DOTENV_FILE)

settings = Settings()
