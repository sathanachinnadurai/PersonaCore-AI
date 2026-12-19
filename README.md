# PersonaCore AI — Local Windows Edition

Converted directly from **Cell 42 (`PERSONACORE AI | COMPLETE PREMIUM EDITION`)** of `MyAI_Personal_Model.ipynb` so it runs locally on Windows **without Google Colab** and **without disabling Windows security**.

## What Is Preserved
- Exact animated website design, moving gradient background, 3 glowing blurred orbs, and 45 floating particles (`templates/index.html`)
- Glassmorphic chat panel, floating brain logo, pulsing status badge, welcome glow animation, typing indicator, 6 suggestion chips, glow focus input, and `Clear Memory` button
- Exact `SYSTEM_PROMPT` and star-symbol removal filter (`clean_answer()`)
- Personal dataset loaded read-only from `profile.json` (**unmodified**) plus optional `qa_train.jsonl` if present
- Browser conversation memory (`localStorage` key `personacore_private_chat_v4`, up to 30 messages) **plus** local backup in `memory/conversation_memory.json`
- Legacy Streamlit `app.py` kept intact (not removed)

## Compatibility Findings on This Machine
- **GPU:** NVIDIA GeForce RTX 3050 6GB Laptop GPU
- **Python:** 3.14.5 (`C:\Program Files\Python314\python.exe` and `.venv`)
- **Windows Application Control:** Blocks `.venv\Lib\site-packages\torch\_C.pyd` and `.venv\Scripts\pip.exe`. Do **not** disable Windows security.
  - Because `server.py` uses Python's standard library for the web server and Ollama client, it runs cleanly without loading blocked PyTorch DLLs.
  - Use **`python -m pip`** (signed Python executable) if you ever need to run pip commands.
- **Ollama:** Detected at `%LOCALAPPDATA%\Programs\Ollama\ollama.exe` (runs Qwen 2.5 locally and uses your RTX 3050 GPU while respecting Windows security).
- **Hugging Face cache:** `models--Qwen--Qwen2.5-1.5B-Instruct` only had a partial `.incomplete` download on disk.

## Project Files
- `server.py` — Local Windows HTTP server (`127.0.0.1:8000`) with automatic Ollama + Transformers backend support
- `templates/index.html` — Exact PersonaCore AI animated website UI from Colab Cell 42
- `profile.json` — Your personal dataset (untouched, read-only)
- `check_compatibility.py` — Diagnostics for Python, GPU, Ollama, PyTorch, and Hugging Face cache
- `requirements.txt` — Python dependencies
- `start_personacore.bat` / `start_personacore.ps1` — One-click Windows launchers
- `app.py` — Original Streamlit starter preserved unchanged

## Step-by-Step: Run on Localhost (Windows PowerShell)

### 1. Open the project folder
```powershell
cd "C:\Users\SATHANA C\Downloads\ME_AI_Local_Project\ME_AI_Local_Project"
```

### 2. Run the compatibility check (optional)
```powershell
.\.venv\Scripts\python.exe check_compatibility.py
```

### 3. Start Ollama & pull Qwen 2.5 (first time only)
If Ollama is not already running in your system tray, start it in a terminal:
```powershell
& "$env:LOCALAPPDATA\Programs\Ollama\ollama.exe" serve
```

In a second PowerShell window, download the matching Qwen 2.5 1.5B model:
```powershell
& "$env:LOCALAPPDATA\Programs\Ollama\ollama.exe" pull qwen2.5:1.5b
```
*(If `ollama` is already on your `PATH`, you can just run `ollama serve` and `ollama pull qwen2.5:1.5b`.)*

### 4. Start PersonaCore AI
```powershell
.\.venv\Scripts\python.exe server.py
```
Or double-click **`start_personacore.bat`**.

Your browser will open automatically to:
- **http://127.0.0.1:8000**

*(Note: Even if Ollama isn't started yet, the animated PersonaCore AI website still opens at `http://127.0.0.1:8000` and automatically connects as soon as Ollama is running with `qwen2.5:1.5b` — no restart needed.)*

## Optional Environment Variables
- `PERSONACORE_BACKEND` — `auto` (default), `ollama`, or `transformers`
- `OLLAMA_MODEL` — e.g. `qwen2.5:1.5b` (auto-detected if omitted)
- `OLLAMA_HOST` — default `http://127.0.0.1:11434`
- `PERSONACORE_MODEL` — default `Qwen/Qwen2.5-1.5B-Instruct` (for Transformers backend)
- `PERSONACORE_PORT` — default `8000`

## Privacy Note
`profile.json` and `memory/conversation_memory.json` contain personal data. Keep this folder private and do not upload or commit them to a public GitHub repository (already excluded in `.gitignore`).
