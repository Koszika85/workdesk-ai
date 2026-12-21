"""Modulo contenente le route per la registrazione e l'accesso."""

from flask import flash, redirect, render_template, request, url_for
from flask_login import login_required, login_user, logout_user

from app.auth import auth_bp
from app.services.auth_service import AuthService


@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    """Gestisce la registrazione di nuovi utenti."""

    if request.method == "POST":
        username = request.form.get("username", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        password_confirm = request.form.get("password_confirm", "")

        if not username or not email or not password:
            flash("Tutti i campi sono obbligatori.", "danger")

        elif password != password_confirm:
            flash("Le due password non corrispondono.", "danger")

        else:
            _, error = AuthService().register(
                username,
                email,
                password,
            )

            if error:
                flash(error, "danger")
            else:
                flash(
                    "Registrazione completata. Ora puoi accedere.",
                    "success",
                )
                return redirect(url_for("auth.login"))

    return render_template("auth/register.html")


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    """Gestisce l'accesso degli utenti."""

    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        user = AuthService().login(email, password)

        if user is None:
            flash(
                "Credenziali non valide oppure account non attivo.",
                "danger",
            )
        else:
            login_user(user)
            flash("Accesso effettuato con successo.", "success")
            return redirect(url_for("main.dashboard"))

    return render_template("auth/login.html")


@auth_bp.route("/logout", methods=["POST"])
@login_required
def logout():
    """Esegue la disconnessione dell'utente corrente."""

    logout_user()
    flash("Disconnessione effettuata con successo.", "success")

    return redirect(url_for("auth.login"))
