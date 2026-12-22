"""Modelli Pydantic per la validazione dei dati AI."""

from typing import Literal

from pydantic import BaseModel, Field


class AIAnalysisResult(BaseModel):
    """Definisce la struttura valida del risultato AI."""

    category: Literal[
        "hardware",
        "software",
        "network",
        "maintenance",
        "administration",
        "other",
    ]

    priority: Literal["low", "normal", "high", "urgent"]

    reason: str = Field(min_length=1)
