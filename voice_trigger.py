"""
voice_trigger.py — Offline wake-word + command detection using Vosk.

Wake phrase: "hey wise" or "help me" or "what is this"
Model: vosk-model-small-en-us (~40MB, runs on any CPU)

First run downloads the model automatically.
"""

import os
import json
import queue
import threading
import urllib.request
import zipfile
import tempfile

WAKE_PHRASES = [
    "hey wise",
    "help me",
    "what is this",
    "what's on my screen",
    "explain this",
    "screenwise",
]

# Small English model — good enough for wake words
VOSK_MODEL_URL = "https://alphacephei.com/vosk/models/vosk-model-small-en-us-0.15.zip"
VOSK_MODEL_DIR = os.path.join(os.path.expanduser("~"), ".screenwise", "vosk_model")


def _ensure_model():
    """Download Vosk model if not present. Returns model path or None."""
    model_path = os.path.join(VOSK_MODEL_DIR, "vosk-model-small-en-us-0.15")

    if os.path.isdir(model_path):
        return model_path

    print("[Voice] Vosk model not found. Downloading (~40MB)...")
    os.makedirs(VOSK_MODEL_DIR, exist_ok=True)

    try:
        zip_path = os.path.join(tempfile.gettempdir(), "vosk_model.zip")
        urllib.request.urlretrieve(VOSK_MODEL_URL, zip_path)

        with zipfile.ZipFile(zip_path, "r") as z:
            z.extractall(VOSK_MODEL_DIR)

        os.remove(zip_path)
        print(f"[Voice] Vosk model downloaded to {model_path} ✓")
        return model_path
    except Exception as e:
        print(f"[Voice] Could not download Vosk model: {e}")
        print("[Voice] Voice trigger will be unavailable (hotkey still works)")
        return None


def start_voice_listener(callback):
    """
    Continuously listens for wake phrases.
    Calls callback() when a trigger phrase is detected.
    Runs in its own thread — this function blocks forever.
    """
    try:
        from vosk import Model, KaldiRecognizer
        import sounddevice as sd
    except ImportError:
        print("[Voice] vosk or sounddevice not installed.")
        print("  Run: pip install vosk sounddevice")
        print("[Voice] Voice trigger disabled — hotkey (Ctrl+Shift+E) still works.")
        return

    model_path = _ensure_model()
    if model_path is None:
        return

    try:
        model = Model(model_path)
        recognizer = KaldiRecognizer(model, 16000)
        audio_queue = queue.Queue()

        def audio_callback(indata, frames, time, status):
            audio_queue.put(bytes(indata))

        print("[Voice] Voice listener active — say 'Hey Wise' anytime ✓")

        with sd.RawInputStream(
            samplerate=16000,
            blocksize=8000,
            dtype="int16",
            channels=1,
            callback=audio_callback
        ):
            _cooldown = threading.Event()

            while True:
                data = audio_queue.get()
                if recognizer.AcceptWaveform(data):
                    result = json.loads(recognizer.Result())
                    text = result.get("text", "").lower().strip()

                    if text and not _cooldown.is_set():
                        for phrase in WAKE_PHRASES:
                            if phrase in text:
                                print(f"[Voice] Wake phrase detected: '{text}'")
                                _cooldown.set()
                                # Run callback in separate thread
                                t = threading.Thread(target=callback, daemon=True)
                                t.start()
                                # 5 second cooldown to prevent double triggers
                                threading.Timer(5.0, _cooldown.clear).start()
                                break

    except Exception as e:
        print(f"[Voice] Listener error: {e}")
        print("[Voice] Voice trigger disabled — hotkey (Ctrl+Shift+E) still works.")
