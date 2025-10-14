from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict

BASE_DIR = Path(__file__).resolve().parent.parent


class Settings(BaseSettings):
    TOKEN: str
    ADMIN_ID: int
    DB_URL: str
    HOST: str = "127.0.0.1"
    PORT: int = 8000
    WEBHOOK_PATH: str = "/webhook"
    WEBHOOK_NGROK: str = "https://1a8a64dec806.ngrok-free.app"
    ECHO: bool = False

    model_config = SettingsConfigDict(env_file=f"{BASE_DIR}/.env", extra="ignore")


settings = Settings()
