"""Funzioni per la pulizia dei testi inviati all'AI."""

import re
import unicodedata


def clean_ai_text(value, max_length=5000):
    """Pulisce e limita il testo prima dell'invio all'AI."""

    if not isinstance(value, str):
        return ""

    cleaned = unicodedata.normalize("NFKC", value)

    cleaned = "".join(
        character
        for character in cleaned
        if unicodedata.category(character) != "Cc" or character in "\n\t\r"
    )

    cleaned = cleaned.replace("\r\n", "\n").replace("\r", "\n")
    cleaned = re.sub(r"[ \t]+", " ", cleaned)
    cleaned = re.sub(r"\n{3,}", "\n\n", cleaned)
    cleaned = cleaned.strip()

    return cleaned[:max_length]
