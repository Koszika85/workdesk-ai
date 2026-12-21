"""Modulo per la gestione della logica di registrazione e accesso."""

from werkzeug.security import check_password_hash, generate_password_hash

from app.models import User
from app.repository import UserRepository


class AuthService:
    """Gestisce la registrazione e l'accesso degli utenti."""

    def __init__(self):
        """Inizializza il repository degli utenti."""

        self.user_repository = UserRepository()

    def register(self, username, email, password):
        """Registra un nuovo utente con il ruolo member."""

        if self.user_repository.get_by_username(username):
            return None, "Questo nome utente è già in uso."

        if self.user_repository.get_by_email(email):
            return None, "Questo indirizzo e-mail è già registrato."

        password_hash = generate_password_hash(password)

        user_id = self.user_repository.create(
            username=username,
            email=email,
            password_hash=password_hash,
            role="member",
        )

        return user_id, None

    def login(self, email, password):
        """Verifica le credenziali e restituisce l'utente."""

        user_data = self.user_repository.get_by_email(email)

        if user_data is None:
            return None

        if not check_password_hash(user_data["password_hash"], password):
            return None

        if not user_data["is_active"]:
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
