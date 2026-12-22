"""Test delle route principali dell'applicazione."""

from unittest.mock import patch

from werkzeug.security import generate_password_hash

from app.database import get_db
from app.repository import TicketRepository, UserRepository


def create_user(app, username, role="member"):
    """Crea un utente di test con il ruolo indicato."""

    with app.app_context():
        return UserRepository().create(
            username=username,
            email=f"{username}@example.com",
            password_hash=generate_password_hash("Test123!"),
            role=role,
        )


def login(client, username):
    """Esegue l'accesso dell'utente di test."""

    response = client.post(
        "/auth/login",
        data={
            "email": f"{username}@example.com",
            "password": "Test123!",
        },
    )
    assert response.status_code == 302


def create_ticket(app, user_id, title="Ticket di prova"):
    """Crea una segnalazione direttamente nel database di test."""

    with app.app_context():
        return TicketRepository().create(
            title=title,
            description="Descrizione della segnalazione di test.",
            created_by=user_id,
        )


def test_public_homepage(client):
    """Verifica che la pagina iniziale sia accessibile senza login."""

    response = client.get("/")

    assert response.status_code == 200


def test_member_dashboard(client):
    """Verifica la dashboard di un utente normale."""

    create_user_for_login = "dashboard_member"
    # La registrazione pubblica crea un account con ruolo member.
    client.post(
        "/auth/register",
        data={
            "username": create_user_for_login,
            "email": f"{create_user_for_login}@example.com",
            "password": "Test123!",
            "password_confirm": "Test123!",
        },
    )
    login(client, create_user_for_login)

    response = client.get("/dashboard")

    assert response.status_code == 200


def test_operator_dashboard_shows_statistics(client, app):
    """Verifica che la dashboard operatore carichi le statistiche."""

    create_user(app, "dashboard_operator", "operator")
    login(client, "dashboard_operator")

    response = client.get("/dashboard")

    assert response.status_code == 200


def test_dashboard_report_is_downloaded_by_operator(client, app):
    """Verifica il download del report gestionale da parte di un operatore."""

    create_user(app, "report_operator", "operator")
    login(client, "report_operator")

    response = client.get("/dashboard/report")

    assert response.status_code == 200
    assert response.mimetype == "text/markdown"
    assert "attachment" in response.headers["Content-Disposition"]


def test_ai_ticket_report_success(client, app):
    """Verifica il download del report AI personale."""

    create_user(app, "ai_report_user")
    login(client, "ai_report_user")

    with patch(
        "app.services.ticket_service.TicketService.generate_user_ticket_report",
        return_value="# Report AI di prova",
    ):
        response = client.get("/dashboard/ai-report")

    assert response.status_code == 200
    assert response.mimetype == "text/markdown"
    assert b"Report AI di prova" in response.data


def test_ai_ticket_report_handles_generation_error(client, app):
    """Verifica il ritorno alla dashboard se il report AI non è disponibile."""

    create_user(app, "ai_report_error")
    login(client, "ai_report_error")

    with patch(
        "app.services.ticket_service.TicketService.generate_user_ticket_report",
        side_effect=ValueError("Report non disponibile."),
    ):
        response = client.get("/dashboard/ai-report")

    assert response.status_code == 302
    assert response.headers["Location"].endswith("/dashboard")


def test_admin_test_is_available_to_administrator(client, app):
    """Verifica l'accesso alla route di controllo amministrativo."""

    create_user(app, "route_admin", "administrator")
    login(client, "route_admin")

    response = client.get("/admin-test")

    assert response.status_code == 200
    assert b"Accesso amministrativo consentito" in response.data


def test_ticket_creation_page_and_validation_error(client, app):
    """Verifica la pagina di creazione e la gestione di un errore di validazione."""

    create_user(app, "ticket_creator")
    login(client, "ticket_creator")

    get_response = client.get("/tickets/create")
    assert get_response.status_code == 200

    with patch(
        "app.tickets.routes.TicketService.create_ticket",
        side_effect=ValueError("Titolo non valido."),
    ):
        post_response = client.post(
            "/tickets/create",
            data={"title": "", "description": "Descrizione"},
        )

    assert post_response.status_code == 200
    assert "Titolo non valido." in post_response.get_data(as_text=True)


def test_ticket_list_and_own_ticket_detail(client, app):
    """Verifica l'elenco personale e il dettaglio di una segnalazione."""

    user_id = create_user(app, "ticket_reader")
    ticket_id = create_ticket(app, user_id)
    login(client, "ticket_reader")

    list_response = client.get("/tickets/")
    detail_response = client.get(f"/tickets/{ticket_id}")

    assert list_response.status_code == 200
    assert detail_response.status_code == 200


def test_operator_can_open_filtered_ticket_management(client, app):
    """Verifica l'apertura della pagina di gestione con filtri."""

    create_user(app, "ticket_manager", "operator")
    login(client, "ticket_manager")

    response = client.get(
        "/tickets/manage",
        query_string={
            "search": "rete",
            "status": "open",
            "priority": "high",
            "creator_id": "",
            "operator_id": "",
            "date_from": "",
            "date_to": "",
        },
    )

    assert response.status_code == 200


def test_operator_can_update_ticket_status(client, app):
    """Verifica la modifica dello stato di una segnalazione."""

    creator_id = create_user(app, "status_creator")
    ticket_id = create_ticket(app, creator_id, "Ticket da aggiornare")
    create_user(app, "status_operator", "operator")
    login(client, "status_operator")

    response = client.post(
        f"/tickets/{ticket_id}/status",
        data={"status": "in_progress"},
    )

    assert response.status_code == 302
    with app.app_context():
        ticket = TicketRepository().get_by_id(ticket_id)
        assert ticket["status"] == "in_progress"


def test_operator_status_route_handles_invalid_status(client, app):
    """Verifica la gestione di uno stato non valido nella route."""

    creator_id = create_user(app, "invalid_status_creator")
    ticket_id = create_ticket(app, creator_id, "Ticket con stato non valido")
    create_user(app, "invalid_status_operator", "operator")
    login(client, "invalid_status_operator")

    response = client.post(
        f"/tickets/{ticket_id}/status",
        data={"status": "unknown"},
    )

    assert response.status_code == 302
    assert response.headers["Location"].endswith(f"/tickets/{ticket_id}")


def test_admin_users_page_and_role_update(client, app):
    """Verifica la pagina utenti e la modifica di un ruolo consentita."""

    create_user(app, "users_admin", "administrator")
    target_id = create_user(app, "role_target")
    login(client, "users_admin")

    page_response = client.get("/admin/users")
    update_response = client.post(
        f"/admin/users/{target_id}/role",
        data={"role": "operator"},
    )

    assert page_response.status_code == 200
    assert update_response.status_code == 302
    with app.app_context():
        target = UserRepository().get_by_id(target_id)
        assert target["role"] == "operator"


def test_admin_role_update_displays_validation_error(client, app):
    """Verifica che la route mostri un errore se il ruolo non è valido."""

    create_user(app, "role_error_admin", "administrator")
    target_id = create_user(app, "role_error_target")
    login(client, "role_error_admin")

    response = client.post(
        f"/admin/users/{target_id}/role",
        data={"role": "master_administrator"},
        follow_redirects=True,
    )

    assert response.status_code == 200
    assert "Ruolo di destinazione non valido." in response.get_data(as_text=True)
