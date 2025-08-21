from dataclasses import dataclass
from enum import Enum


class CrimeType(Enum):
    """Types de crimes disponibles"""
    ASSASSINAT = "assassinat"
    VOL = "vol"
    ESCROQUERIE = "escroquerie"


@dataclass
class Crime:
    """Modèle représentant un crime"""
    crime_type: CrimeType
    description: str = ""

    def __str__(self) -> str:
        return self.crime_type.value.title()

    def __repr__(self) -> str:
        return f"Crime(type={self.crime_type.value})"
