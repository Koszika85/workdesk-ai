"""A regisztráció és bejelentkezés üzleti logikáját kezelő modul."""

from werkzeug.security import check_password_hash, generate_password_hash

from app.models import User
from app.repository import UserRepository


class AuthService:
    """A felhasználói regisztrációt és bejelentkezést kezeli."""

    def __init__(self):
        """Létrehozza a felhasználói repository kapcsolatát."""

        self.user_repository = UserRepository()

    def register(self, username, email, password):
        """Regisztrál egy új felhasználót member szerepkörrel."""

        if self.user_repository.get_by_username(username):
            return None, "Ez a felhasználónév már foglalt."

        if self.user_repository.get_by_email(email):
            return None, "Ez az e-mail-cím már regisztrálva van."

        password_hash = generate_password_hash(password)

        user_id = self.user_repository.create(
            username=username,
            email=email,
            password_hash=password_hash,
            role="member",
        )

        return user_id, None

    def login(self, email, password):
        """Ellenőrzi a belépési adatokat és visszaadja a felhasználót."""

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
