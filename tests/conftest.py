"""Configurazioni e fixture condivise per i test pytest."""

import pytest

from app import create_app


@pytest.fixture
def app(tmp_path):
    """Crea un'applicazione Flask che utilizza un database di test separato."""

    class TestConfig:
        """Configurazione dell'applicazione isolata utilizzata nei test."""

        TESTING = True
        WTF_CSRF_ENABLED = False
        SECRET_KEY = "test-secret-key"
        DATABASE = str(tmp_path / "test_workdesk.db")
        AI_BASE_URL = "http://localhost:11434/v1"
        AI_MODEL = "gemma3:4b"
        AI_API_KEY = "ollama"
        DEFAULT_TICKET_TARGET_HOURS = 8

    app = create_app(TestConfig)

    yield app


@pytest.fixture
def client(app):
    """Crea il client di test Flask."""

    return app.test_client()
