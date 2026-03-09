"""
ScreenWise - AI Screen Assistant for non-tech users
Hotkey: Ctrl+Shift+E  |  Voice: say "Hey Wise, help me"
"""

import threading
import keyboard
from capture import take_screenshot
from vision import analyze_screen
from ui import show_response_popup
from tts import speak
from voice_trigger import start_voice_listener

def handle_trigger():
    """Called whenever hotkey or voice command fires."""
    print("[ScreenWise] Trigger detected — capturing screen...")
    
    image_path = take_screenshot()
    if not image_path:
        speak("Sorry, I couldn't capture your screen. Please try again.")
        return

    print("[ScreenWise] Analyzing screen with Moondream...")
    response = analyze_screen(image_path)

    print(f"[ScreenWise] Response: {response}")

    # Run popup and TTS in parallel so voice starts while text shows
    tts_thread = threading.Thread(target=speak, args=(response,), daemon=True)
    tts_thread.start()
    show_response_popup(response)  # Blocks until user closes popup


def on_hotkey():
    """Hotkey handler — run in background thread to not block listener."""
    t = threading.Thread(target=handle_trigger, daemon=True)
    t.start()


def main():
    print("=" * 50)
    print("  ScreenWise is running!")
    print("  Press Ctrl+Shift+E anytime for help")
    print("  Or say: 'Hey Wise, help me'")
    print("  Press Ctrl+C to quit")
    print("=" * 50)

    # Register global hotkey
    keyboard.add_hotkey("ctrl+shift+e", on_hotkey)

    # Start offline voice listener in background
    voice_thread = threading.Thread(
        target=start_voice_listener,
        args=(handle_trigger,),
        daemon=True
    )
    voice_thread.start()

    # Keep main thread alive
    keyboard.wait()


if __name__ == "__main__":
    main()
