from functools import lru_cache
from pathlib import Path

from pydantic import Field, HttpUrl
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_prefix="SSA_QA_",
        env_file=".env",
        extra="ignore",
    )

    environment: str = "local"
    base_url: HttpUrl = HttpUrl("https://www.ssa.gov")
    browser: str = Field(default="chromium", pattern="^(chromium|firefox|webkit)$")
    headless: bool = True
    slow_mo_ms: int = Field(default=0, ge=0, le=5000)
    timeout_ms: int = Field(default=30_000, ge=1_000, le=120_000)
    screenshot_on_failure: bool = True
    trace_on_failure: bool = True
    video_on_failure: bool = False
    output_dir: Path = Path("artifacts")
    api_base_url: HttpUrl = HttpUrl("http://127.0.0.1:8765")


@lru_cache
def get_settings() -> Settings:
    return Settings()
