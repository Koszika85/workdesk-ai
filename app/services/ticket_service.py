"""Modulo per la gestione della logica delle segnalazioni."""

import logging

from openai import OpenAIError

from app.repository import TicketEventRepository, TicketRepository
from app.services.ai_service import AIService
from app.services.assignment_service import AssignmentService

logger = logging.getLogger(__name__)


class TicketService:
    """Gestisce la creazione e la gestione delle segnalazioni."""

    def __init__(self):
        """Inizializza i repository per la gestione delle segnalazioni."""

        self.ticket_repository = TicketRepository()
        self.event_repository = TicketEventRepository()
        self.ai_service = AIService()

    def create_ticket(self, title, description, user_id, department_id=None):
        """Crea una segnalazione e registra l'evento di creazione."""

        if not title or not title.strip():
            raise ValueError("Il titolo della segnalazione è obbligatorio.")

        if not description or not description.strip():
            raise ValueError("La descrizione della segnalazione è obbligatoria.")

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
            logger.exception("Analisi della segnalazione tramite AI non riuscita.")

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
            description="La segnalazione è stata creata.",
        )

        AssignmentService().assign_ticket(ticket_id)
        return ticket_id

    def get_user_tickets(self, user_id):
        """Recupera le segnalazioni dell'utente."""

        return self.ticket_repository.get_by_creator(user_id)

    def generate_user_ticket_report(self, user_id):
        """Genera un report AI delle segnalazioni dell'utente."""

        tickets = self.get_user_tickets(user_id)
        return self.ai_service.generate_ticket_report(tickets)

    def get_user_ticket(self, ticket_id, user_id):
        """Recupera una segnalazione dell'utente tramite il suo ID."""

        ticket = self.ticket_repository.get_by_id(ticket_id)

        if ticket is None or ticket["created_by"] != user_id:
            return None

        return ticket

    def get_ticket_details(self, ticket_id, user_id, user_role):
        """Recupera i dettagli di una segnalazione in base ai permessi."""

        ticket = self.ticket_repository.get_by_id(ticket_id)

        if ticket is None:
            return None, []

        if user_role == "member" and ticket["created_by"] != user_id:
            return None, []

        events = self.event_repository.get_by_ticket(ticket_id)

        return ticket, events

    def get_all_tickets(
        self,
        search="",
        status="",
        priority="",
        creator_id="",
        operator_id="",
        date_from="",
        date_to="",
    ):
        """Recupera le segnalazioni in base ai criteri di ricerca."""

        return self.ticket_repository.get_all(
            search=search,
            status=status,
            priority=priority,
            creator_id=creator_id,
            operator_id=operator_id,
            date_from=date_from,
            date_to=date_to,
        )

    def get_dashboard_stats(self):
        """Recupera le statistiche necessarie per la dashboard."""

        return self.ticket_repository.get_dashboard_stats()

    def update_ticket_status(self, ticket_id, status, user_id):
        """Modifica lo stato di una segnalazione e registra l'evento."""

        allowed_statuses = ("open", "in_progress", "closed")

        if status not in allowed_statuses:
            raise ValueError("Stato della segnalazione non valido.")

        ticket = self.ticket_repository.get_by_id(ticket_id)

        if ticket is None:
            raise ValueError("Segnalazione non trovata.")

        self.ticket_repository.update_status(ticket_id, status)

        status_labels = {
            "open": "Aperta",
            "in_progress": "In lavorazione",
            "closed": "Chiusa",
        }

        self.event_repository.create(
            ticket_id=ticket_id,
            user_id=user_id,
            event_type="status_changed",
            description=(
                f"Lo stato della segnalazione è cambiato in: {status_labels[status]}."
            ),
        )
