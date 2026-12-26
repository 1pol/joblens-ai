from pathlib import Path

from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env")

    app_env: str = "local"
    log_level: str = "INFO"
    data_dir: Path = Path("../data")

    groq_api_key: SecretStr = SecretStr("")
    groq_model: str = "openai/gpt-oss-20b"


settings = Settings()