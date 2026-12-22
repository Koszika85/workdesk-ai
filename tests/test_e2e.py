"""Modulo per i test end-to-end del flusso dei ticket."""

from unittest.mock import patch

from werkzeug.security import generate_password_hash

from app.database import get_db
from app.repository import UserRepository


def test_complete_ticket_workflow(client, app):
    """Verifica il flusso completo di gestione di una segnalazione."""

    # 1. Creazione di un operatore nel database di test.
    with app.app_context():
        operator_id = UserRepository().create(
            username="operatore_test",
            email="operatore@example.com",
            password_hash=generate_password_hash("Operatore123!"),
            role="operator",
        )

    # 2. Registrazione di un nuovo utente con ruolo member.
    client.post(
        "/auth/register",
        data={
            "username": "utente_test",
            "email": "utente@example.com",
            "password": "Utente123!",
            "password_confirm": "Utente123!",
        },
    )

    # 3. Login dell'utente member.
    response = client.post(
        "/auth/login",
        data={
            "email": "utente@example.com",
            "password": "Utente123!",
        },
    )
    assert response.status_code == 302

    # 4. Creazione del ticket con risposta AI simulata.
    with patch(
        "app.services.ticket_service.AIService.analyze_ticket",
        return_value={
            "category": "network",
            "priority": "high",
            "reason": "Problema di rete.",
        },
    ):
        response = client.post(
            "/tickets/create",
            data={
                "title": "Connessione non disponibile",
                "description": "La rete aziendale non funziona.",
            },
        )

    assert response.status_code == 302

    # 5. Verifica della creazione del ticket e dell'assegnazione automatica.
    with app.app_context():
        db = get_db()
        ticket = db.execute(
            """
            SELECT id, created_by, assigned_to, status
            FROM tickets
            WHERE title = ?
            """,
            ("Connessione non disponibile",),
        ).fetchone()

        assert ticket is not None

        ticket_id = ticket["id"]

        assert ticket["assigned_to"] == operator_id
        assert ticket["status"] == "open"

    # 6. Verifica che il member possa visualizzare il proprio ticket.
    response = client.get(f"/tickets/{ticket_id}")
    assert response.status_code == 200

    # 7. Logout del member e login dell'operatore.
    response = client.post("/auth/logout")
    assert response.status_code == 302

    response = client.post(
        "/auth/login",
        data={
            "email": "operatore@example.com",
            "password": "Operatore123!",
        },
    )
    assert response.status_code == 302

    # 8. L'operatore modifica lo stato del ticket.
    response = client.post(
        f"/tickets/{ticket_id}/status",
        data={"status": "in_progress"},
    )
    assert response.status_code == 302

    # 9. Verifica dello stato finale e dello storico degli eventi.
    with app.app_context():
        db = get_db()

        ticket = db.execute(
            """
            SELECT status, assigned_to
            FROM tickets
            WHERE id = ?
            """,
            (ticket_id,),
        ).fetchone()

        assert ticket["status"] == "in_progress"
        assert ticket["assigned_to"] == operator_id

        events = db.execute(
            """
            SELECT event_type, user_id
            FROM ticket_events
            WHERE ticket_id = ?
            ORDER BY created_at ASC, id ASC
            """,
            (ticket_id,),
        ).fetchall()

        assert [event["event_type"] for event in events] == [
            "created",
            "assigned",
            "status_changed",
        ]

        assert events[1]["user_id"] == operator_id
        assert events[2]["user_id"] == operator_id
