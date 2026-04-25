import enum
import os
from pathlib import Path
from tempfile import gettempdir
from typing import Optional

from pydantic import field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


TEMP_DIR = Path(gettempdir())

class LogLevel(str, enum.Enum):
    """Possible log levels."""

    NOTSET = "NOTSET"
    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    FATAL = "FATAL"


class Settings(
    BaseSettings,
):
    """
    Application settings.

    These parameters can be configured
    with environment variables.
    """

    host: str = "[IP_ADDRESS]"
    port: int = 8000
    # quantity of workers for uvicorn
    workers_count: int = 1

    # gRPC server CORE
    grpc_server_host: str = "127.0.0.1"
    grpc_server_port: int = 50000

    # Enable uvicorn reloading
    reload: bool = False

    # Current environment
    environment: str = "dev"

    log_level: LogLevel = LogLevel.INFO

    model_config = SettingsConfigDict(
        env_file=Path(__file__).parent.parent / ".env",
        env_prefix="",
        env_file_encoding="utf-8",
    )

settings = Settings()