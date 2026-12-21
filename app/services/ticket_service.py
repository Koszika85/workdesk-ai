"""A jegyek üzleti logikáját kezelő modul."""

import logging

from openai import OpenAIError

from app.repository import TicketEventRepository, TicketRepository
from app.services.ai_service import AIService
from app.services.assignment_service import AssignmentService

logger = logging.getLogger(__name__)


class TicketService:
    """A jegyek létrehozását és kezelését végzi."""

    def __init__(self):
        """Létrehozza a jegykezelés repository kapcsolatait."""

        self.ticket_repository = TicketRepository()
        self.event_repository = TicketEventRepository()
        self.ai_service = AIService()

    def create_ticket(self, title, description, user_id, department_id=None):
        """Létrehoz egy jegyet és rögzíti a létrehozás eseményét."""

        if not title or not title.strip():
            raise ValueError("A bejelentés címe kötelező.")

        if not description or not description.strip():
            raise ValueError("A bejelentés leírása kötelező.")

        category = None
        priority = "normal"
        ai_reason = None

        try:
            ai_result = self.ai_service.analyze_ticket(
                title.strip(),
                description.strip(),
            )

            category = ai_result["category"]
            priority = ai_result["priority"]
            ai_reason = ai_result["reason"]

        except (OpenAIError, ValueError):
            logger.exception("Az AI-alapú jegyelemzés sikertelen.")

        ticket_id = self.ticket_repository.create(
            title=title.strip(),
            description=description.strip(),
            created_by=user_id,
            department_id=department_id,
            priority=priority,
            category=category,
            ai_reason=ai_reason,
        )

        self.event_repository.create(
            ticket_id=ticket_id,
            user_id=user_id,
            event_type="created",
            description="A bejelentés létrejött.",
        )

        AssignmentService().assign_ticket(ticket_id)
        return ticket_id

    def get_user_tickets(self, user_id):
        """Lekéri a felhasználó saját bejelentéseit."""

        return self.ticket_repository.get_by_creator(user_id)

    def get_user_ticket(self, ticket_id, user_id):
        """Lekéri a felhasználó saját bejelentését azonosító alapján."""

        ticket = self.ticket_repository.get_by_id(ticket_id)

        if ticket is None or ticket["created_by"] != user_id:
            return None

        return ticket

    def get_ticket_details(self, ticket_id, user_id, user_role):
        """Lekéri a bejelentés részleteit jogosultság alapján."""

        ticket = self.ticket_repository.get_by_id(ticket_id)

        if ticket is None:
            return None, []

        if user_role == "member" and ticket["created_by"] != user_id:
            return None, []

        events = self.event_repository.get_by_ticket(ticket_id)

        return ticket, events

    def get_all_tickets(self, search="", status=""):
        """Lekéri a keresési feltételeknek megfelelő bejelentéseket."""

        return self.ticket_repository.get_all(
            search=search,
            status=status,
        )

    def get_dashboard_stats(self):
        """Lekéri a vezetői vezérlőpulthoz szükséges statisztikákat."""

        return self.ticket_repository.get_dashboard_stats()

    def update_ticket_status(self, ticket_id, status, user_id):
        """Módosítja a bejelentés állapotát és rögzíti az eseményt."""

        allowed_statuses = ("open", "in_progress", "closed")

        if status not in allowed_statuses:
            raise ValueError("Érvénytelen bejelentési állapot.")

        ticket = self.ticket_repository.get_by_id(ticket_id)

        if ticket is None:
            raise ValueError("A bejelentés nem található.")

        self.ticket_repository.update_status(ticket_id, status)

        self.event_repository.create(
            ticket_id=ticket_id,
            user_id=user_id,
            event_type="status_changed",
            description=f"A bejelentés állapota erre változott: {status}.",
        )
