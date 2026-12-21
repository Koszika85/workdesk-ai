"""Modulo per la gestione dell'assegnazione automatica delle segnalazioni."""

from app.repository import (
    TicketEventRepository,
    TicketRepository,
    UserRepository,
)


class AssignmentService:
    """Assegna le segnalazioni all'operatore meno impegnato."""

    def __init__(self):
        """Inizializza i repository necessari per l'assegnazione."""

        self.user_repository = UserRepository()
        self.ticket_repository = TicketRepository()
        self.event_repository = TicketEventRepository()

    def assign_operator(self):
        """Seleziona l'operatore meno impegnato."""

        operators = self.user_repository.get_operators()

        if not operators:
            return None

        selected_operator = min(
            operators,
            key=lambda operator: (
                self.ticket_repository.count_active_by_operator(operator["id"]),
                self.ticket_repository.get_last_assignment(operator["id"]) or "",
            ),
        )

        return selected_operator["id"]

    def assign_ticket(self, ticket_id):
        """Seleziona e assegna un operatore alla segnalazione."""

        operator_id = self.assign_operator()

        if operator_id is None:
            return None

        self.ticket_repository.assign_operator(
            ticket_id=ticket_id,
            operator_id=operator_id,
        )

        self.event_repository.create(
            ticket_id=ticket_id,
            user_id=operator_id,
            event_type="assigned",
            description="La segnalazione è stata assegnata a un operatore.",
        )

        return operator_id
