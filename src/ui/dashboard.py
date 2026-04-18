"""Dashboard screen UI."""

import tkinter as tk
from tkinter import ttk

from .styles import (
    BG, SURFACE, BORDER, PRIMARY_TEXT, SECONDARY_TEXT,
    ACCENT, ACCENT_HOVER, FONT, FONT_BOLD, FONT_LARGE, FONT_SMALL,
    PAD, PAD_SM, PAD_LG,
    DASHBOARD_WIDTH, DASHBOARD_HEIGHT,
    ENTRY_BG, ENTRY_FG, ENTRY_BORDER,
)


DUMMY_SESSIONS = [
    {
        "title": "Work Session 1",
        "app": "VS Code",
        "desc": "debugging auth middleware",
        "time": "9:00 AM - 10:30 AM · ~2 hours",
    },
    {
        "title": "Work Session 2",
        "app": "VS Code",
        "desc": "writing tests",
        "time": "10:45 AM - 12:00 PM · ~1 hour",
    },
]

DUMMY_QUERY_ANSWER = (
    "On Apr 15, you spent 2 hours debugging a token refresh issue "
    "in the auth middleware. You fixed it by adding a try-catch block "
    "around the refresh_token call and logging the error details to "
    "understand why the token was expiring early."
)


class DashboardWindow(tk.Toplevel):
    """Main dashboard with session list, query bar, and response."""

    def __init__(self, parent, manager):
        super().__init__(parent)
        self.manager = manager

        self.title("Keystroke Lifecycle")
        self.geometry(f"{DASHBOARD_WIDTH}x{DASHBOARD_HEIGHT}")
        self.configure(bg=BG)
        self.minsize(500, 400)
        self.center()

        self._tab = tk.StringVar(value="summary")
        self._query_text = ""
        self._response_visible = False

        self._build()

    def center(self):
        self.update_idletasks()
        w, h = self.winfo_width(), self.winfo_height()
        x = (self.winfo_screenwidth() // 2) - (w // 2)
        y = (self.winfo_screenheight() // 2) - (h // 2)
        self.geometry(f"+{x}+{y}")

    def _build(self):
        # Title bar
        title_bar = tk.Frame(self, bg=SURFACE, pady=PAD_SM)
        title_bar.pack(fill="x")
        title_bar.pack_propagate(False)

        title_label = tk.Label(
            title_bar,
            text="≡  Keystroke Lifecycle",
            font=FONT_BOLD,
            bg=SURFACE,
            fg=PRIMARY_TEXT,
        )
        title_label.pack(side="left", padx=PAD_SM)

        # Tab bar
        tab_frame = tk.Frame(self, bg=BG)
        tab_frame.pack(fill="x", padx=PAD, pady=(PAD_SM, 0))

        tabs = [
            ("Summary", "summary"),
            ("Recent", "recent"),
            ("Query", "query"),
        ]

        for text, val in tabs:
            btn = tk.Button(
                tab_frame,
                text=text,
                font=FONT_SMALL,
                bg=BG if self._tab.get() != val else ACCENT,
                fg=PRIMARY_TEXT,
                activebackground=ACCENT,
                activeforeground=PRIMARY_TEXT,
                relief="flat",
                cursor="hand2",
                command=lambda v=val: self._switch_tab(v),
            )
            btn.pack(side="left", padx=(0, PAD_SM))

        # Date header
        header_frame = tk.Frame(self, bg=BG)
        header_frame.pack(fill="x", padx=PAD, pady=(PAD, PAD_SM))

        tk.Label(
            header_frame,
            text="Today",
            font=FONT_LARGE,
            bg=BG,
            fg=PRIMARY_TEXT,
        ).pack(side="left")

        tk.Label(
            header_frame,
            text="Apr 18, 2026",
            font=FONT_SMALL,
            bg=BG,
            fg=SECONDARY_TEXT,
        ).pack(side="right")

        # Separator
        sep = tk.Frame(self, bg=BORDER, height=1)
        sep.pack(fill="x", padx=PAD)

        # Content area (scrollable)
        content = tk.Frame(self, bg=BG)
        content.pack(fill="both", expand=True, padx=PAD, pady=PAD_SM)

        self.canvas = tk.Canvas(content, bg=BG, highlightthickness=0, height=200)
        scrollbar = ttk.Scrollbar(content, orient="vertical", command=self.canvas.yview)
        self.scrollable = tk.Frame(self.canvas, bg=BG)

        self.scrollable.bind(
            "<Configure>",
            lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all")),
        )

        self.canvas.create_window((0, 0), window=self.scrollable, anchor="nw")
        self.canvas.configure(yscrollcommand=scrollbar.set)

        self.canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        self._render_sessions()

        # Query bar
        query_frame = tk.Frame(self, bg=SURFACE)
        query_frame.pack(fill="x", padx=PAD, pady=(0, PAD_SM))

        self.query_entry = tk.Entry(
            query_frame,
            font=FONT,
            bg=ENTRY_BG,
            fg=ENTRY_FG,
            insertbackground=PRIMARY_TEXT,
            relief="flat",
            bd=0,
        )
        self.query_entry.pack(fill="x", padx=PAD_SM, pady=PAD_SM)
        self.query_entry.bind("<Return>", lambda e: self._on_query())

        # Response area
        self.response_frame = tk.Frame(self, bg=SURFACE)
        self.response_frame.pack(fill="x", padx=PAD, pady=(0, PAD))
        self.response_frame.pack_forget()

    def _switch_tab(self, val):
        self._tab.set(val)

    def _render_sessions(self):
        # Clear
        for w in self.scrollable.winfo_children():
            w.destroy()

        for sess in DUMMY_SESSIONS:
            card = tk.Frame(
                self.scrollable,
                bg=SURFACE,
                relief="flat",
                bd=0,
            )
            card.pack(fill="x", pady=(0, PAD_SM))

            # Title
            tk.Label(
                card,
                text=sess["title"],
                font=FONT_BOLD,
                bg=SURFACE,
                fg=PRIMARY_TEXT,
                anchor="w",
            ).pack(anchor="w", padx=PAD_SM, pady=(PAD_SM, 0))

            # App + description
            tk.Label(
                card,
                text=f"{sess['app']} · {sess['desc']}",
                font=FONT_SMALL,
                bg=SURFACE,
                fg=SECONDARY_TEXT,
                anchor="w",
            ).pack(anchor="w", padx=PAD_SM, pady=(2, 0))

            # Time
            tk.Label(
                card,
                text=sess["time"],
                font=FONT_SMALL,
                bg=SURFACE,
                fg=SECONDARY_TEXT,
                anchor="w",
            ).pack(anchor="w", padx=PAD_SM, pady=(2, PAD_SM))

    def _on_query(self):
        query = self.query_entry.get().strip()
        if not query:
            return

        self.response_frame.pack_forget()
        self.response_frame = tk.Frame(self, bg=SURFACE)
        self.response_frame.pack(fill="x", padx=PAD, pady=(0, PAD))

        tk.Label(
            self.response_frame,
            text=DUMMY_QUERY_ANSWER,
            font=FONT_SMALL,
            bg=SURFACE,
            fg=PRIMARY_TEXT,
            wraplength=540,
            justify="left",
        ).pack(anchor="w", padx=PAD_SM, pady=PAD_SM)

        self.query_entry.delete(0, "end")