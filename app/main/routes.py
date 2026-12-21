"""A főoldal és a felhasználói dashboard útvonalait tartalmazó modul."""

from flask import Response, render_template
from flask_login import current_user, login_required

from app.decorators import role_required
from app.main import main_bp
from app.services.ticket_service import TicketService


@main_bp.route("/")
def index():
    """Megjeleníti a nyilvános kezdőoldalt."""

    return render_template("index.html")


@main_bp.route("/dashboard")
@login_required
def dashboard():
    """Megjeleníti a bejelentkezett felhasználó vezérlőpultját."""

    stats = None

    if current_user.role in (
        "operator",
        "administrator",
        "master_administrator",
    ):
        from app.services.ticket_service import TicketService

        stats = TicketService().get_dashboard_stats()

    return render_template(
        "dashboard.html",
        user=current_user,
        stats=stats,
    )


@main_bp.route("/dashboard/report")
@role_required("operator", "administrator", "master_administrator")
def dashboard_report():
    """Markdown formátumú vezetői jelentést készít és tölt le."""

    stats = TicketService().get_dashboard_stats()

    report = f"""# WorkDesk AI – Vezetői jelentés

## Bejelentések összesítése

- Összes bejelentés: {stats["total"] or 0}
- Nyitott: {stats["open"] or 0}
- Folyamatban: {stats["in_progress"] or 0}
- Lezárt: {stats["closed"] or 0}

## Prioritások

- Sürgős: {stats["urgent"] or 0}
- Magas prioritású: {stats["high"] or 0}
"""

    return Response(
        report,
        mimetype="text/markdown",
        headers={"Content-Disposition": "attachment; filename=workdesk_jelentes.md"},
    )


@main_bp.route("/admin-test")
@role_required("administrator", "master_administrator")
def admin_test():
    """Ellenőrzi az adminisztrátori hozzáférést."""

    return "Adminisztrátori hozzáférés engedélyezve."
