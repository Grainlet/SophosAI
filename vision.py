"""
vision.py — Uses Ollama (local) to analyze screenshots.
Requires: Ollama installed + `ollama pull llava` run once.
Download Ollama: https://ollama.com/download
"""

import base64
import json
import urllib.request
import urllib.error

OLLAMA_URL = "http://localhost:11434/api/generate"
OLLAMA_MODEL = "llava"

ANALYSIS_PROMPT = """You are ScreenWise, a friendly helper for people who are not experienced with computers.

Look at this screenshot and do TWO things only:

1. In 1-2 simple sentences, explain what is on the screen right now.
   Use plain everyday language, like explaining to a grandparent.
   No technical words. No jargon.

2. In 1 sentence, suggest the single most helpful thing the person can do next.

Keep your total response under 60 words. Be warm and reassuring."""


def _image_to_base64(image_path: str) -> str:
    with open(image_path, "rb") as f:
        return base64.b64encode(f.read()).decode("utf-8")


def _check_ollama_running() -> bool:
    try:
        urllib.request.urlopen("http://localhost:11434", timeout=2)
        return True
    except:
        return False


def analyze_screen(image_path: str) -> str:
    if not _check_ollama_running():
        return (
            "Ollama is not running. Please open the Ollama app "
            "and try again — it should be in your taskbar."
        )

    try:
        image_b64 = _image_to_base64(image_path)

        payload = json.dumps({
            "model": OLLAMA_MODEL,
            "prompt": ANALYSIS_PROMPT,
            "images": [image_b64],
            "stream": False
        }).encode("utf-8")

        req = urllib.request.Request(
            OLLAMA_URL,
            data=payload,
            headers={"Content-Type": "application/json"}
        )

        print(f"[Vision] Sending screenshot to Ollama ({OLLAMA_MODEL})...")
        with urllib.request.urlopen(req, timeout=60) as resp:
            result = json.loads(resp.read().decode("utf-8"))
            text = result.get("response", "").strip()
            print("[Vision] Response received ✓")
            return text if text else "I wasn't able to understand the screen. Please try again."

    except urllib.error.URLError as e:
        print(f"[Vision] Ollama connection error: {e}")
        return (
            "I couldn't connect to Ollama. Make sure it is open and running, "
            "then press Ctrl+Shift+E again."
        )
    except Exception as e:
        print(f"[Vision] Error: {e}")
        return (
            "Something went wrong reading your screen. "
            "Please press Ctrl+Shift+E to try again."
        )