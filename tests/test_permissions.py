"""A hozzáférési jogosultságok tesztjei."""


def test_dashboard_requires_login(client):
    """Ellenőrzi, hogy a dashboard bejelentkezést igényel."""

    response = client.get("/dashboard")

    assert response.status_code == 302
    assert "/auth/login" in response.headers["Location"]


def test_member_cannot_access_admin_test(client):
    """Ellenőrzi, hogy a member nem férhet hozzá az adminisztrációhoz."""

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
