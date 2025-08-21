from tkinter import ttk


class AppStyles:
    """Configuration des styles de l'application"""

    # Couleurs
    PRIMARY_COLOR = "#2c3e50"
    SECONDARY_COLOR = "#3498db"
    SUCCESS_COLOR = "#27ae60"
    WARNING_COLOR = "#e67e22"
    DANGER_COLOR = "#e74c3c"
    NEUTRAL_COLOR = "#95a5a6"
    BACKGROUND_COLOR = "#f0f0f0"
    WHITE = "#ffffff"

    # Polices
    TITLE_FONT = ("Arial", 16, "bold")
    HEADER_FONT = ("Arial", 12, "bold")
    NORMAL_FONT = ("Arial", 10)
    CODE_FONT = ("Courier", 10)

    @classmethod
    def configure_styles(cls):
        """Configure les styles TTK"""
        style = ttk.Style()
        style.theme_use('clam')

        # Style pour les boutons
        style.configure('Primary.TButton',
                        background=cls.SECONDARY_COLOR,
                        foreground=cls.WHITE)

        style.configure('Success.TButton',
                        background=cls.SUCCESS_COLOR,
                        foreground=cls.WHITE)

        style.configure('Warning.TButton',
                        background=cls.WARNING_COLOR,
                        foreground=cls.WHITE)