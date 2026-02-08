"""
Script principal (main) de la aplicación de Gestión Movistar KOI.
"""

import tkinter as tk
from tkinter import ttk
from gui.tab_jugadores import PestanaJugadores
from gui.tab_staff import PestanaStaff
from gui.tab_informes import PestanaInformes  # <-- Importamos la nueva pestaña

class AplicacionKOI:
    """
    Clase principal que gestiona la ventana y las pestañas de la aplicación.
    """

    def __init__(self, root):
        self.root = root
        self.root.title("Gestión Movistar KOI - LEC")
        self.root.geometry("1100x750")
        self.root.minsize(800, 600)

        # Crear el sistema de pestañas (Notebook)
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(expand=True, fill='both', padx=10, pady=10)

        # --- PESTAÑA 1: JUGADORES ---
        self.frame_jugadores = ttk.Frame(self.notebook)
        self.notebook.add(self.frame_jugadores, text='  Roster (Jugadores)  ')
        self.app_jugadores = PestanaJugadores(self.frame_jugadores)

        # --- PESTAÑA 2: STAFF TÉCNICO ---
        self.frame_staff = ttk.Frame(self.notebook)
        self.notebook.add(self.frame_staff, text='  Staff Técnico  ')
        self.app_staff = PestanaStaff(self.frame_staff)

        # --- PESTAÑA 3: INFORMES (EXTRA 100%) ---
        self.frame_informes = ttk.Frame(self.notebook)
        self.notebook.add(self.frame_informes, text='  Informes y Gráficas  ')
        self.app_informes = PestanaInformes(self.frame_informes)

# --- BLOQUE PRINCIPAL ---
if __name__ == "__main__":
    root = tk.Tk()
    app = AplicacionKOI(root)
    root.mainloop()