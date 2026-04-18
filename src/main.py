"""Entry point — starts tray and app."""

import threading
import sys
import os

# Add src to path for imports
sys.path.insert(0, os.path.join(sys.path[0], "src"))

from window_manager import WindowManager
from tray import setup_tray


def main():
    wm = WindowManager()

    # Start tray in background thread (pystray runs its own event loop)
    tray_thread = threading.Thread(target=lambda: setup_tray(wm).run(), daemon=True)
    tray_thread.start()

    # Open login window
    wm.show_login()

    # Run tkinter mainloop on main thread
    wm.run()


if __name__ == "__main__":
    main()