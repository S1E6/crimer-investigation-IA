from dataclasses import dataclass
from typing import List


@dataclass
class Suspect:
    """Modèle représentant un suspect"""
    name: str
    id: str

    def __post_init__(self):
        self.name = self.name.lower()
        self.id = self.id.lower()

    def __str__(self) -> str:
        return self.name.title()

    def __repr__(self) -> str:
        return f"Suspect(name='{self.name}', id='{self.id}')"