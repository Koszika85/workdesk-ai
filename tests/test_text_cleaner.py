"""Test per le funzioni di pulizia del testo."""

from app.utils.text_cleaner import clean_ai_text


def test_clean_ai_text_removes_extra_spaces():
    """Verifica la rimozione degli spazi superflui."""

    result = clean_ai_text("  Problema    hardware   urgente  ")

    assert result == "Problema hardware urgente"


def test_clean_ai_text_normalizes_newlines():
    """Verifica la normalizzazione delle righe vuote."""

    result = clean_ai_text("Prima riga\r\n\r\n\r\nSeconda riga")

    assert result == "Prima riga\n\nSeconda riga"


def test_clean_ai_text_removes_control_characters():
    """Verifica la rimozione dei caratteri di controllo."""

    result = clean_ai_text("Problema\x00hardware\x07")

    assert result == "Problemahardware"


def test_clean_ai_text_limits_length():
    """Verifica il limite massimo di caratteri."""

    result = clean_ai_text("A" * 100, max_length=20)

    assert len(result) == 20


def test_clean_ai_text_handles_non_string_values():
    """Verifica la gestione dei valori non testuali."""

    assert clean_ai_text(None) == ""
    assert clean_ai_text(123) == ""


def test_clean_ai_text_preserves_accents():
    """Verifica la conservazione dei caratteri accentati."""

    result = clean_ai_text("Segnalazione: problema di connessione è urgente.")

    assert result == "Segnalazione: problema di connessione è urgente."
