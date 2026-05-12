import os

from dotenv import load_dotenv
from pydantic import BaseModel, Field


LAST_FALLBACK_MODEL = "gpt-5.4-mini"


class Settings(BaseModel):
    api_key: str = Field(min_length=1)
    model: str = Field(default=LAST_FALLBACK_MODEL, min_length=1)


def load_settings() -> Settings:
    load_dotenv()

    api_key = os.getenv("OPENAI_API_KEY")
    model = os.getenv("OPENAI_MODEL", LAST_FALLBACK_MODEL)

    if not api_key:
        raise RuntimeError("OPENAI_API_KEY is missing.")

    return Settings(api_key=api_key, model=model)
