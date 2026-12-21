"""Test per la registrazione delle operazioni amministrative."""

import pytest

from app.repository import AuditLogRepository, UserRepository
from app.services.admin_service import AdminService


def test_create_audit_log(app):
    """Verifica la creazione e il recupero di una voce del registro."""

    with app.app_context():
        user_repository = UserRepository()
        audit_repository = AuditLogRepository()

        user_id = user_repository.create(
            username="audit_admin",
            email="audit_admin@example.com",
            password_hash="test_hash",
            role="administrator",
        )

        audit_id = audit_repository.create(
            user_id=user_id,
            action="user_role_updated",
            target_type="user",
            target_id=25,
            details="Ruolo modificato da member a operator.",
        )

        logs = audit_repository.get_all()

        assert audit_id > 0
        assert len(logs) == 1
        assert logs[0]["user_id"] == user_id
        assert logs[0]["action"] == "user_role_updated"
        assert logs[0]["target_type"] == "user"
        assert logs[0]["target_id"] == 25
        assert logs[0]["details"] == "Ruolo modificato da member a operator."


def test_admin_service_logs_user_role_update(app):
    """Verifica che una modifica del ruolo venga registrata nel registro."""

    with app.app_context():
        user_repository = UserRepository()
        audit_repository = AuditLogRepository()

        actor_id = user_repository.create(
            username="admin_user",
            email="admin_user@example.com",
            password_hash="test_hash",
            role="administrator",
        )
        target_id = user_repository.create(
            username="target_user",
            email="target_user@example.com",
            password_hash="test_hash",
            role="member",
        )

        service = AdminService()

        result = service.update_user_role(
            actor_id=actor_id,
            actor_role="administrator",
            target_user_id=target_id,
            new_role="operator",
        )

        updated_user = user_repository.get_by_id(target_id)
        logs = audit_repository.get_all()

        assert result is True
        assert updated_user["role"] == "operator"
        assert len(logs) == 1
        assert logs[0]["user_id"] == actor_id
        assert logs[0]["action"] == "user_role_updated"
        assert logs[0]["target_type"] == "user"
        assert logs[0]["target_id"] == target_id
        assert logs[0]["details"] == "Ruolo modificato da member a operator."


def test_failed_role_update_is_not_logged(app):
    """Verifica che una modifica non autorizzata non venga registrata."""

    with app.app_context():
        user_repository = UserRepository()
        audit_repository = AuditLogRepository()

        actor_id = user_repository.create(
            username="admin_user",
            email="admin_user@example.com",
            password_hash="test_hash",
            role="administrator",
        )
        target_id = user_repository.create(
            username="protected_user",
            email="protected_user@example.com",
            password_hash="test_hash",
            role="administrator",
        )

        service = AdminService()

        with pytest.raises(ValueError):
            service.update_user_role(
                actor_id=actor_id,
                actor_role="administrator",
                target_user_id=target_id,
                new_role="operator",
            )

        assert audit_repository.get_all() == []
