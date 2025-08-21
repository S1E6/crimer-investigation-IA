import tkinter as tk
from tkinter import ttk
from typing import Callable, List
from .styles import AppStyles


class CustomButton(tk.Button):
    """Bouton personnalisé avec style"""

    def __init__(self, parent, text: str, command: Callable, style_type: str = "primary", **kwargs):
        colors = {
            "primary": AppStyles.SECONDARY_COLOR,
            "success": AppStyles.SUCCESS_COLOR,
            "warning": AppStyles.WARNING_COLOR,
            "danger": AppStyles.DANGER_COLOR,
            "neutral": AppStyles.NEUTRAL_COLOR
        }

        super().__init__(
            parent,
            text=text,
            command=command,
            font=AppStyles.HEADER_FONT,
            bg=colors.get(style_type, AppStyles.SECONDARY_COLOR),
            fg=AppStyles.WHITE,
            relief="raised",
            borderwidth=2,
            cursor="hand2",
            **kwargs
        )


class SelectionFrame(tk.LabelFrame):
    """Frame pour la sélection de suspects et crimes"""

    def __init__(self, parent, suspects: List[str], crimes: List[str]):
        super().__init__(
            parent,
            text="Sélection",
            font=AppStyles.HEADER_FONT,
            bg=AppStyles.BACKGROUND_COLOR,
            relief="groove",
            borderwidth=2
        )

        self.suspect_var = tk.StringVar()
        self.crime_var = tk.StringVar()

        self._create_widgets(suspects, crimes)

    def _create_widgets(self, suspects: List[str], crimes: List[str]):
        """Crée les widgets de sélection"""
        # Suspect
        suspect_frame = tk.Frame(self, bg=AppStyles.BACKGROUND_COLOR)
        suspect_frame.pack(fill="x", padx=10, pady=10)

        tk.Label(
            suspect_frame,
            text="Suspect :",
            font=AppStyles.NORMAL_FONT + ("bold",),
            bg=AppStyles.BACKGROUND_COLOR
        ).pack(side="left")

        self.suspect_combo = ttk.Combobox(
            suspect_frame,
            textvariable=self.suspect_var,
            values=suspects,
            state="readonly",
            width=20
        )
        self.suspect_combo.pack(side="left", padx=(10, 0))

        # Crime
        crime_frame = tk.Frame(self, bg=AppStyles.BACKGROUND_COLOR)
        crime_frame.pack(fill="x", padx=10, pady=(0, 10))

        tk.Label(
            crime_frame,
            text="Crime :",
            font=AppStyles.NORMAL_FONT + ("bold",),
            bg=AppStyles.BACKGROUND_COLOR
        ).pack(side="left")

        self.crime_combo = ttk.Combobox(
            crime_frame,
            textvariable=self.crime_var,
            values=crimes,
            state="readonly",
            width=20
        )
        self.crime_combo.pack(side="left", padx=(10, 0))

    def get_selection(self) -> tuple:
        """Retourne la sélection actuelle"""
        return self.suspect_var.get(), self.crime_var.get()

    def clear_selection(self):
        """Remet à zéro la sélection"""
        self.suspect_var.set("")
        self.crime_var.set("")


class ResultsFrame(tk.LabelFrame):
    """Frame pour l'affichage des résultats"""

    def __init__(self, parent):
        super().__init__(
            parent,
            text="Résultats de l'enquête",
            font=AppStyles.HEADER_FONT,
            bg=AppStyles.BACKGROUND_COLOR,
            relief="groove",
            borderwidth=2
        )

        self._create_widgets()

    def _create_widgets(self):
        """Crée les widgets d'affichage"""
        text_frame = tk.Frame(self, bg=AppStyles.BACKGROUND_COLOR)
        text_frame.pack(fill="both", expand=True, padx=10, pady=10)

        self.text_widget = tk.Text(
            text_frame,
            font=AppStyles.CODE_FONT,
            bg=AppStyles.WHITE,
            relief="sunken",
            borderwidth=2,
            wrap="word"
        )

        scrollbar = tk.Scrollbar(text_frame, orient="vertical", command=self.text_widget.yview)
        self.text_widget.configure(yscrollcommand=scrollbar.set)

        self.text_widget.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

    def set_text(self, text: str):
        """Définit le texte à afficher"""
        self.text_widget.delete(1.0, tk.END)
        self.text_widget.insert(tk.END, text)

    def clear_text(self):
        """Efface le texte"""
        self.text_widget.delete(1.0, tk.END)