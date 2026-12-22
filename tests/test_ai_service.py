"""Test per il servizio AI."""

from unittest.mock import MagicMock, patch

import pytest

from app.services.ai_service import AIService


def test_analyze_ticket_returns_valid_result(app):
    """Verifica l'elaborazione corretta di una risposta AI valida."""

    mock_client = MagicMock()
    mock_client.chat.completions.create.return_value.choices[0].message.content = """
    {
        "category": "hardware",
        "priority": "high",
        "reason": "Il computer non si avvia."
    }
    """

    with (
        app.app_context(),
        patch(
            "app.services.ai_service.OpenAI",
            return_value=mock_client,
        ),
    ):
        service = AIService()
        result = service.analyze_ticket(
            title="Computer guasto",
            description="Il computer non si avvia.",
        )

    assert result["category"] == "hardware"
    assert result["priority"] == "high"
    assert result["reason"] == "Il computer non si avvia."


def test_analyze_ticket_rejects_invalid_category(app):
    """Verifica il rifiuto di una categoria non valida."""

    mock_client = MagicMock()
    mock_client.chat.completions.create.return_value.choices[0].message.content = """
    {
        "category": "finance",
        "priority": "high",
        "reason": "Problema di prova."
    }
    """

    with (
        app.app_context(),
        patch(
            "app.services.ai_service.OpenAI",
            return_value=mock_client,
        ),
    ):
        service = AIService()

        with pytest.raises(
            ValueError,
            match="L'AI ha restituito una categoria non valida.",
        ):
            service.analyze_ticket(
                title="Problema contabile",
                description="Descrizione di prova.",
            )


def test_analyze_ticket_rejects_invalid_priority(app):
    """Verifica il rifiuto di una priorità non valida."""

    mock_client = MagicMock()
    mock_client.chat.completions.create.return_value.choices[0].message.content = """
    {
        "category": "hardware",
        "priority": "critical",
        "reason": "Problema di prova."
    }
    """

    with (
        app.app_context(),
        patch(
            "app.services.ai_service.OpenAI",
            return_value=mock_client,
        ),
    ):
        service = AIService()

        with pytest.raises(
            ValueError,
            match="L'AI ha restituito una priorità non valida.",
        ):
            service.analyze_ticket(
                title="Computer guasto",
                description="Descrizione di prova.",
            )


def test_analyze_ticket_rejects_empty_reason(app):
    """Verifica il rifiuto di una spiegazione vuota."""

    mock_client = MagicMock()
    mock_client.chat.completions.create.return_value.choices[0].message.content = """
    {
        "category": "hardware",
        "priority": "high",
        "reason": ""
    }
    """

    with (
        app.app_context(),
        patch(
            "app.services.ai_service.OpenAI",
            return_value=mock_client,
        ),
    ):
        service = AIService()

        with pytest.raises(
            ValueError,
            match="La spiegazione dell'AI non è valida.",
        ):
            service.analyze_ticket(
                title="Computer guasto",
                description="Non si avvia.",
            )


def test_analyze_ticket_rejects_long_reason(app):
    """Verifica il rifiuto di una spiegazione troppo lunga."""

    mock_client = MagicMock()
    mock_client.chat.completions.create.return_value.choices[0].message.content = """
    {
        "category": "hardware",
        "priority": "high",
        "reason": "Questo è un problema molto grave che richiede un intervento immediato perché il computer non funziona correttamente e impedisce completamente lo svolgimento delle normali attività lavorative quotidiane dell'azienda durante tutta la giornata lavorativa senza possibilità di utilizzare strumenti alternativi."
    }
    """

    with (
        app.app_context(),
        patch(
            "app.services.ai_service.OpenAI",
            return_value=mock_client,
        ),
    ):
        service = AIService()

        with pytest.raises(
            ValueError,
            match="La spiegazione dell'AI supera il limite di 30 parole.",
        ):
            service.analyze_ticket(
                title="Computer guasto",
                description="Non si avvia.",
            )


def test_analyze_ticket_rejects_invalid_json(app):
    """Verifica il rifiuto di una risposta JSON non valida."""

    mock_client = MagicMock()
    mock_client.chat.completions.create.return_value.choices[0].message.content = (
        "Questa non è una risposta JSON valida."
    )

    with (
        app.app_context(),
        patch(
            "app.services.ai_service.OpenAI",
            return_value=mock_client,
        ),
    ):
        service = AIService()

        with pytest.raises(ValueError):
            service.analyze_ticket(
                title="Computer guasto",
                description="Non si avvia.",
            )


def test_analyze_ticket_accepts_markdown_json(app):
    """Verifica l'elaborazione di JSON racchiuso in Markdown."""

    mock_client = MagicMock()
    mock_client.chat.completions.create.return_value.choices[
        0
    ].message.content = """```json
{
    "category": "hardware",
    "priority": "high",
    "reason": "Il computer non si avvia."
}
```"""

    with (
        app.app_context(),
        patch(
            "app.services.ai_service.OpenAI",
            return_value=mock_client,
        ),
    ):
        service = AIService()
        result = service.analyze_ticket(
            title="Computer guasto",
            description="Non si avvia.",
        )

    assert result["category"] == "hardware"
    assert result["priority"] == "high"


def test_generate_ticket_report(app):
    """Verifica la generazione corretta del report AI."""

    mock_client = MagicMock()
    mock_client.chat.completions.create.return_value.choices[0].message.content = (
        "# Report AI\n\nProblemi hardware ricorrenti."
    )

    tickets = [
        {
            "title": "Computer guasto",
            "description": "Il computer non si avvia.",
            "status": "open",
            "priority": "high",
            "category": "hardware",
            "created_at": "2026-12-22",
        }
    ]

    with (
        app.app_context(),
        patch(
            "app.services.ai_service.OpenAI",
            return_value=mock_client,
        ),
    ):
        result = AIService().generate_ticket_report(tickets)

    assert "# Report AI" in result
    assert "Problemi hardware ricorrenti" in result
    mock_client.chat.completions.create.assert_called_once()
