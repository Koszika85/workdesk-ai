"""A bejelentések automatikus kiosztását kezelő modul."""

from app.repository import (
    UserRepository,
    TicketRepository,
    TicketEventRepository,
)


class AssignmentService:
    """A bejelentéseket a legkevésbé terhelt operátorhoz rendeli."""

    def __init__(self):
        """Létrehozza a kiosztáshoz szükséges repository-kat."""

        self.user_repository = UserRepository()
        self.ticket_repository = TicketRepository()
        self.event_repository = TicketEventRepository()

    def assign_operator(self):
        """Kiválasztja a legkevésbé terhelt operátort."""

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
        """Kiválasztja és hozzárendeli az operátort a bejelentéshez."""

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
            description="A bejelentés operátorhoz lett rendelve.",
        )

        return operator_id
