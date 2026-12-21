"""Test delle autorizzazioni di accesso."""


def test_dashboard_requires_login(client):
    """Verifica che la dashboard richieda l'autenticazione."""

    response = client.get("/dashboard")

    assert response.status_code == 302
    assert "/auth/login" in response.headers["Location"]


def test_member_cannot_access_admin_test(client):
    """Verifica che un utente con ruolo member non possa accedere alle funzioni di amministrazione."""

    client.post(
        "/auth/register",
        data={
            "username": "memberuser",
            "email": "member@example.com",
            "password": "Teszt123!",
            "password_confirm": "Teszt123!",
        },
    )

    client.post(
        "/auth/login",
        data={
            "email": "member@example.com",
            "password": "Teszt123!",
        },
    )

    response = client.get("/admin-test")

    assert response.status_code == 403
