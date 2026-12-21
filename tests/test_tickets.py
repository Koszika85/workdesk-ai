"""Test per il servizio di gestione delle segnalazioni."""

from unittest.mock import MagicMock, patch

import pytest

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
