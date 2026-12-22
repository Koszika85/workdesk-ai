"""Modulo contenente le impostazioni di configurazione centrali di WorkDesk AI."""

import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent.parent


class Config:
    """Gestisce le impostazioni di configurazione centrali di WorkDesk AI."""

    SECRET_KEY = os.getenv("SECRET_KEY")
    if not SECRET_KEY or len(SECRET_KEY) < 32:
        raise RuntimeError(
            "SECRET_KEY mancante o troppo corta. "
            "Configurare una chiave sicura nel file .env."
        )

    DATABASE = os.getenv(
        "DATABASE_PATH",
        str(BASE_DIR / "data" / "workdesk.db"),
    )

    # Configurazione AI – Ollama locale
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
