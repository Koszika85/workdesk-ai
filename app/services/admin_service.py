"""Az adminisztrációs üzleti műveleteket kezelő modul."""

from app.repository import UserRepository


class AdminService:
    """A felhasználói szerepkörök módosítását kezeli."""

    def __init__(self):
        """Létrehozza az adminisztrációs szolgáltatást."""

        self.user_repository = UserRepository()

    def update_user_role(self, actor_id, actor_role, target_user_id, new_role):
        """Ellenőrzi és végrehajtja a szerepkör módosítását."""

        target_user = self.user_repository.get_by_id(target_user_id)

        if target_user is None:
            raise ValueError("A felhasználó nem található.")

        if actor_id == target_user_id:
            raise ValueError("Saját szerepkör nem módosítható.")

        if target_user["role"] == "master_administrator":
            raise ValueError("A master administrator szerepköre nem módosítható.")

        if new_role not in ("member", "operator", "administrator"):
            raise ValueError("Érvénytelen cél szerepkör.")

        if actor_role == "administrator":
            if target_user["role"] not in ("member", "operator"):
                raise ValueError("Nincs jogosultság ehhez a szerepkör-módosításhoz.")

            if new_role not in ("member", "operator"):
                raise ValueError(
                    "Az administrator csak member és operator szerepkört módosíthat."
                )

        elif actor_role == "master_administrator":
            if target_user["role"] not in ("member", "operator", "administrator"):
                raise ValueError("Ez a felhasználó nem módosítható.")

        else:
            raise ValueError("Nincs jogosultság a művelethez.")

        self.user_repository.update_role(target_user_id, new_role)

        return True
