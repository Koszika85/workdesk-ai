"""Test per il servizio di assegnazione automatica."""

from app.services.assignment_service import AssignmentService


def test_assign_operator_returns_none_without_operators(app):
    """Verifica il comportamento quando non ci sono operatori attivi."""

    with app.app_context():
        service = AssignmentService()

        operator_id = service.assign_operator()

        assert operator_id is None


from app.repository import TicketRepository, UserRepository


def test_assign_operator_selects_least_busy(app):
    """Verifica la selezione dell'operatore con meno segnalazioni attive."""

    with app.app_context():
        user_repository = UserRepository()
        ticket_repository = TicketRepository()
        service = AssignmentService()

        operator_1 = user_repository.create(
            "operator1",
            "operator1@example.com",
            "test_hash",
            role="operator",
        )

        operator_2 = user_repository.create(
            "operator2",
            "operator2@example.com",
            "test_hash",
            role="operator",
        )

        creator_id = user_repository.create(
            "creator",
            "creator@example.com",
            "test_hash",
        )

        ticket_id = ticket_repository.create(
            "Ticket assegnato",
            "Descrizione",
            creator_id,
        )

        ticket_repository.assign_operator(ticket_id, operator_1)

        selected_operator = service.assign_operator()

        assert selected_operator == operator_2
