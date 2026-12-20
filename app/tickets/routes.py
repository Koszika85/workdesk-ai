"""A jegykezelés Flask útvonalait tartalmazó modul."""

from flask import render_template, request, redirect, url_for, flash, abort
from flask_login import login_required, current_user

from app.tickets import tickets_bp
from app.services.ticket_service import TicketService
from app.decorators import role_required


@tickets_bp.route("/create", methods=["GET", "POST"])
@login_required
def create_ticket():
    """Kezeli az új jegy létrehozását."""

    if request.method == "POST":
        title = request.form.get("title", "")
        description = request.form.get("description", "")

        try:
            ticket_id = TicketService().create_ticket(
                title=title,
                description=description,
                user_id=current_user.id,
                department_id=current_user.department_id,
            )

            flash("A bejelentés sikeresen létrejött.", "success")
            return redirect(url_for("tickets.create_ticket"))

        except ValueError as error:
            flash(str(error), "danger")

    return render_template("tickets/create.html")


@tickets_bp.route("/")
@login_required
def ticket_list():
    """Megjeleníti a bejelentkezett felhasználó saját jegyeit."""

    tickets = TicketService().get_user_tickets(current_user.id)

    return render_template(
        "tickets/list.html",
        tickets=tickets,
    )


@tickets_bp.route("/<int:ticket_id>")
@login_required
def ticket_detail(ticket_id):
    """Megjeleníti a felhasználó saját bejelentésének részleteit."""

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
    """Megjeleníti és szűri az összes bejelentést az ügyintézőknek."""

    search = request.args.get("search", "").strip()
    status = request.args.get("status", "").strip()

    tickets = TicketService().get_all_tickets(
        search=search,
        status=status,
    )

    return render_template(
        "tickets/manage.html",
        tickets=tickets,
        search=search,
        selected_status=status,
    )


@tickets_bp.route("/<int:ticket_id>/status", methods=["POST"])
@role_required("operator", "administrator", "master_administrator")
def update_status(ticket_id):
    """Módosítja a bejelentés állapotát."""

    status = request.form.get("status")

    try:
        TicketService().update_ticket_status(
            ticket_id=ticket_id,
            status=status,
            user_id=current_user.id,
        )
        flash("A bejelentés állapota sikeresen módosult.", "success")

    except ValueError as error:
        flash(str(error), "danger")

    return redirect(url_for("tickets.ticket_detail", ticket_id=ticket_id))
