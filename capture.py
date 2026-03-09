"""
capture.py — Takes a screenshot of the user's primary screen.
Saves to a temp file and returns the path.
"""

import os
import tempfile
from datetime import datetime

try:
    import mss
    import mss.tools
    MSS_AVAILABLE = True
except ImportError:
    MSS_AVAILABLE = False

try:
    from PIL import ImageGrab
    PIL_AVAILABLE = True
except ImportError:
    PIL_AVAILABLE = False


def take_screenshot() -> str | None:
    """
    Captures the full screen and saves it as a PNG.
    Returns the file path, or None if it fails.
    """
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_path = os.path.join(tempfile.gettempdir(), f"screenwise_{timestamp}.png")

    # Try mss first (fastest)
    if MSS_AVAILABLE:
        try:
            with mss.mss() as sct:
                monitor = sct.monitors[1]  # Primary monitor
                screenshot = sct.grab(monitor)
                mss.tools.to_png(screenshot.rgb, screenshot.size, output=output_path)
            print(f"[Capture] Screenshot saved to {output_path}")
            return output_path
        except Exception as e:
            print(f"[Capture] mss failed: {e}, trying PIL fallback...")

    # Fallback: PIL ImageGrab
    if PIL_AVAILABLE:
        try:
            img = ImageGrab.grab()
            img.save(output_path)
            print(f"[Capture] Screenshot saved to {output_path}")
            return output_path
        except Exception as e:
            print(f"[Capture] PIL failed: {e}")

    print("[Capture] ERROR: No screenshot library available. Run: pip install mss pillow")
    return None
