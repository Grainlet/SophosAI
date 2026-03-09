"""
ui.py — Response popup window.
Designed for elderly / non-tech users:
  - Very large, readable text
  - High contrast
  - Big obvious buttons
  - No confusing controls
"""

import tkinter as tk
from tkinter import font as tkfont
import threading


# ── Color scheme: high contrast, warm ─────────────────────────────────────
BG_COLOR        = "#1A1A2E"   # Dark navy background
CARD_COLOR      = "#16213E"   # Slightly lighter card
TEXT_COLOR      = "#E8F4F8"   # Near-white text
ACCENT_COLOR    = "#00B4D8"   # Bright cyan accent
CLOSE_BG        = "#0077B6"   # Close button
CLOSE_HOVER     = "#023E8A"   # Close button hover
ICON_COLOR      = "#00B4D8"   # Info icon color


def show_response_popup(text: str):
    """
    Display the AI response in a large, friendly popup window.
    Blocks until the user clicks Close (by design — ensures they read it).
    """
    root = tk.Tk()
    root.title("ScreenWise — Your Screen Helper")
    root.configure(bg=BG_COLOR)
    root.resizable(False, False)
    root.attributes("-topmost", True)   # Always on top

    # Center on screen
    window_w, window_h = 640, 400
    screen_w = root.winfo_screenwidth()
    screen_h = root.winfo_screenheight()
    x = (screen_w - window_w) // 2
    y = (screen_h - window_h) // 2
    root.geometry(f"{window_w}x{window_h}+{x}+{y}")

    # ── Header bar ─────────────────────────────────────────────────────────
    header = tk.Frame(root, bg=ACCENT_COLOR, height=6)
    header.pack(fill="x", side="top")

    # ── Icon + title row ───────────────────────────────────────────────────
    title_frame = tk.Frame(root, bg=BG_COLOR, pady=18)
    title_frame.pack(fill="x", padx=30)

    icon_label = tk.Label(
        title_frame,
        text="👁",
        font=tkfont.Font(size=24),
        bg=BG_COLOR,
        fg=ACCENT_COLOR
    )
    icon_label.pack(side="left", padx=(0, 12))

    title_label = tk.Label(
        title_frame,
        text="Here's what I see on your screen",
        font=tkfont.Font(family="Segoe UI", size=13, weight="bold"),
        bg=BG_COLOR,
        fg=ACCENT_COLOR
    )
    title_label.pack(side="left", anchor="w")

    # ── Divider ────────────────────────────────────────────────────────────
    divider = tk.Frame(root, bg=ACCENT_COLOR, height=1)
    divider.pack(fill="x", padx=30)

    # ── Main response text ─────────────────────────────────────────────────
    text_frame = tk.Frame(root, bg=BG_COLOR, pady=20)
    text_frame.pack(fill="both", expand=True, padx=30)

    response_label = tk.Label(
        text_frame,
        text=text,
        font=tkfont.Font(family="Segoe UI", size=14),
        bg=BG_COLOR,
        fg=TEXT_COLOR,
        wraplength=560,
        justify="left",
        anchor="nw"
    )
    response_label.pack(fill="both", expand=True)

    # ── Bottom buttons ─────────────────────────────────────────────────────
    btn_frame = tk.Frame(root, bg=BG_COLOR, pady=16)
    btn_frame.pack(fill="x", padx=30)

    def on_close():
        root.destroy()

    def on_read_again():
        """Import here to avoid circular import."""
        from tts import speak
        t = threading.Thread(target=speak, args=(text,), daemon=True)
        t.start()

    # "Read Again" button
    read_btn = tk.Button(
        btn_frame,
        text="🔊  Read Again",
        font=tkfont.Font(family="Segoe UI", size=12, weight="bold"),
        bg=CARD_COLOR,
        fg=TEXT_COLOR,
        activebackground=CLOSE_HOVER,
        activeforeground=TEXT_COLOR,
        relief="flat",
        padx=20,
        pady=10,
        cursor="hand2",
        command=on_read_again
    )
    read_btn.pack(side="left", padx=(0, 12))

    # "Close" button (primary)
    close_btn = tk.Button(
        btn_frame,
        text="✓  Got it, Close",
        font=tkfont.Font(family="Segoe UI", size=12, weight="bold"),
        bg=CLOSE_BG,
        fg="white",
        activebackground=CLOSE_HOVER,
        activeforeground="white",
        relief="flat",
        padx=20,
        pady=10,
        cursor="hand2",
        command=on_close
    )
    close_btn.pack(side="right")

    # Allow Enter and Escape to close
    root.bind("<Return>", lambda e: on_close())
    root.bind("<Escape>", lambda e: on_close())

    root.mainloop()


# ── Quick preview ──────────────────────────────────────────────────────────
if __name__ == "__main__":
    sample = (
        "Your screen is showing a web browser with what looks like an email inbox. "
        "You have several new emails waiting for you.\n\n"
        "Try clicking on any email in the list to open and read it."
    )
    show_response_popup(sample)
