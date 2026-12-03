from functools import lru_cache
from pathlib import Path
from typing import List
from pydantic_settings import BaseSettings, SettingsConfigDict


BASE_DIR = Path(__file__).resolve().parent.parent


class Settings(BaseSettings):
    APP_NAME: str = "Personal Finance Tracker"
    APP_ENV: str = "production"
    HOST: str = "127.0.0.1"
    PORT: int = 8080
    TIMEZONE: str = "Asia/Jakarta"

    SECRET_KEY: str = "dev-secret-key-please-change-in-env"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 1440  # 24 hours

    DATABASE_URL: str = f"sqlite:///{(BASE_DIR / 'data' / 'finance.db').as_posix()}"

    TELEGRAM_BOT_TOKEN: str = ""
    ALLOWED_TELEGRAM_USER_IDS: str = ""
    ALLOWED_TELEGRAM_USERNAMES: str = ""
    GEMINI_API_KEY: str = ""

    model_config = SettingsConfigDict(
        env_file=str(BASE_DIR / ".env"),
        env_file_encoding="utf-8",
        extra="ignore",
    )

    @property
    def allowed_telegram_ids(self) -> List[int]:
        if not self.ALLOWED_TELEGRAM_USER_IDS.strip():
            return []
        ids: List[int] = []
        for part in self.ALLOWED_TELEGRAM_USER_IDS.split(","):
            part = part.strip()
            if part.isdigit():
                ids.append(int(part))
        return ids

    @property
    def allowed_telegram_usernames(self) -> List[str]:
        if not self.ALLOWED_TELEGRAM_USERNAMES.strip():
            return []
        return [
            part.strip().lstrip("@").lower()
            for part in self.ALLOWED_TELEGRAM_USERNAMES.split(",")
            if part.strip()
        ]


@lru_cache()
def get_settings() -> Settings:
    return Settings()
