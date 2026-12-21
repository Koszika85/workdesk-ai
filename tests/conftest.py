"""Configurazioni e fixture condivise per i test pytest."""

import pytest

from app import create_app


@pytest.fixture
def app(tmp_path):
    """Létrehoz egy külön tesztadatbázist használó Flask alkalmazást."""

    class TestConfig:
        """A tesztekhez használt elkülönített alkalmazáskonfiguráció."""

        TESTING = True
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
    """Létrehozza a Flask tesztklienst."""

    return app.test_client()
