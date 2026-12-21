"""Modulo per la gestione delle connessioni al database SQLite."""

import sqlite3

from flask import current_app, g


def get_db():
    """Restituisce la connessione al database associata alla richiesta corrente."""

    if "db" not in g:
        g.db = sqlite3.connect(current_app.config["DATABASE"])
        g.db.row_factory = sqlite3.Row
        g.db.execute("PRAGMA foreign_keys = ON")

    return g.db


def close_db(error=None):
    """Chiude la connessione al database associata alla richiesta corrente."""

    db = g.pop("db", None)

    if db is not None:
        db.close()


def init_db():
    """Crea le tabelle del database in base allo schema SQL."""

    db = get_db()

    with current_app.open_resource("schema.sql") as schema_file:
        db.executescript(schema_file.read().decode("utf-8"))

    db.commit()


def init_app(app):
    """Registra nell'applicazione la chiusura della connessione al database."""

    app.teardown_appcontext(close_db)
