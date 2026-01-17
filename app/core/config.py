from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    APP_NAME: str = "Todo API"
    APP_VERSION: str = "0.1.0"
    DEBUG: bool = True
    SQLALCHEMY_DATABASE_URL: str = "sqlite+aiosqlite:///./todo.db"

    class Config:
        env_file = ".env"

settings = Settings()