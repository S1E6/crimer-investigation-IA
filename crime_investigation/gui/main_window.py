import tkinter as tk
from tkinter import messagebox
from typing import TYPE_CHECKING

from .styles import AppStyles
from .widgets import CustomButton, SelectionFrame, ResultsFrame

if TYPE_CHECKING:
    from ..logic.investigation_engine import InvestigationEngine
    from ..data.database import CrimeDatabase


class MainWindow:
    """Fenêtre principale de l'application"""

    def __init__(self, database: 'CrimeDatabase', engine: 'InvestigationEngine'):
        self.database = database
        self.engine = engine

        self.root = tk.Tk()
        self._setup_window()
        self._create_widgets()

    def _setup_window(self):
        """Configure la fenêtre principale"""
        self.root.title("🔍 Système d'enquête criminelle")
        self.root.geometry("700x600")
        self.root.configure(bg=AppStyles.BACKGROUND_COLOR)

        # Configure les styles
        AppStyles.configure_styles()

    def _create_widgets(self):
        """Crée tous les widgets de l'interface"""
        # Titre
        self._create_title()

        # Frame principal
        main_frame = tk.Frame(self.root, bg=AppStyles.BACKGROUND_COLOR)
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)

        # Section sélection
        suspects = [str(s) for s in self.database.suspects]
        crimes = [str(c) for c in self.database.crimes]

        self.selection_frame = SelectionFrame(main_frame, suspects, crimes)
        self.selection_frame.pack(fill="x", pady=(0, 20))

        # Boutons
        self._create_buttons(main_frame)

        # Résultats
        self.results_frame = ResultsFrame(main_frame)
        self.results_frame.pack(fill="both", expand=True)

    def _create_title(self):
        """Crée le titre de l'application"""
        title_frame = tk.Frame(self.root, bg=AppStyles.PRIMARY_COLOR, height=80)
        title_frame.pack(fill="x")
        title_frame.pack_propagate(False)

        title_label = tk.Label(
            title_frame,
            text="🔍 SYSTÈME D'ENQUÊTE CRIMINELLE",
            font=AppStyles.TITLE_FONT,
            bg=AppStyles.PRIMARY_COLOR,
            fg=AppStyles.WHITE
        )
        title_label.pack(expand=True)

    def _create_buttons(self, parent):
        """Crée les boutons d'action"""
        button_frame = tk.Frame(parent, bg=AppStyles.BACKGROUND_COLOR)
        button_frame.pack(fill="x", pady=(0, 20))

        CustomButton(
            button_frame,
            text="🔍 ANALYSER",
            command=self._analyze_case,
            style_type="primary"
        ).pack(side="left", padx=(0, 10))

        CustomButton(
            button_frame,
            text="🗑️ EFFACER",
            command=self._clear_results,
            style_type="neutral"
        ).pack(side="left", padx=(0, 10))

        CustomButton(
            button_frame,
            text="📊 ANALYSER TOUS",
            command=self._analyze_all_cases,
            style_type="warning"
        ).pack(side="left")

    def _analyze_case(self):
        """Analyse un cas spécifique"""
        suspect, crime = self.selection_frame.get_selection()

        if not suspect or not crime:
            messagebox.showwarning("Attention", "Veuillez sélectionner un suspect et un type de crime.")
            return

        is_guilty = self.engine.is_guilty(suspect, crime)
        evidence = self.engine.get_evidence_summary(suspect, crime)

        result = f"{'=' * 50}\n"
        result += f"ANALYSE : {suspect.upper()} - {crime.upper()}\n"
        result += f"{'=' * 50}\n\n"

        if is_guilty:
            result += f"🔴 VERDICT : {suspect} est COUPABLE de {crime.lower()} !\n\n"
        else:
            result += f"🟢 VERDICT : {suspect} est NON COUPABLE de {crime.lower()}.\n\n"

        result += f"PREUVES DISPONIBLES :\n{evidence}\n\n"

        self.results_frame.set_text(result)

    def _analyze_all_cases(self):
        """Analyse tous les cas possibles"""
        results = self.engine.analyze_all_cases()

        result_text = f"{'=' * 50}\n"
        result_text += "ANALYSE COMPLÈTE - TOUS LES CAS\n"
        result_text += f"{'=' * 50}\n\n"

        result_text += "🔴 SUSPECTS COUPABLES :\n"
        result_text += "-" * 30 + "\n"

        if results['guilty']:
            for suspect, crime, _ in results['guilty']:
                evidence = self.engine.get_evidence_summary(suspect, crime)
                result_text += f"• {suspect.title()} - {crime.title()}\n"
                result_text += f"  Preuves :\n{evidence}\n\n"
        else:
            result_text += "Aucun suspect coupable trouvé.\n\n"

        result_text += "🟢 SUSPECTS NON COUPABLES :\n"
        result_text += "-" * 30 + "\n"
        for suspect, crime, _ in results['innocent']:
            result_text += f"• {suspect.title()} - {crime.title()}\n"

        total_cases = len(results['guilty']) + len(results['innocent'])
        result_text += f"\n{'=' * 50}\n"
        result_text += f"RÉSUMÉ : {len(results['guilty'])} cas de culpabilité sur {total_cases} cas analysés\n"

        self.results_frame.set_text(result_text)

    def _clear_results(self):
        """Efface les résultats et la sélection"""
        self.results_frame.clear_text()
        self.selection_frame.clear_selection()

    def run(self):
        """Lance l'application"""
        self.root.mainloop()