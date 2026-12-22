"""Modulo per la creazione e l'inizializzazione dell'applicazione Flask."""

from dotenv import load_dotenv
from flask import Flask
from flask_login import LoginManager
from flask_wtf.csrf import CSRFProtect

from app import database
from app.admin import admin_bp
from app.admin import routes as admin_routes  # noqa: F401
from app.auth import auth_bp
from app.auth import routes as auth_routes  # noqa: F401
from app.config import Config
from app.main import main_bp
from app.main import routes as main_routes  # noqa: F401
from app.models import User
from app.repository import UserRepository
from app.tickets import routes as tickets_routes  # noqa: F401
from app.tickets import tickets_bp

load_dotenv()

login_manager = LoginManager()
csrf = CSRFProtect()


@login_manager.user_loader
def load_user(user_id):
    """Carica dal database l'utente identificato dall'ID."""

    user_data = UserRepository().get_by_id(user_id)

    if user_data is None:
        return None

    return User(
        id=user_data["id"],
        username=user_data["username"],
        email=user_data["email"],
        password_hash=user_data["password_hash"],
        role=user_data["role"],
        department_id=user_data["department_id"],
        is_active=bool(user_data["is_active"]),
    )


def create_app(config_class=Config):
    """Crea e configura l'applicazione Flask."""

    app = Flask(__name__)
    app.config.from_object(config_class)
    csrf.init_app(app)

    database.init_app(app)

    with app.app_context():
        database.init_db()

    login_manager.init_app(app)
    login_manager.login_view = "auth.login"

    app.register_blueprint(auth_bp, url_prefix="/auth")
    app.register_blueprint(main_bp)
    app.register_blueprint(tickets_bp, url_prefix="/tickets")
    app.register_blueprint(admin_bp, url_prefix="/admin")

    @app.after_request
    def add_security_headers(response):
        """Aggiunge intestazioni HTTP di sicurezza."""

        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["X-Frame-Options"] = "DENY"
        response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
        response.headers["Permissions-Policy"] = (
            "camera=(), microphone=(), geolocation=()"
        )

        return response

    return app
