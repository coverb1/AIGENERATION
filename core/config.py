from typing import List
from pydantic_settings import BaseSettings
from pydantic import field_validator


class Settings(BaseSettings):
    API_PREFIX: str = "/api"
    DEBUG: bool = False

    DATABASE_URL: str

    ALLOWED_ORIGINS: str = ""

    OPENAI_API_KEY: str = ""

    @field_validator("ALLOWED_ORIGINS")
    @classmethod
    def parse_allowed_origins(cls, v: str) -> List[str]:
        if not v:
            return []

        return [origin.strip() for origin in v.split(",")]


# .env file
#      |
#      ↓
# BaseSettings reads values
#      |
#      ↓
# field_validator cleans/checks values
#      |
#      ↓
# FastAPI uses the settings