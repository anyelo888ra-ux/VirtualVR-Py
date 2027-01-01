"""Minimal Tk debugger window (optional, standard-library UI)."""
import tkinter as tk
from tkinter import ttk

class DebugWindow:
    def __init__(self, app):
        self.app = app
        self.root = None
        self.status = None

    def open(self):
        self.root = tk.Tk()
        self.root.title("VirtualVR-Py Debugger")
        self.root.geometry("520x360")
        ttk.Label(self.root, text="VirtualVR-Py", font=("Segoe UI", 18, "bold")).pack(pady=12)
        self.status = tk.StringVar(value="Simulation running")
        ttk.Label(self.root, textvariable=self.status).pack()
        ttk.Label(self.root, text=f"Device profile: {self.app.simulator.device}").pack(pady=8)
        row = ttk.Frame(self.root); row.pack(pady=12)
        for label in ("A", "B", "X", "Y"):
            ttk.Button(row, text=label, command=lambda b=label: self._press(b)).pack(side="left", padx=4)
        ttk.Button(self.root, text="Stop simulation", command=self._stop).pack(pady=12)
        self.root.protocol("WM_DELETE_WINDOW", self.root.destroy)
        self.root.mainloop()

    def _press(self, button):
        self.app.emit_button(button)
        self.status.set(f"Button {button} activated")

    def _stop(self):
        self.app.stop()
        self.status.set("Simulation stopped")
