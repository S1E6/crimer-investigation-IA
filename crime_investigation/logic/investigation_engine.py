from typing import Dict, List, Tuple
from ..data.database import CrimeDatabase
from ..models.evidence import EvidenceType
from ..models.crime import CrimeType


class InvestigationEngine:
    """Moteur logique pour l'analyse des enquêtes criminelles"""

    def __init__(self, database: CrimeDatabase):
        self.database = database

        # Règles de culpabilité par type de crime
        self.guilt_rules = {
            CrimeType.ASSASSINAT.value: self._is_guilty_murder,
            CrimeType.VOL.value: self._is_guilty_theft,
            CrimeType.ESCROQUERIE.value: self._is_guilty_fraud
        }

    def is_guilty(self, suspect_name: str, crime_type: str) -> bool:
        """Détermine si un suspect est coupable d'un crime"""
        crime_type = crime_type.lower()

        if crime_type in self.guilt_rules:
            return self.guilt_rules[crime_type](suspect_name, crime_type)

        return False

    def _is_guilty_murder(self, suspect_name: str, crime_type: str) -> bool:
        """Règle pour l'assassinat: mobile + présence + (empreintes OU témoin)"""
        evidences = self.database.get_evidences_for_suspect_crime(suspect_name, crime_type)
        evidence_types = {e.evidence_type for e in evidences}

        has_motive = EvidenceType.MOTIVE in evidence_types
        near_scene = EvidenceType.NEAR_SCENE in evidence_types
        has_physical = (EvidenceType.FINGERPRINT in evidence_types or
                        EvidenceType.EYEWITNESS in evidence_types)

        return has_motive and near_scene and has_physical

    def _is_guilty_theft(self, suspect_name: str, crime_type: str) -> bool:
        """Règle pour le vol: mobile + présence + empreintes"""
        evidences = self.database.get_evidences_for_suspect_crime(suspect_name, crime_type)
        evidence_types = {e.evidence_type for e in evidences}

        required_evidence = {
            EvidenceType.MOTIVE,
            EvidenceType.NEAR_SCENE,
            EvidenceType.FINGERPRINT
        }

        return required_evidence.issubset(evidence_types)

    def _is_guilty_fraud(self, suspect_name: str, crime_type: str) -> bool:
        """Règle pour l'escroquerie: mobile OU transactions OU fausse identité"""
        evidences = self.database.get_evidences_for_suspect_crime(suspect_name, crime_type)
        evidence_types = {e.evidence_type for e in evidences}

        fraud_evidence = {
            EvidenceType.MOTIVE,
            EvidenceType.BANK_TRANSACTION,
            EvidenceType.FAKE_IDENTITY
        }

        return len(fraud_evidence.intersection(evidence_types)) > 0

    def analyze_all_cases(self) -> Dict[str, List[Tuple[str, str, bool]]]:
        """Analyse tous les cas possibles"""
        results = {
            'guilty': [],
            'innocent': []
        }

        for suspect in self.database.suspects:
            for crime in self.database.crimes:
                is_guilty = self.is_guilty(suspect.name, crime.crime_type.value)

                case = (suspect.name, crime.crime_type.value, is_guilty)

                if is_guilty:
                    results['guilty'].append(case)
                else:
                    results['innocent'].append(case)

        return results

    def get_evidence_summary(self, suspect_name: str, crime_type: str) -> str:
        """Retourne un résumé des preuves pour un suspect et un crime"""
        evidences = self.database.get_evidences_for_suspect_crime(suspect_name, crime_type)

        if not evidences:
            return "Aucune preuve trouvée"

        return "\n".join(str(evidence) for evidence in evidences)
