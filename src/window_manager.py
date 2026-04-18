"""Window manager — handles open/close transitions between screens."""

import tkinter as tk
from typing import Optional

from .ui.login import LoginWindow
from .ui.setup import SetupWindow
from .ui.dashboard import DashboardWindow


class WindowManager:
    """Manages window transitions: login -> setup -> dashboard."""

    def __init__(self):
        self.root = tk.Tk()
        self.root.withdraw()  # Hide root until needed
        self.root.title("Keystroke Lifecycle")
        self.root.configure(bg="#1a1a1a")
        self.root.protocol("WM_DELETE_WINDOW", self.hide)

        self.current: Optional[tk.Toplevel] = None
        self._dashboard: Optional[DashboardWindow] = None

    def show_login(self):
        self._close_current()
        win = LoginWindow(self.root, self)
        self.current = win

    def show_setup(self):
        self._close_current()
        win = SetupWindow(self.root, self)
        self.current = win

    def show_dashboard(self):
        self._close_current()
        # Keep root hidden after dashboard closes
        self._dashboard = DashboardWindow(self.root, self)
        self.current = self._dashboard

    def _close_current(self):
        if self.current is not None:
            try:
                self.current.destroy()
            except Exception:
                pass
            self.current = None

    def hide(self):
        """Hide window on close button — keep running in tray."""
        if self.current is not None:
            try:
                self.current.withdraw()
            except Exception:
                pass
        self.root.withdraw()

    def quit(self):
        """Full quit — called from tray menu."""
        self.root.quit()

    def run(self):
        self.root.mainloop()