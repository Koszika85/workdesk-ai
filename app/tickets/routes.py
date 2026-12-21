"""Modulo contenente le route Flask per la gestione delle segnalazioni."""

from flask import abort, flash, redirect, render_template, request, url_for
from flask_login import current_user, login_required

from app.decorators import role_required
from app.repository import UserRepository
from app.services.ticket_service import TicketService
from app.tickets import tickets_bp


@tickets_bp.route("/create", methods=["GET", "POST"])
@login_required
def create_ticket():
    """Gestisce la creazione di una nuova segnalazione."""

    if request.method == "POST":
        title = request.form.get("title", "")
        description = request.form.get("description", "")

        try:
            TicketService().create_ticket(
                title=title,
                description=description,
                user_id=current_user.id,
                department_id=current_user.department_id,
            )

            flash("La segnalazione è stata creata con successo.", "success")
            return redirect(url_for("tickets.create_ticket"))

        except ValueError as error:
            flash(str(error), "danger")

    return render_template("tickets/create.html")


@tickets_bp.route("/")
@login_required
def ticket_list():
    """Mostra le segnalazioni dell'utente autenticato."""

    tickets = TicketService().get_user_tickets(current_user.id)

    return render_template(
        "tickets/list.html",
        tickets=tickets,
    )


@tickets_bp.route("/<int:ticket_id>")
@login_required
def ticket_detail(ticket_id):
    """Mostra i dettagli di una segnalazione dell'utente."""

    ticket, events = TicketService().get_ticket_details(
        ticket_id=ticket_id,
        user_id=current_user.id,
        user_role=current_user.role,
    )

    if ticket is None:
        abort(404)

    return render_template(
        "tickets/detail.html",
        ticket=ticket,
        events=events,
    )


@tickets_bp.route("/manage")
@role_required("operator", "administrator", "master_administrator")
def manage_tickets():
    """Mostra e filtra tutte le segnalazioni per gli operatori."""

    search = request.args.get("search", "").strip()
    status = request.args.get("status", "").strip()
    priority = request.args.get("priority", "").strip()
    creator_id = request.args.get("creator_id", "").strip()
    operator_id = request.args.get("operator_id", "").strip()
    date_from = request.args.get("date_from", "").strip()
    date_to = request.args.get("date_to", "").strip()

    user_repository = UserRepository()
    users = user_repository.get_all()
    operators = [
        user
        for user in users
        if user["role"] == "operator" and user["is_active"]
    ]

    tickets = TicketService().get_all_tickets(
        search=search,
        status=status,
        priority=priority,
        creator_id=creator_id,
        operator_id=operator_id,
        date_from=date_from,
        date_to=date_to,
    )

    return render_template(
        "tickets/manage.html",
        tickets=tickets,
        search=search,
        selected_status=status,
        selected_priority=priority,
        selected_creator=creator_id,
        selected_operator=operator_id,
        date_from=date_from,
        date_to=date_to,
        users=users,
        operators=operators,
    )


@tickets_bp.route("/<int:ticket_id>/status", methods=["POST"])
@role_required("operator", "administrator", "master_administrator")
def update_status(ticket_id):
    """Modifica lo stato di una segnalazione."""

    status = request.form.get("status")

    try:
        TicketService().update_ticket_status(
            ticket_id=ticket_id,
            status=status,
            user_id=current_user.id,
        )
        flash(
            "Lo stato della segnalazione è stato modificato con successo.",
            "success",
        )

    except ValueError as error:
        flash(str(error), "danger")

    return redirect(url_for("tickets.ticket_detail", ticket_id=ticket_id))
