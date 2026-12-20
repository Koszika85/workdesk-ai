"""A főoldal és a felhasználói dashboard útvonalait tartalmazó modul."""

from flask import render_template
from flask_login import login_required, current_user
from app.decorators import role_required
from app.main import main_bp


@main_bp.route("/")
def index():
    """Megjeleníti a nyilvános kezdőoldalt."""

    return render_template("index.html")


@main_bp.route("/dashboard")
@login_required
def dashboard():
    """Megjeleníti a bejelentkezett felhasználó vezérlőpultját."""

    return render_template(
        "dashboard.html",
        user=current_user,
    )


@main_bp.route("/admin-test")
@role_required("administrator", "master_administrator")
def admin_test():
    """Ellenőrzi az adminisztrátori hozzáférést."""

    return "Adminisztrátori hozzáférés engedélyezve."
