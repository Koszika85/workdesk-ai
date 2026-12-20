"""A WorkDesk AI adatbázis-modelljeit tartalmazó modul."""

from flask_login import UserMixin


class User(UserMixin):
    """A rendszer felhasználóinak adatait reprezentálja."""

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
        """Létrehozza a felhasználó objektumát."""

        self.id = id
        self.username = username
        self.email = email
        self.password_hash = password_hash
        self.role = role
        self.department_id = department_id
        self._is_active = is_active

    @property
    def is_active(self):
        """Visszaadja, hogy a felhasználói fiók aktív-e."""

        return self._is_active


class Department:
    """A vállalati részlegek adatait reprezentálja."""

    def __init__(self, id, name, description=None):
        """Létrehozza a részleg objektumát."""

        self.id = id
        self.name = name
        self.description = description


class Ticket:
    """A rendszerben létrehozott jegyek adatait reprezentálja."""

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
        """Létrehozza a jegy objektumát."""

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
    """A jegyekhez kapcsolódó eseményeket reprezentálja."""

    def __init__(
        self,
        id,
        ticket_id,
        user_id,
        event_type,
        description,
        created_at=None,
    ):
        """Létrehozza a jegyesemény objektumát."""

        self.id = id
        self.ticket_id = ticket_id
        self.user_id = user_id
        self.event_type = event_type
        self.description = description
        self.created_at = created_at


class AuditLog:
    """A rendszer adminisztratív műveleteit naplózza."""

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
        """Létrehozza az auditnapló-bejegyzést."""

        self.id = id
        self.user_id = user_id
        self.action = action
        self.target_type = target_type
        self.target_id = target_id
        self.details = details
        self.created_at = created_at
