# Frontend — v0.1 Implementation

## Goal

A **dummy frontend only.** No connections to anything. No backend calls. Pure UI/UX/prototype to establish the feel, vibe, and flow of the app before any backend exists.

Key requirements:
- Super fast, efficient (runs in background all the time)
- Compact, small, out of the way
- Windows system tray presence
- Flow: Sign in → Setup → Normal use (all dummy)

---

## Technical Approach

### Stack
- Python 3.10+
- `pystray` — cross-platform system tray (works on Windows)
- `Pillow` — image handling for tray icon
- `tkinter` — built-in, lightweight GUI (no heavy frameworks)

### Why tkinter?
- Built into Python (no install footprint)
- Lightweight — fast startup
- Sufficient for a prototype this simple
- Can replace later with Electron or native Windows UI

### Architecture

```
System Tray Icon (always running)
    ↓ right-click
Tray Menu: Open Dashboard / Quit
    ↓ "Open Dashboard"
Dashboard Window (tkinter)
    ↓ "Sign In" button
Login Screen (tkinter)
    ↓ "Sign In"
Setup Screen (tkinter)
    ↓ "Continue"
Main Dashboard (tkinter) — dummy data only
```

### System Tray

- App starts minimized to tray on Windows login (eventually)
- v0.1: Just a tray icon that opens the dashboard window
- Right-click menu: "Open Dashboard", "Quit"
- Single left-click: opens dashboard

### Windows

**Login Window** (~400x500px):
```
┌─────────────────────────────┐
│                             │
│        [App Logo]           │
│                             │
│    Keystroke Lifecycle      │
│                             │
│    Email: [____________]    │
│                             │
│    Password: [____________] │
│                             │
│    [====== Sign In ======]  │
│                             │
│    Forgot password?         │
└─────────────────────────────┘
```

**Setup Window** (~400x500px):
```
┌─────────────────────────────┐
│                             │
│       Welcome!              │
│                             │
│  Choose your LLM provider:   │
│                             │
│  ○ Local (Ollama)           │
│  ● MiniMax (Cloud)          │
│                             │
│  [API Key: ____________]   │
│                             │
│  [====== Continue ======]   │
└─────────────────────────────┘
```

**Main Dashboard** (~600x500px):
```
┌──────────────────────────────────────────────┐
│ ≡  Keystroke Lifecycle        [_][□][X]     │
├──────────────────────────────────────────────┤
│                                              │
│  Today                          Apr 18, 2026│
│  ─────────────────────────────────────────  │
│                                              │
│  [  Summary  ]  [ Recent ]  [  Query  ]      │
│                                              │
│  ┌────────────────────────────────────────┐ │
│  │ Work Session 1                         │ │
│  │ VS Code · debugging auth middleware   │ │
│  │ 9:00 AM - 10:30 AM · ~2 hours         │ │
│  └────────────────────────────────────────┘ │
│                                              │
│  ┌────────────────────────────────────────┐ │
│  │ Work Session 2                         │ │
│  │ VS Code · writing tests               │ │
│  │ 10:45 AM - 12:00 PM · ~1 hour          │ │
│  └────────────────────────────────────────┘ │
│                                              │
│  [       Query: how did I fix that bug?   ] │
│                                              │
│  ┌────────────────────────────────────────┐ │
│  │ On day 3, you debugged a token issue  │ │
│  │ in the auth middleware by adding...    │ │
│  └────────────────────────────────────────┘ │
└──────────────────────────────────────────────┘
```

### Visual Design

**Theme: Dark, minimal, power-tool aesthetic**
- Background: `#1a1a1a` (near-black)
- Surface: `#252525` (dark gray cards)
- Border: `#333333`
- Primary text: `#ffffff`
- Secondary text: `#888888`
- Accent: `#6366f1` (indigo, subtle)
- Font: System default (Segoe UI on Windows)

**Spacing:** Tight but not cramped. 8px base unit.

**Motion:** Minimal. Fade-in on window open. No bouncy animations.

### Interaction Design

- All buttons are **clickable but do nothing** (this is a dummy)
- Text fields are **focusable but don't submit** (just for show)
- The query bar **looks active** but returns dummy responses
- Window is **draggable**, **resizable** (with min size)
- Tray icon **always visible** when app running

### Dummy Responses

When clicking "Sign In" → just opens Setup window
When clicking "Continue" → just opens Dashboard
When typing in query bar and pressing Enter → shows hardcoded dummy response:
```
"On Apr 15, you spent 2 hours debugging a token refresh issue 
in the auth middleware. You fixed it by adding a try-catch block..."
```

---

## File Structure

```
frontend/
├── src/
│   ├── main.py             # Entry point — creates tray, starts app
│   ├── tray.py             # System tray logic
│   ├── window_manager.py   # Window open/close logic
│   ├── ui/
│   │   ├── __init__.py
│   │   ├── login.py        # Login screen
│   │   ├── setup.py        # Setup screen
│   │   └── dashboard.py     # Main dashboard
│   │   └── styles.py       # Theme/styles constants
│   └── assets/
│       ├── icon.png        # Tray icon (generated)
│       └── .gitkeep
├── requirements.txt
├── README.md
└── logs/                   # App logs (gitignored)
    └── .gitkeep
```

---

## Success Criteria

1. ✅ Runs as system tray app on Windows
2. ✅ Tray icon visible when running
3. ✅ Right-click tray menu: "Open Dashboard", "Quit"
4. ✅ Login screen appears on first open
5. ✅ Setup screen appears after "Sign In"
6. ✅ Dashboard appears after "Continue"
7. ✅ Window is small (~600x500px), minimal, dark theme
8. ✅ Feels fast (instant open, no lag)
9. ✅ Feels compact (not bloated, not corporate)

---

## Future (v0.2+)

- Connect to actual keystroke logger service
- Connect to actual database/query layer
- Real authentication flow
- System tray shows today's progress
- Background sync indicator
- Actual query returns real data

---

## Notes

- This is **100% dummy UI**. No backend connections. No API calls.
- The purpose is to get the *feel* right before building the real thing.
- tkinter is intentionally limited — if we need more, we'll replace it in v0.2.
- App should start in **under 1 second** on a normal machine.
- Memory footprint should be **under 50MB**.
