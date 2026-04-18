"""Setup screen UI."""

import tkinter as tk

from .styles import (
    BG, SURFACE, BORDER, PRIMARY_TEXT, SECONDARY_TEXT,
    ACCENT, FONT, FONT_TITLE, FONT_SMALL,
    PAD, PAD_SM, PAD_LG,
    WIN_WIDTH, WIN_HEIGHT,
    ENTRY_BG, ENTRY_FG, ENTRY_BORDER,
    BTN_WIDTH, BTN_HEIGHT,
)


class SetupWindow(tk.Toplevel):
    """Setup screen — choose LLM provider and enter API key."""

    def __init__(self, parent, manager):
        super().__init__(parent)
        self.manager = manager

        self.title("Setup")
        self.geometry(f"{WIN_WIDTH}x{WIN_HEIGHT}")
        self.configure(bg=BG)
        self.resizable(False, False)
        self.center()

        self._provider = tk.StringVar(value="minimax")

        self._build()

    def center(self):
        self.update_idletasks()
        w, h = self.winfo_width(), self.winfo_height()
        x = (self.winfo_screenwidth() // 2) - (w // 2)
        y = (self.winfo_screenheight() // 2) - (h // 2)
        self.geometry(f"+{x}+{y}")

    def _build(self):
        # Header
        header = tk.Label(
            self,
            text="Welcome!",
            font=FONT_TITLE,
            bg=BG,
            fg=PRIMARY_TEXT,
        )
        header.pack(pady=(PAD_LG, PAD_SM))

        subtitle = tk.Label(
            self,
            text="Configure your LLM provider",
            font=FONT_SMALL,
            bg=BG,
            fg=SECONDARY_TEXT,
        )
        subtitle.pack(pady=(0, PAD_LG))

        # Provider section
        section = tk.Label(
            self,
            text="Choose your LLM provider:",
            font=FONT,
            bg=BG,
            fg=PRIMARY_TEXT,
        )
        section.pack(anchor="w", padx=PAD_LG, pady=(0, PAD_SM))

        # Radio buttons
        options = [
            ("Local (Ollama)", "ollama"),
            ("MiniMax (Cloud)", "minimax"),
        ]

        for text, val in options:
            rb = tk.Radiobutton(
                self,
                text=text,
                font=FONT,
                bg=BG,
                fg=PRIMARY_TEXT,
                selectcolor=BG,
                activebackground=BG,
                variable=self._provider,
                value=val,
                cursor="hand2",
            )
            rb.pack(anchor="w", padx=PAD_LG, pady=2)

        # API Key section
        lbl_key = tk.Label(
            self,
            text="API Key:",
            font=FONT,
            bg=BG,
            fg=PRIMARY_TEXT,
        )
        lbl_key.pack(anchor="w", padx=PAD_LG, pady=(PAD_LG, PAD_SM))

        self.key_entry = tk.Entry(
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
        self.key_entry.pack(fill="x", padx=PAD_LG, pady=(0, PAD))

        # Continue button
        btn = tk.Button(
            self,
            text="Continue",
            font=FONT_BOLD,
            bg=ACCENT,
            fg=PRIMARY_TEXT,
            activebackground=ACCENT,
            activeforeground=PRIMARY_TEXT,
            relief="flat",
            cursor="hand2",
            command=self._on_continue,
            width=20,
            height=BTN_HEIGHT // 16,
        )
        btn.pack(pady=(PAD_SM, PAD))

        self.bind("<Return>", lambda e: self._on_continue())

    def _on_continue(self):
        self.manager.show_dashboard()