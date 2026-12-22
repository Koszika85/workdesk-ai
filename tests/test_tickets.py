"""Test per il servizio di gestione delle segnalazioni."""

from unittest.mock import MagicMock, patch

import pytest
from openai import OpenAIError

from app.database import get_db
from app.services.ticket_service import TicketService


def test_create_ticket_rejects_empty_title(app):
    """Verifica che il titolo vuoto venga rifiutato."""

    with app.app_context():
        service = TicketService()

        with pytest.raises(
            ValueError, match="Il titolo della segnalazione è obbligatorio."
        ):
            service.create_ticket(
                title="",
                description="Descrizione di prova",
                user_id=1,
            )


def test_create_ticket_rejects_empty_description(app):
    """Verifica che la descrizione vuota venga rifiutata."""

    with app.app_context():
        service = TicketService()

        with pytest.raises(
            ValueError,
            match="La descrizione della segnalazione è obbligatoria.",
        ):
            service.create_ticket(
                title="Titolo di prova",
                description="",
                user_id=1,
            )


@patch("app.services.ticket_service.AssignmentService")
def test_create_ticket_success(mock_assignment, app):
    """Verifica la creazione corretta di una segnalazione."""

    with app.app_context():
        service = TicketService()

        service.ai_service.analyze_ticket = MagicMock(
            return_value={
                "category": "IT",
                "priority": "high",
                "reason": "Problema tecnico urgente.",
            }
        )

        service.ticket_repository.create = MagicMock(return_value=123)
        service.event_repository.create = MagicMock()

        ticket_id = service.create_ticket(
            title="  Computer guasto  ",
            description="  Il computer non si avvia.  ",
            user_id=1,
            department_id=2,
        )

        assert ticket_id == 123

        service.ticket_repository.create.assert_called_once_with(
            title="Computer guasto",
            description="Il computer non si avvia.",
            created_by=1,
            department_id=2,
            priority="high",
            category="IT",
            ai_reason="Problema tecnico urgente.",
        )

        service.event_repository.create.assert_called_once()

        mock_assignment.return_value.assign_ticket.assert_called_once_with(123)


def test_create_ticket_without_ai_result(app):
    """Verifica la creazione della segnalazione senza analisi AI."""

    with app.app_context():
        service = TicketService()

        service.ai_service.analyze_ticket = MagicMock(
            side_effect=ValueError("Risposta AI non valida.")
        )

        service.ticket_repository.create = MagicMock(return_value=124)
        service.event_repository.create = MagicMock()

        with patch("app.services.ticket_service.AssignmentService") as mock_assignment:
            ticket_id = service.create_ticket(
                title="Problema tecnico",
                description="Descrizione del problema.",
                user_id=1,
            )

        assert ticket_id == 124

        service.ticket_repository.create.assert_called_once_with(
            title="Problema tecnico",
            description="Descrizione del problema.",
            created_by=1,
            department_id=None,
            priority="normal",
            category=None,
            ai_reason=None,
        )

        mock_assignment.return_value.assign_ticket.assert_called_once_with(124)


def test_member_cannot_access_another_users_ticket(client, app):
    """Verifica che un utente non possa accedere alla segnalazione altrui."""

    # Registrazione del primo utente
    client.post(
        "/auth/register",
        data={
            "username": "utente1",
            "email": "utente1@example.com",
            "password": "Teszt123!",
            "password_confirm": "Teszt123!",
        },
    )

    # Accesso del primo utente
    client.post(
        "/auth/login",
        data={
            "email": "utente1@example.com",
            "password": "Teszt123!",
        },
    )

    # Creazione della segnalazione senza chiamate AI reali
    with (
        patch(
            "app.services.ticket_service.AIService.analyze_ticket",
            return_value={
                "category": "IT",
                "priority": "normal",
                "reason": "Analisi di prova.",
            },
        ),
        patch("app.services.ticket_service.AssignmentService.assign_ticket"),
    ):
        response = client.post(
            "/tickets/create",
            data={
                "title": "Ticket privato",
                "description": "Questa segnalazione appartiene al primo utente.",
            },
        )

    assert response.status_code == 302

    # Recupero dell'ID della segnalazione creata
    with app.app_context():
        db = get_db()
        ticket = db.execute(
            "SELECT id FROM tickets WHERE title = ?",
            ("Ticket privato",),
        ).fetchone()

        assert ticket is not None
        ticket_id = ticket["id"]

    # Disconnessione del primo utente
    client.post("/auth/logout")

    # Registrazione del secondo utente
    client.post(
        "/auth/register",
        data={
            "username": "utente2",
            "email": "utente2@example.com",
            "password": "Teszt123!",
            "password_confirm": "Teszt123!",
        },
    )

    # Accesso del secondo utente
    client.post(
        "/auth/login",
        data={
            "email": "utente2@example.com",
            "password": "Teszt123!",
        },
    )

    # Tentativo di accesso alla segnalazione del primo utente
    response = client.get(f"/tickets/{ticket_id}")

    assert response.status_code == 404


@patch("app.services.ticket_service.AssignmentService")
def test_create_ticket_when_ai_is_unavailable(mock_assignment, app):
    """Verifica la creazione della segnalazione quando l'AI non è disponibile."""

    with app.app_context():
        service = TicketService()

        service.ai_service.analyze_ticket = MagicMock(
            side_effect=OpenAIError("Connessione AI non disponibile.")
        )

        service.ticket_repository.create = MagicMock(return_value=125)
        service.event_repository.create = MagicMock()

        ticket_id = service.create_ticket(
            title="Problema di rete",
            description="La connessione aziendale non funziona.",
            user_id=1,
        )

        assert ticket_id == 125

        service.ticket_repository.create.assert_called_once_with(
            title="Problema di rete",
            description="La connessione aziendale non funziona.",
            created_by=1,
            department_id=None,
            priority="normal",
            category=None,
            ai_reason=None,
        )

        service.event_repository.create.assert_called_once()

        mock_assignment.return_value.assign_ticket.assert_called_once_with(125)
