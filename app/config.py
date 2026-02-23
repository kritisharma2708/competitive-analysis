from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    OPENAI_API_KEY: str
    openai_model: str = "gpt-4o-mini"
    max_search_results: int = 5

    model_config = {"env_file": ".env"}


settings = Settings()
