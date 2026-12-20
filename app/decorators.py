"""A jogosultságok ellenőrzésére szolgáló dekorátorokat tartalmazó modul."""

from functools import wraps

from flask import abort
from flask_login import current_user, login_required


def role_required(*allowed_roles):
    """Ellenőrzi, hogy a felhasználó rendelkezik-e a szükséges szerepkörrel."""

    def decorator(function):
        """A jogosultság-ellenőrzést hozzákapcsolja az útvonalhoz."""

        @wraps(function)
        @login_required
        def wrapper(*args, **kwargs):
            """Ellenőrzi a szerepkört az útvonal végrehajtása előtt."""

            if current_user.role not in allowed_roles:
                abort(403)

            return function(*args, **kwargs)

        return wrapper

    return decorator
