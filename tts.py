"""
tts.py — Text-to-speech using pyttsx3 (100% offline, uses Windows SAPI voices).
"""

import pyttsx3
import threading

_engine = None
_lock = threading.Lock()


def _get_engine():
    """Lazy-init the TTS engine (safe to reuse across calls)."""
    global _engine
    if _engine is None:
        try:
            _engine = pyttsx3.init(driverName="sapi5")  # Windows SAPI
            
            # Make voice slower and clearer for elderly users
            _engine.setProperty("rate", 155)      # Default ~200, lower = clearer
            _engine.setProperty("volume", 1.0)    # Max volume

            # Prefer a female voice (often clearer for non-native listeners)
            voices = _engine.getProperty("voices")
            for voice in voices:
                if "zira" in voice.name.lower() or "female" in voice.name.lower():
                    _engine.setProperty("voice", voice.id)
                    break

            print("[TTS] Engine ready ✓")
        except Exception as e:
            print(f"[TTS] Could not initialize TTS engine: {e}")
            _engine = None
    return _engine


def speak(text: str):
    """
    Speak the given text aloud.
    Thread-safe — only one speech at a time.
    """
    with _lock:
        engine = _get_engine()
        if engine is None:
            print(f"[TTS] (no voice) {text}")
            return
        try:
            engine.say(text)
            engine.runAndWait()
        except Exception as e:
            print(f"[TTS] Speech error: {e}")
            # Reset engine so next call retries fresh
            global _engine
            _engine = None
