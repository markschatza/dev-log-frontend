"""Login screen UI."""

import tkinter as tk
from tkinter import ttk

from .styles import (
    BG, SURFACE, BORDER, PRIMARY_TEXT, SECONDARY_TEXT,
    ACCENT, FONT, FONT_TITLE, FONT_SMALL,
    PAD, PAD_SM, PAD_LG,
    WIN_WIDTH, WIN_HEIGHT,
    ENTRY_BG, ENTRY_FG, ENTRY_BORDER,
    BTN_WIDTH, BTN_HEIGHT,
)


class LoginWindow(tk.Toplevel):
    """Login screen with email/password fields."""

    def __init__(self, parent, manager):
        super().__init__(parent)
        self.manager = manager

        self.title("Sign In")
        self.geometry(f"{WIN_WIDTH}x{WIN_HEIGHT}")
        self.configure(bg=BG)
        self.resizable(False, False)
        self.center()

        # Force on top
        self.attributes("-topmost", True)
        self.after_idle(self.attributes, "-topmost", False)

        self._build()

    def center(self):
        self.update_idletasks()
        w, h = self.winfo_width(), self.winfo_height()
        x = (self.winfo_screenwidth() // 2) - (w // 2)
        y = (self.winfo_screenheight() // 2) - (h // 2)
        self.geometry(f"+{x}+{y}")

    def _build(self):
        # Logo area
        logo_frame = tk.Frame(self, bg=BG, height=80)
        logo_frame.pack(fill="x", pady=(PAD_LG, PAD_SM))
        logo_frame.pack_propagate(False)

        logo_label = tk.Label(
            logo_frame,
            text="⌨",
            font=("Segoe UI", 36),
            bg=BG,
            fg=ACCENT,
        )
        logo_label.pack(pady=(PAD_SM, 0))

        # App title
        title = tk.Label(
            self,
            text="Keystroke Lifecycle",
            font=FONT_TITLE,
            bg=BG,
            fg=PRIMARY_TEXT,
        )
        title.pack(pady=(0, PAD_SM))

        subtitle = tk.Label(
            self,
            text="Track your coding journey",
            font=FONT_SMALL,
            bg=BG,
            fg=SECONDARY_TEXT,
        )
        subtitle.pack(pady=(0, PAD_LG))

        # Form
        form_frame = tk.Frame(self, bg=BG)
        form_frame.pack(fill="x", padx=PAD_LG)

        lbl_email = tk.Label(
            form_frame, text="Email", font=FONT, bg=BG, fg=PRIMARY_TEXT
        )
        lbl_email.pack(anchor="w", pady=(0, PAD_SM))

        self.email_entry = self._entry()
        self.email_entry.pack(fill="x", pady=(0, PAD_LG))

        lbl_pass = tk.Label(
            form_frame, text="Password", font=FONT, bg=BG, fg=PRIMARY_TEXT
        )
        lbl_pass.pack(anchor="w", pady=(0, PAD_SM))

        self.pass_entry = self._entry(show="●")
        self.pass_entry.pack(fill="x", pady=(0, PAD))

        # Sign in button
        btn = tk.Button(
            self,
            text="Sign In",
            font=FONT_BOLD,
            bg=ACCENT,
            fg=PRIMARY_TEXT,
            activebackground=ACCENT,
            activeforeground=PRIMARY_TEXT,
            relief="flat",
            cursor="hand2",
            command=self._on_signin,
            width=20,
            height=BTN_HEIGHT // 16,
        )
        btn.pack(pady=(PAD_SM, PAD_SM))

        # Forgot password link
        forgot = tk.Label(
            self,
            text="Forgot password?",
            font=FONT_SMALL,
            bg=BG,
            fg=SECONDARY_TEXT,
            cursor="hand2",
        )
        forgot.pack(pady=(0, PAD))

        # Bind Enter key
        self.bind("<Return>", lambda e: self._on_signin())

    def _entry(self, show=""):
        e = tk.Entry(
            self,
            font=FONT,
            bg=ENTRY_BG,
            fg=ENTRY_FG,
            insertbackground=PRIMARY_TEXT,
            relief="flat",
            bd=0,
            highlightthickness=1,
            highlightcolor=ENTRY_BORDER,
            highlightbackground=ENTRY_BORDER,
        )
        if show:
            e.config(show=show)
        return e

    def _on_signin(self):
        self.manager.show_setup()