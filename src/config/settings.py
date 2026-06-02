from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    """
    應用程式設定，包含所有敏感的環境變數。
    pydantic-settings 會負責自動將環境變數 (或 .env 檔中的變數) 載入此類別。
    """
    GEMINI_API_KEY: str

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

@lru_cache
def get_settings() -> Settings:
    """
    回傳 Settings 的單例實例。
    利用 lru_cache 確保在同一個 process 下僅會初始化一次 Settings (也就只會讀取一次環境變數與 .env 檔)。
    """
    return Settings()
