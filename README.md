# ScreenWise 👁
### AI Screen Assistant — Built for non-tech users

ScreenWise watches your screen and explains what's on it in plain English.  
No technical knowledge needed. Works completely **offline**.

---

## How to Use

| Action | What happens |
|--------|-------------|
| Press **Ctrl + Shift + E** | ScreenWise looks at your screen and explains it |
| Say **"Hey Wise"** or **"Help me"** | Same as above, hands-free |

---

## Installation (One Time Setup)

### Step 1 — Install Python 3.10+
Download from https://python.org and make sure to check "Add to PATH"

### Step 2 — Install dependencies
Open Command Prompt and run:
```
pip install -r requirements.txt
```

### Step 3 — First run (downloads AI model ~900MB)
```
python main.py
```
The first run downloads the vision model. This takes a few minutes depending on internet speed.  
After that, everything works **fully offline**.

---

## Project Structure

```
screenwise/
├── main.py           ← Start here. Hotkey + voice coordination
├── capture.py        ← Takes a screenshot when triggered
├── vision.py         ← Moondream AI analyzes the screenshot
├── ui.py             ← Shows the response in a large popup
├── tts.py            ← Reads the response aloud (Windows SAPI)
├── voice_trigger.py  ← Listens for "Hey Wise" offline (Vosk)
└── requirements.txt  ← All dependencies
```

---

## How It Works

```
User presses Ctrl+Shift+E
        ↓
Screenshot taken (capture.py)
        ↓
Moondream AI analyzes screenshot (vision.py)
        ↓
   ┌────┴────┐
Popup shown  Voice reads aloud
 (ui.py)     (tts.py)
```

---

## Roadmap

- [x] Hotkey trigger (Ctrl+Shift+E)
- [x] Screen capture
- [x] Offline vision model (Moondream)
- [x] Large text popup UI
- [x] Offline TTS voice readout
- [x] Offline voice trigger (Vosk)
- [ ] System tray icon
- [ ] Settings panel (font size, voice speed, language)
- [ ] Windows installer (.exe)
- [ ] Fine-tuned model on UI/tech screenshots

---

## Contributing
This project is looking for collaborators! Areas needed:
- **ML** — Fine-tuning Moondream on UI/tech help scenarios
- **UX** — Designing for elderly/non-tech users
- **Packaging** — Windows installer + auto-update

---

*Built with Python · Moondream · Vosk · pyttsx3 · Tkinter*
