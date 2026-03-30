# ──────────────────────────────────────────────
#  ORQUESTADOR: main.py
#  Punto de arranque de la aplicación.
#  Solo instancia la ventana y lanza el loop.
# ──────────────────────────────────────────────

import tkinter as tk
from ui.app_tkinter import AppTkinter

if __name__ == "__main__":
    root = tk.Tk()
    app = AppTkinter(root)
    root.mainloop()
