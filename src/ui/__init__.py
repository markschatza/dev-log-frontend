"""UI module exports."""

from .login import LoginWindow
from .setup import SetupWindow
from .dashboard import DashboardWindow
from .styles import (
    BG, SURFACE, BORDER, PRIMARY_TEXT, SECONDARY_TEXT,
    ACCENT, FONT, FONT_BOLD, FONT_LARGE, FONT_TITLE,
    PAD, PAD_SM, PAD_LG,
    WIN_WIDTH, WIN_HEIGHT, DASHBOARD_WIDTH, DASHBOARD_HEIGHT,
)

__all__ = [
    "LoginWindow",
    "SetupWindow",
    "DashboardWindow",
    "BG", "SURFACE", "BORDER", "PRIMARY_TEXT", "SECONDARY_TEXT",
    "ACCENT", "FONT", "FONT_BOLD", "FONT_LARGE", "FONT_TITLE",
    "PAD", "PAD_SM", "PAD_LG",
    "WIN_WIDTH", "WIN_HEIGHT", "DASHBOARD_WIDTH", "DASHBOARD_HEIGHT",
]