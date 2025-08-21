"""
Système d'enquête criminelle - Point d'entrée principal
"""

import sys
import os

# Ajouter le répertoire du projet au PYTHONPATH
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from crime_investigation.data.database import CrimeDatabase
from crime_investigation.logic.investigation_engine import InvestigationEngine
from crime_investigation.gui.main_window import MainWindow


def main():
    """Point d'entrée principal de l'application"""
    try:
        # Initialisation des composants
        database = CrimeDatabase()
        engine = InvestigationEngine(database)

        # Lancement de l'interface graphique
        app = MainWindow(database, engine)
        app.run()

    except Exception as e:
        print(f"Erreur lors du lancement de l'application: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()