from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    app_name: str = "Nepali Language Tutor"
    debug: bool = True
    host: str = "0.0.0.0"
    port: int = 8000
    openai_api_key: str = ""
    openai_model: str = "gpt-4o"  # Options: gpt-4o, gpt-4-turbo, gpt-4, gpt-3.5-turbo, o1-preview
    database_url: str = "sqlite:///./nepali_tutor.db"
    
    class Config:
        env_file = ".env"


@lru_cache()
def get_settings():
    return Settings()
