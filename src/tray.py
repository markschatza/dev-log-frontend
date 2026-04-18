"""System tray logic using pystray."""

import pystray
from PIL import Image, ImageDraw

from window_manager import WindowManager


def _create_icon():
    """Create a simple keyboard icon image in memory."""
    size = 64
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    # Draw a simple keyboard shape
    draw.rounded_rectangle([8, 20, 56, 44], radius=6, fill="#6366f1")
    # Key rows
    for y in [26, 34]:
        for x in [14, 22, 30, 38, 46]:
            draw.rectangle([x, y, x + 4, y + 4], fill="white")

    return img


def setup_tray(manager: WindowManager):
    """Create and run the system tray icon."""
    icon = _create_icon()

    menu = pystray.Menu(
        pystray.MenuItem("Open Dashboard", lambda _: _show_dashboard(manager)),
        pystray.MenuItem("Quit", lambda _: _quit(manager)),
    )

    tray = pystray.Icon(
        "Keystroke Lifecycle",
        icon,
        "Keystroke Lifecycle",
        menu,
    )

    # Left-click opens dashboard
    tray.on_click = lambda _: _show_dashboard(manager)

    return tray


def _show_dashboard(manager: WindowManager):
    manager.root.deiconify()
    manager.show_dashboard()


def _quit(manager: WindowManager):
    manager.quit()