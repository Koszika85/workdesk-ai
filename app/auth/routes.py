"""A regisztrációs és bejelentkezési útvonalakat tartalmazó modul."""

from flask import render_template, request, redirect, url_for, flash
from flask_login import login_user, logout_user, login_required

from app.auth import auth_bp
from app.services.auth_service import AuthService


@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    """Kezeli az új felhasználók regisztrációját."""

    if request.method == "POST":
        username = request.form.get("username", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        password_confirm = request.form.get("password_confirm", "")

        if not username or not email or not password:
            flash("Minden mező kitöltése kötelező.", "danger")

        elif password != password_confirm:
            flash("A két jelszó nem egyezik.", "danger")

        else:
            user_id, error = AuthService().register(
                username,
                email,
                password,
            )

            if error:
                flash(error, "danger")
            else:
                flash("Sikeres regisztráció. Most már bejelentkezhetsz.", "success")
                return redirect(url_for("auth.login"))

    return render_template("auth/register.html")


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    """Kezeli a felhasználók bejelentkezését."""

    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        user = AuthService().login(email, password)

        if user is None:
            flash("Hibás belépési adatok vagy inaktív fiók.", "danger")
        else:
            login_user(user)
            flash("Sikeres bejelentkezés.", "success")
            return redirect(url_for("main.dashboard"))

    return render_template("auth/login.html")


@auth_bp.route("/logout", methods=["POST"])
@login_required
def logout():
    """Kijelentkezteti az aktuális felhasználót."""

    logout_user()
    flash("Sikeresen kijelentkeztél.", "success")

    return redirect(url_for("auth.login"))
