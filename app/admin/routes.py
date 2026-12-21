"""Modulo contenente le route di amministrazione."""

from flask import flash, redirect, render_template, request, url_for
from flask_login import current_user

from app.admin import admin_bp
from app.decorators import role_required
from app.repository import AuditLogRepository, UserRepository
from app.services.admin_service import AdminService


@admin_bp.route("/users")
@role_required("administrator", "master_administrator")
def users():
    """Mostra tutti gli utenti registrati."""

    user_repository = UserRepository()
    users_list = user_repository.get_all()

    return render_template(
        "admin/users.html",
        users=users_list,
    )


@admin_bp.route("/audit-logs")
@role_required("administrator", "master_administrator")
def audit_logs():
    """Mostra il registro delle operazioni amministrative."""

    audit_repository = AuditLogRepository()
    logs = audit_repository.get_all()

    return render_template(
        "admin/audit_logs.html",
        logs=logs,
    )


@admin_bp.route("/users/<int:user_id>/role", methods=["POST"])
@role_required("administrator", "master_administrator")
def update_user_role(user_id):
    """Modifica il ruolo di un utente."""

    new_role = request.form.get("role", "").strip()

    admin_service = AdminService()

    try:
        admin_service.update_user_role(
            current_user.id,
            current_user.role,
            user_id,
            new_role,
        )
        flash(
            "Il ruolo dell'utente è stato modificato con successo.",
            "success",
        )

    except ValueError as error:
        flash(str(error), "danger")

    return redirect(url_for("admin.users"))
