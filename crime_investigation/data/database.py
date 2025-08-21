import sys
import os

# Ajouter le répertoire du projet au PYTHONPATH
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from typing import List

from crime_investigation.models.crime import Crime, CrimeType
from crime_investigation.models.evidence import Evidence, EvidenceType
from crime_investigation.models.suspect import Suspect



class CrimeDatabase:
    """Gestionnaire de base de données pour le système d'enquête"""

    def __init__(self):
        self._suspects: List[Suspect] = []
        self._crimes: List[Crime] = []
        self._evidences: List[Evidence] = []
        self._initialize_data()

    def _initialize_data(self):
        """Initialise les données par défaut"""
        # Suspects
        self._suspects = [
            Suspect("john", "001"),
            Suspect("mary", "002"),
            Suspect("alice", "003"),
            Suspect("bruno", "004"),
            Suspect("sophie", "005")
        ]

        # Crimes
        self._crimes = [
            Crime(CrimeType.ASSASSINAT, "Meurtre avec préméditation"),
            Crime(CrimeType.VOL, "Vol avec effraction"),
            Crime(CrimeType.ESCROQUERIE, "Fraude financière")
        ]

        # Preuves
        self._evidences = [
            # Mobiles
            Evidence(EvidenceType.MOTIVE, "john", "vol", "Problèmes financiers"),
            Evidence(EvidenceType.MOTIVE, "mary", "assassinat", "Conflit personnel"),
            Evidence(EvidenceType.MOTIVE, "alice", "escroquerie", "Besoin d'argent"),

            # Présence sur les lieux
            Evidence(EvidenceType.NEAR_SCENE, "john", "vol", "Vu près du magasin"),
            Evidence(EvidenceType.NEAR_SCENE, "mary", "assassinat", "Aperçue dans le quartier"),

            # Empreintes
            Evidence(EvidenceType.FINGERPRINT, "john", "vol", "Sur l'outil utilisé"),
            Evidence(EvidenceType.FINGERPRINT, "mary", "assassinat", "Sur l'arme du crime"),

            # Transactions bancaires
            Evidence(EvidenceType.BANK_TRANSACTION, "alice", "escroquerie", "Virements suspects"),
            Evidence(EvidenceType.BANK_TRANSACTION, "bruno", "escroquerie", "Comptes offshore"),

            # Fausse identité
            Evidence(EvidenceType.FAKE_IDENTITY, "sophie", "escroquerie", "Faux passeport trouvé")
        ]

    @property
    def suspects(self) -> List[Suspect]:
        """Retourne la liste des suspects"""
        return self._suspects.copy()

    @property
    def crimes(self) -> List[Crime]:
        """Retourne la liste des crimes"""
        return self._crimes.copy()

    @property
    def evidences(self) -> List[Evidence]:
        """Retourne la liste des preuves"""
        return self._evidences.copy()

    def get_evidences_for_suspect_crime(self, suspect_name: str, crime_type: str) -> List[Evidence]:
        """Retourne les preuves pour un suspect et un type de crime"""
        return [
            evidence for evidence in self._evidences
            if evidence.suspect_name.lower() == suspect_name.lower()
               and evidence.crime_type.lower() == crime_type.lower()
        ]

    def add_suspect(self, suspect: Suspect):
        """Ajoute un nouveau suspect"""
        if suspect not in self._suspects:
            self._suspects.append(suspect)

    def add_evidence(self, evidence: Evidence):
        """Ajoute une nouvelle preuve"""
        self._evidences.append(evidence)

    def remove_suspect(self, suspect_name: str):
        """Supprime un suspect et ses preuves"""
        self._suspects = [s for s in self._suspects if s.name != suspect_name.lower()]
        self._evidences = [e for e in self._evidences if e.suspect_name != suspect_name.lower()]
