"""Test per le operazioni del repository degli utenti."""

from app.repository import (
    DepartmentRepository,
    TicketRepository,
    UserRepository,
)


def test_create_user(app):
    """Verifica la creazione di un nuovo utente."""

    with app.app_context():
        repository = UserRepository()

        user_id = repository.create(
            username="repository_user",
            email="repository@example.com",
            password_hash="hash_test",
        )

        user = repository.get_by_id(user_id)

        assert user is not None
        assert user["username"] == "repository_user"
        assert user["email"] == "repository@example.com"
        assert user["role"] == "member"


def test_get_user_by_email_and_username(app):
    """Verifica la ricerca di un utente tramite e-mail e nome utente."""

    with app.app_context():
        repository = UserRepository()

        repository.create(
            username="search_user",
            email="search@example.com",
            password_hash="hash_test",
        )

        user_by_email = repository.get_by_email("search@example.com")
        user_by_username = repository.get_by_username("search_user")

        assert user_by_email is not None
        assert user_by_username is not None
        assert user_by_email["id"] == user_by_username["id"]


def test_get_all_users_and_update_role(app):
    """Verifica il recupero degli utenti e la modifica del ruolo."""

    with app.app_context():
        repository = UserRepository()

        user_id = repository.create(
            username="role_user",
            email="role@example.com",
            password_hash="hash_test",
        )

        repository.update_role(user_id, "operator")

        users = repository.get_all()
        user = repository.get_by_id(user_id)

        assert len(users) == 1
        assert user["role"] == "operator"
        assert "password_hash" not in users[0]


def test_get_operators_returns_only_active_operators(app):
    """Verifica il recupero dei soli operatori attivi."""

    with app.app_context():
        repository = UserRepository()

        operator_id = repository.create(
            username="active_operator",
            email="operator@example.com",
            password_hash="hash_test",
            role="operator",
        )

        inactive_id = repository.create(
            username="inactive_operator",
            email="inactive@example.com",
            password_hash="hash_test",
            role="operator",
        )

        from app.database import get_db

        get_db().execute(
            "UPDATE users SET is_active = 0 WHERE id = ?",
            (inactive_id,),
        )
        get_db().commit()

        operators = repository.get_operators()

        assert len(operators) == 1
        assert operators[0]["id"] == operator_id


def test_create_department(app):
    """Verifica la creazione di un nuovo reparto."""

    with app.app_context():
        repository = DepartmentRepository()

        department_id = repository.create(
            name="IT",
            description="Reparto informatico",
        )

        department = repository.get_by_id(department_id)

        assert department is not None
        assert department["name"] == "IT"
        assert department["description"] == "Reparto informatico"


def test_get_all_departments(app):
    """Verifica il recupero dei reparti in ordine alfabetico."""

    with app.app_context():
        repository = DepartmentRepository()

        repository.create("Produzione", "Reparto produttivo")
        repository.create("Amministrazione", "Reparto amministrativo")
        repository.create("IT", "Reparto informatico")

        departments = repository.get_all()

        names = [department["name"] for department in departments]

        assert names == ["Amministrazione", "IT", "Produzione"]


def test_create_ticket(app):
    """Verifica la creazione e il recupero di una segnalazione."""

    with app.app_context():
        user_repository = UserRepository()
        ticket_repository = TicketRepository()

        user_id = user_repository.create(
            "ticketuser",
            "ticket@example.com",
            "test_hash",
        )

        ticket_id = ticket_repository.create(
            title="Computer guasto",
            description="Il computer non si avvia.",
            created_by=user_id,
            priority="high",
            category="hardware",
        )

        ticket = ticket_repository.get_by_id(ticket_id)

        assert ticket is not None
        assert ticket["title"] == "Computer guasto"
        assert ticket["description"] == "Il computer non si avvia."
        assert ticket["created_by"] == user_id
        assert ticket["priority"] == "high"
        assert ticket["category"] == "hardware"
        assert ticket["status"] == "open"


def test_get_tickets_by_creator(app):
    """Verifica il recupero delle segnalazioni create da un utente."""

    with app.app_context():
        user_repository = UserRepository()
        ticket_repository = TicketRepository()

        user_id = user_repository.create(
            "creator",
            "creator@example.com",
            "test_hash",
        )

        other_user_id = user_repository.create(
            "other",
            "other@example.com",
            "test_hash",
        )

        ticket_repository.create(
            "Primo ticket",
            "Descrizione 1",
            user_id,
        )

        ticket_repository.create(
            "Secondo ticket",
            "Descrizione 2",
            user_id,
        )

        ticket_repository.create(
            "Ticket altro utente",
            "Descrizione 3",
            other_user_id,
        )

        tickets = ticket_repository.get_by_creator(user_id)

        assert len(tickets) == 2
        assert all(ticket["created_by"] == user_id for ticket in tickets)


def test_get_all_tickets_with_filters(app):
    """Verifica la ricerca e il filtraggio delle segnalazioni."""

    with app.app_context():
        user_repository = UserRepository()
        ticket_repository = TicketRepository()

        user_id = user_repository.create(
            "filteruser",
            "filter@example.com",
            "test_hash",
        )

        ticket_repository.create(
            "Computer guasto",
            "Il computer non si avvia.",
            user_id,
        )

        ticket_id = ticket_repository.create(
            "Stampante guasta",
            "La stampante non funziona.",
            user_id,
        )

        ticket_repository.update_status(ticket_id, "in_progress")

        search_results = ticket_repository.get_all(search="Stampante")
        status_results = ticket_repository.get_all(status="in_progress")

        assert len(search_results) == 1
        assert search_results[0]["title"] == "Stampante guasta"

        assert len(status_results) == 1
        assert status_results[0]["id"] == ticket_id


def test_get_dashboard_stats(app):
    """Verifica il calcolo delle statistiche della dashboard."""

    with app.app_context():
        user_repository = UserRepository()
        ticket_repository = TicketRepository()

        user_id = user_repository.create(
            "statsuser",
            "stats@example.com",
            "test_hash",
        )

        ticket_repository.create("Ticket 1", "Descrizione 1", user_id)
        ticket_repository.create(
            "Ticket 2", "Descrizione 2", user_id, priority="urgent"
        )

        ticket_id = ticket_repository.create(
            "Ticket 3", "Descrizione 3", user_id, priority="high"
        )
        ticket_repository.update_status(ticket_id, "in_progress")

        stats = ticket_repository.get_dashboard_stats()

        assert stats["total"] == 3
        assert stats["open"] == 2
        assert stats["in_progress"] == 1
        assert stats["closed"] == 0
        assert stats["urgent"] == 1
        assert stats["high"] == 1
