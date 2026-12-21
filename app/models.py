"""Modulo contenente i modelli di dati di WorkDesk AI."""

from flask_login import UserMixin


class User(UserMixin):
    """Rappresenta i dati degli utenti del sistema."""

    def __init__(
        self,
        id,
        username,
        email,
        password_hash,
        role,
        department_id=None,
        is_active=True,
    ):
        """Crea l'oggetto utente."""

        self.id = id
        self.username = username
        self.email = email
        self.password_hash = password_hash
        self.role = role
        self.department_id = department_id
        self._is_active = is_active

    @property
    def is_active(self):
        """Restituisce un valore che indica se l'account utente è attivo."""

        return self._is_active


class Department:
    """Rappresenta i dati dei reparti aziendali."""

    def __init__(self, id, name, description=None):
        """Crea l'oggetto reparto."""

        self.id = id
        self.name = name
        self.description = description


class Ticket:
    """Rappresenta i dati delle segnalazioni create nel sistema."""

    def __init__(
        self,
        id,
        title,
        description,
        status,
        priority,
        created_by,
        assigned_to=None,
        department_id=None,
        created_at=None,
        target_at=None,
    ):
        """Crea l'oggetto segnalazione."""

        self.id = id
        self.title = title
        self.description = description
        self.status = status
        self.priority = priority
        self.created_by = created_by
        self.assigned_to = assigned_to
        self.department_id = department_id
        self.created_at = created_at
        self.target_at = target_at


class TicketEvent:
    """Rappresenta gli eventi associati alle segnalazioni."""

    def __init__(
        self,
        id,
        ticket_id,
        user_id,
        event_type,
        description,
        created_at=None,
    ):
        """Crea l'oggetto evento della segnalazione."""

        self.id = id
        self.ticket_id = ticket_id
        self.user_id = user_id
        self.event_type = event_type
        self.description = description
        self.created_at = created_at


class AuditLog:
    """Registra le operazioni amministrative del sistema."""

    def __init__(
        self,
        id,
        user_id,
        action,
        target_type=None,
        target_id=None,
        details=None,
        created_at=None,
    ):
        """Crea una voce del registro di audit."""

        self.id = id
        self.user_id = user_id
        self.action = action
        self.target_type = target_type
        self.target_id = target_id
        self.details = details
        self.created_at = created_at
