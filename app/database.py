"""Az SQLite-adatbázis kapcsolatainak kezelését végző modul."""

import sqlite3

from flask import current_app, g


def get_db():
    """Visszaadja az aktuális kéréshez tartozó adatbázis-kapcsolatot."""

    if "db" not in g:
        g.db = sqlite3.connect(current_app.config["DATABASE"])
        g.db.row_factory = sqlite3.Row
        g.db.execute("PRAGMA foreign_keys = ON")

    return g.db


def close_db(error=None):
    """Lezárja az aktuális kéréshez tartozó adatbázis-kapcsolatot."""

    db = g.pop("db", None)

    if db is not None:
        db.close()


def init_db():
    """Létrehozza az adatbázis tábláit az SQL-séma alapján."""

    db = get_db()

    with current_app.open_resource("schema.sql") as schema_file:
        db.executescript(schema_file.read().decode("utf-8"))

    db.commit()


def init_app(app):
    """Regisztrálja az adatbázis-kapcsolat lezárását az alkalmazásban."""

    app.teardown_appcontext(close_db)
