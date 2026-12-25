from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict

BASE_DIR = Path(__file__).resolve().parents[2]


class Settings(BaseSettings):
    app_name: str = "Corporate IT Control Plane"
    app_version: str = "1.0.0"
    environment: str = "development"

    database_url: str = (
        f"sqlite:///{(BASE_DIR / 'database' / 'control_plane.db').as_posix()}"
    )

    model_config = SettingsConfigDict(
        env_file=BASE_DIR / ".env",
        extra="ignore"
    )


settings = Settings()