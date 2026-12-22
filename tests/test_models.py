"""Test dei modelli dell'applicazione."""

from app.models import AuditLog, Ticket, TicketEvent, User


def test_user_model():
    """Verifica i dati e i valori predefiniti del modello utente."""

    user = User(
        id=1,
        username="testuser",
        email="test@example.com",
        password_hash="hashed_password",
        role="member",
    )

    assert user.id == 1
    assert user.username == "testuser"
    assert user.email == "test@example.com"
    assert user.password_hash == "hashed_password"
    assert user.role == "member"
    assert user.department_id is None
    assert user.is_active is True
    assert user.get_id() == "1"


def test_ticket_model():
    """Verifica la corretta memorizzazione dei dati della segnalazione."""

    ticket = Ticket(
        id=1,
        title="Problema rete",
        description="Connessione non disponibile",
        status="open",
        priority="high",
        created_by=10,
        assigned_to=20,
        department_id=2,
        created_at="2026-12-22 09:00:00",
        target_at="2026-12-22 17:00:00",
    )

    assert ticket.id == 1
    assert ticket.title == "Problema rete"
    assert ticket.description == "Connessione non disponibile"
    assert ticket.status == "open"
    assert ticket.priority == "high"
    assert ticket.created_by == 10
    assert ticket.assigned_to == 20
    assert ticket.department_id == 2
    assert ticket.created_at == "2026-12-22 09:00:00"
    assert ticket.target_at == "2026-12-22 17:00:00"


def test_ticket_optional_fields():
    """Verifica i valori predefiniti dei campi opzionali della segnalazione."""

    ticket = Ticket(
        id=2,
        title="Problema software",
        description="Applicazione non funzionante",
        status="open",
        priority="normal",
        created_by=10,
    )

    assert ticket.assigned_to is None
    assert ticket.department_id is None
    assert ticket.created_at is None
    assert ticket.target_at is None


def test_ticket_event_model():
    """Verifica la corretta memorizzazione dei dati dell'evento."""

    event = TicketEvent(
        id=1,
        ticket_id=10,
        user_id=20,
        event_type="assigned",
        description="Segnalazione assegnata a un operatore.",
        created_at="2026-12-22 09:00:00",
    )

    assert event.id == 1
    assert event.ticket_id == 10
    assert event.user_id == 20
    assert event.event_type == "assigned"
    assert event.description == "Segnalazione assegnata a un operatore."
    assert event.created_at == "2026-12-22 09:00:00"


def test_ticket_event_without_created_at():
    """Verifica che la data di creazione dell'evento sia facoltativa."""

    event = TicketEvent(
        id=2,
        ticket_id=10,
        user_id=20,
        event_type="created",
        description="Segnalazione creata.",
    )

    assert event.created_at is None


def test_audit_log_model():
    """Verifica la corretta memorizzazione dei dati del registro di audit."""

    audit_log = AuditLog(
        id=1,
        user_id=10,
        action="user_role_updated",
        target_type="user",
        target_id=20,
        details="Ruolo modificato da member a operator.",
        created_at="2026-12-22 09:00:00",
    )

    assert audit_log.id == 1
    assert audit_log.user_id == 10
    assert audit_log.action == "user_role_updated"
    assert audit_log.target_type == "user"
    assert audit_log.target_id == 20
    assert audit_log.details == "Ruolo modificato da member a operator."
    assert audit_log.created_at == "2026-12-22 09:00:00"


def test_audit_log_optional_fields():
    """Verifica i valori predefiniti dei campi opzionali del registro di audit."""

    audit_log = AuditLog(
        id=2,
        user_id=10,
        action="user_role_updated",
    )

    assert audit_log.target_type is None
    assert audit_log.target_id is None
    assert audit_log.details is None
    assert audit_log.created_at is None
