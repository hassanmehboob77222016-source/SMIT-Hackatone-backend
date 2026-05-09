from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    groq_api_key: str = ""
    tavily_api_key: str = ""
    model_name: str = "llama-3.3-70b-versatile"
    max_search_results: int = 10

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


settings = Settings()
