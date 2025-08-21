from dataclasses import dataclass
from enum import Enum
from typing import Tuple


class EvidenceType(Enum):
    """Types de preuves disponibles"""
    MOTIVE = "mobile"
    NEAR_SCENE = "près de la scène"
    FINGERPRINT = "empreintes"
    BANK_TRANSACTION = "transactions bancaires"
    FAKE_IDENTITY = "fausse identité"
    EYEWITNESS = "témoin oculaire"


@dataclass
class Evidence:
    """Modèle représentant une preuve"""
    evidence_type: EvidenceType
    suspect_name: str
    crime_type: str
    description: str = ""

    def __post_init__(self):
        self.suspect_name = self.suspect_name.lower()
        self.crime_type = self.crime_type.lower()

    def __str__(self) -> str:
        return f"• {self.evidence_type.value.title()}"

    def as_tuple(self) -> Tuple[str, str]:
        """Retourne un tuple (suspect, crime) pour compatibilité"""
        return (self.suspect_name, self.crime_type)