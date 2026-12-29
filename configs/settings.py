from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    GEMINI_API_KEY: str
    MODEL_NAME: str = "gemini-3.5-flash-lite"
    DB_PATH: str = "data/company.db"
    CHROMA_PATH: str = "data/chroma_db"

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

settings = Settings()
