"""Modulo contenente le route della pagina principale e della dashboard."""

from flask import Response, flash, redirect, render_template, url_for
from flask_login import current_user, login_required
from openai import OpenAIError

from app.decorators import role_required
from app.main import main_bp
from app.services.ticket_service import TicketService


@main_bp.route("/")
def index():
    """Mostra la pagina iniziale pubblica."""

    return render_template("index.html")


@main_bp.route("/dashboard")
@login_required
def dashboard():
    """Mostra la dashboard dell'utente autenticato."""

    stats = None

    if current_user.role in (
        "operator",
        "administrator",
        "master_administrator",
    ):
        stats = TicketService().get_dashboard_stats()

    return render_template(
        "dashboard.html",
        user=current_user,
        stats=stats,
    )


@main_bp.route("/dashboard/report")
@role_required("operator", "administrator", "master_administrator")
def dashboard_report():
    """Genera e scarica un report gestionale in formato Markdown."""

    stats = TicketService().get_dashboard_stats()

    report = f"""# WorkDesk AI – Report gestionale

## Riepilogo delle segnalazioni

- Segnalazioni totali: {stats["total"] or 0}
- Aperte: {stats["open"] or 0}
- In lavorazione: {stats["in_progress"] or 0}
- Chiuse: {stats["closed"] or 0}

## Priorità

- Urgenti: {stats["urgent"] or 0}
- Alta priorità: {stats["high"] or 0}
"""

    return Response(
        report,
        mimetype="text/markdown",
        headers={"Content-Disposition": "attachment; filename=workdesk_report.md"},
    )


@main_bp.route("/dashboard/ai-report")
@login_required
def ai_ticket_report():
    """Genera e scarica un report AI delle segnalazioni personali."""

    try:
        report = TicketService().generate_user_ticket_report(current_user.id)

    except (OpenAIError, ValueError):
        flash("Impossibile generare il report AI.", "danger")
        return redirect(url_for("main.dashboard"))

    return Response(
        report,
        mimetype="text/markdown",
        headers={"Content-Disposition": "attachment; filename=ai_ticket_report.md"},
    )


@main_bp.route("/admin-test")
@role_required("administrator", "master_administrator")
def admin_test():
    """Verifica l'accesso amministrativo."""

    return "Accesso amministrativo consentito."
