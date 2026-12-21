"""A WorkDesk AI központi konfigurációs beállításait tartalmazó modul."""

import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent


class Config:
    """A WorkDesk AI központi konfigurációs beállításait kezeli."""

    SECRET_KEY = os.getenv("SECRET_KEY", "dev-key-change-me")

    DATABASE = os.getenv(
        "DATABASE_PATH",
        str(BASE_DIR / "data" / "workdesk.db"),
    )

    # AI beállítások – helyi Ollama
    AI_BASE_URL = os.getenv(
        "AI_BASE_URL",
        "http://localhost:11434/v1",
    )

    AI_MODEL = os.getenv(
        "AI_MODEL",
        "gemma3:4b",
    )

    AI_API_KEY = os.getenv("AI_API_KEY", "ollama")

    DEFAULT_TICKET_TARGET_HOURS = 8
