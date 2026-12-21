"""Modulo per la gestione delle operazioni amministrative."""

from app.repository import AuditLogRepository, UserRepository


class AdminService:
    """Gestisce le modifiche dei ruoli degli utenti."""

    def __init__(self):
        """Inizializza il servizio di amministrazione."""

        self.user_repository = UserRepository()
        self.audit_log_repository = AuditLogRepository()

    def update_user_role(self, actor_id, actor_role, target_user_id, new_role):
        """Verifica, esegue e registra la modifica del ruolo di un utente."""

        target_user = self.user_repository.get_by_id(target_user_id)

        if target_user is None:
            raise ValueError("Utente non trovato.")

        if actor_id == target_user_id:
            raise ValueError("Non è possibile modificare il proprio ruolo.")

        if target_user["role"] == "master_administrator":
            raise ValueError(
                "Il ruolo del master administrator non può essere modificato."
            )

        if new_role not in ("member", "operator", "administrator"):
            raise ValueError("Ruolo di destinazione non valido.")

        if actor_role == "administrator":
            if target_user["role"] not in ("member", "operator"):
                raise ValueError("Non sei autorizzato a modificare questo ruolo.")

            if new_role not in ("member", "operator"):
                raise ValueError(
                    "L'administrator può modificare solo i ruoli member e operator."
                )

        elif actor_role == "master_administrator":
            if target_user["role"] not in ("member", "operator", "administrator"):
                raise ValueError("Questo utente non può essere modificato.")

        else:
            raise ValueError("Non sei autorizzato a eseguire questa operazione.")

        old_role = target_user["role"]

        self.user_repository.update_role(target_user_id, new_role)

        self.audit_log_repository.create(
            user_id=actor_id,
            action="user_role_updated",
            target_type="user",
            target_id=target_user_id,
            details=f"Ruolo modificato da {old_role} a {new_role}.",
        )

        return True
