from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class AppSettings(BaseSettings):
    model_config = SettingsConfigDict(
        env_prefix="BAREFOOT_",
        env_file=".env",
        extra="ignore",
    )

    app_name: str = "barefoot-python"
    environment: str = Field(
        default="development",
        pattern="^(development|test|production)$",
    )
    debug: bool = False
    log_level: str = Field(
        default="INFO",
        pattern="^(DEBUG|INFO|WARNING|ERROR)$",
    )


@lru_cache(maxsize=1)
def get_settings() -> AppSettings:
    return AppSettings()
