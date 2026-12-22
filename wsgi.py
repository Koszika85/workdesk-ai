"""Punto di ingresso WSGI per il server di produzione."""

from app import create_app

app = create_app()
