"""Test per verificare la protezione CSRF."""

from app import create_app


def test_csrf_rejects_post_without_token(tmp_path):
    """Verifica che una richiesta POST senza token venga rifiutata."""

    class CSRFTestConfig:
        TESTING = True
        WTF_CSRF_ENABLED = True
        SECRET_KEY = "csrf-test-secret-key-at-least-32-characters"
        DATABASE = str(tmp_path / "csrf_test.db")

    app = create_app(CSRFTestConfig)
    client = app.test_client()

    response = client.post("/auth/login", data={})

    assert response.status_code == 400


def test_csrf_accepts_post_with_valid_token(tmp_path):
    """Verifica che una richiesta POST con token valido superi il controllo CSRF."""

    import re

    class CSRFTestConfig:
        TESTING = True
        WTF_CSRF_ENABLED = True
        SECRET_KEY = "csrf-test-secret-key-at-least-32-characters"
        DATABASE = str(tmp_path / "csrf_valid_test.db")

    app = create_app(CSRFTestConfig)
    client = app.test_client()

    response = client.get("/auth/login")
    assert response.status_code == 200

    html = response.get_data(as_text=True)
    match = re.search(
        r'name="csrf_token"\s+value="([^"]+)"',
        html,
    )
    assert match is not None

    csrf_token = match.group(1)

    response = client.post(
        "/auth/login",
        data={
            "csrf_token": csrf_token,
            "username": "utente_test",
            "password": "password_errata",
        },
    )

    assert response.status_code != 400
