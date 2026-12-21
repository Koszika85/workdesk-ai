"""Modulo contenente i decoratori per il controllo delle autorizzazioni."""

from functools import wraps

from flask import abort
from flask_login import current_user, login_required


def role_required(*allowed_roles):
    """Verifica che l'utente disponga del ruolo richiesto."""

    def decorator(function):
        """Applica il controllo delle autorizzazioni alla route."""

        @wraps(function)
        @login_required
        def wrapper(*args, **kwargs):
            """Verifica il ruolo prima di eseguire la route."""

            if current_user.role not in allowed_roles:
                abort(403)

            return function(*args, **kwargs)

        return wrapper

    return decorator
