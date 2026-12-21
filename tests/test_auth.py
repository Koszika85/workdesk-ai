"""Test della registrazione e dell'accesso."""

from app.database import get_db


def test_register_creates_member_user(client, app):
    """Verifica che la registrazione crei un utente con il ruolo member."""

    response = client.post(
        "/auth/register",
        data={
            "username": "tesztuser",
            "email": "teszt@example.com",
            "password": "Teszt123!",
            "password_confirm": "Teszt123!",
        },
    )

    assert response.status_code == 302

    with app.app_context():
        db = get_db()

        user = db.execute(
            "SELECT * FROM users WHERE email = ?",
            ("teszt@example.com",),
        ).fetchone()

        assert user is not None
        assert user["role"] == "member"
        assert user["password_hash"] != "Teszt123!"


def test_login_with_correct_password(client):
    """Verifica che l'accesso venga eseguito correttamente."""

    client.post(
        "/auth/register",
        data={
            "username": "loginuser",
            "email": "login@example.com",
            "password": "Teszt123!",
            "password_confirm": "Teszt123!",
        },
    )

    response = client.post(
        "/auth/login",
        data={
            "email": "login@example.com",
            "password": "Teszt123!",
        },
    )

    assert response.status_code == 302
    assert response.headers["Location"].endswith("/dashboard")


def test_login_with_wrong_password(client):
    """Verifica che non sia possibile accedere con una password errata."""

    client.post(
        "/auth/register",
        data={
            "username": "wronguser",
            "email": "wrong@example.com",
            "password": "Teszt123!",
            "password_confirm": "Teszt123!",
        },
    )

    response = client.post(
        "/auth/login",
        data={
            "email": "wrong@example.com",
            "password": "HibasJelszo!",
        },
    )

    assert response.status_code == 200
    assert b"Credenziali non valide oppure account non attivo." in response.data
