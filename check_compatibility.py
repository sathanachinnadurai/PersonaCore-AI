"""Pure-Python compatibility checker for PersonaCore AI on Windows."""

import json
import os
import shutil
import subprocess
import sys
import urllib.request

APP_DIR = os.path.dirname(os.path.abspath(__file__))
PROFILE_PATH = os.path.join(APP_DIR, "profile.json")
TEMPLATE_PATH = os.path.join(APP_DIR, "templates", "index.html")
OLLAMA_HOST = os.environ.get("OLLAMA_HOST", "http://127.0.0.1:11434").rstrip("/")


def print_section(title):
    print(f"\n[{title}]")


def check_python():
    print_section("Python")
    print(f"Version    : {sys.version.split()[0]}")
    print(f"Executable : {sys.executable}")


def check_files():
    print_section("Project Files")
    print(f"profile.json         : {'OK' if os.path.exists(PROFILE_PATH) else 'MISSING'}")
    if os.path.exists(PROFILE_PATH):
        try:
            with open(PROFILE_PATH, "r", encoding="utf-8") as f:
                data = json.load(f)
            name = data.get("personal_identity", {}).get("full_name", "Unknown")
            print(f"  Profile owner      : {name}")
        except Exception as exc:
            print(f"  Profile JSON error : {exc}")
    print(f"templates/index.html : {'OK' if os.path.exists(TEMPLATE_PATH) else 'MISSING'}")


def check_gpu():
    print_section("GPU")
    smi = shutil.which("nvidia-smi") or r"C:\Windows\System32\nvidia-smi.exe"
    if not os.path.exists(smi):
        print("NVIDIA GPU : Not detected (nvidia-smi missing)")
        return
    try:
        out = subprocess.check_output(
            [smi, "--query-gpu=name,memory.total,driver_version", "--format=csv,noheader"],
            text=True,
            timeout=5,
        ).strip()
        print(f"NVIDIA GPU : {out}")
    except Exception as exc:
        print(f"NVIDIA GPU : Could not query ({exc})")


def check_ollama():
    print_section("Ollama (Recommended on Windows with Application Control)")
    candidates = [
        shutil.which("ollama"),
        os.path.join(os.environ.get("LOCALAPPDATA", ""), "Programs", "Ollama", "ollama.exe"),
        r"C:\Program Files\Ollama\ollama.exe",
    ]
    exe = next((p for p in candidates if p and os.path.exists(p)), None)
    print(f"Executable : {exe if exe else 'Not found'}")
    try:
        req = urllib.request.Request(f"{OLLAMA_HOST}/api/tags", method="GET")
        with urllib.request.urlopen(req, timeout=2.0) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            models = [m.get("name", "") for m in data.get("models", []) if m.get("name")]
        print(f"Server     : Running at {OLLAMA_HOST}")
        print(f"Models     : {', '.join(models) if models else 'None pulled yet'}")
        has_qwen = any("qwen" in m.lower() for m in models)
        return True, has_qwen
    except Exception as exc:
        print(f"Server     : Not reachable at {OLLAMA_HOST} ({exc})")
        return False, False


def check_transformers():
    print_section("PyTorch / Transformers (Direct Colab Backend)")
    try:
        import torch
        import transformers
        cuda = torch.cuda.is_available()
        print(f"torch        : {torch.__version__} (CUDA available: {cuda})")
        print(f"transformers : {transformers.__version__}")
        if not cuda and "cpu" in torch.__version__.lower():
            print("Note         : CPU-only PyTorch wheel installed.")
        return True
    except Exception as exc:
        msg = str(exc)
        print(f"Status       : UNAVAILABLE ({msg})")
        if "Application Control" in msg or "blocked this file" in msg:
            print("Reason       : Windows Application Control is blocking PyTorch's native DLL.")
            print("Fix          : Keep Windows security enabled and use Ollama (signed Windows app).")
        return False


def check_hf_cache():
    print_section("Hugging Face Cache")
    cache_dir = os.path.join(
        os.path.expanduser("~"),
        ".cache",
        "huggingface",
        "hub",
        "models--Qwen--Qwen2.5-1.5B-Instruct",
    )
    if not os.path.exists(cache_dir):
        print("Qwen2.5-1.5B-Instruct : Not cached yet")
        return
    blobs_dir = os.path.join(cache_dir, "blobs")
    incomplete = []
    if os.path.exists(blobs_dir):
        incomplete = [f for f in os.listdir(blobs_dir) if f.endswith(".incomplete")]
    if incomplete:
        print(f"Qwen2.5-1.5B-Instruct : Partial download ({len(incomplete)} incomplete file(s))")
    else:
        print("Qwen2.5-1.5B-Instruct : Cached")


def main():
    print("=" * 60)
    print("PersonaCore AI - Windows Compatibility Check")
    print("=" * 60)
    check_python()
    check_files()
    check_gpu()
    ollama_up, ollama_qwen = check_ollama()
    torch_ok = check_transformers()
    check_hf_cache()

    print("\n" + "=" * 60)
    print("RECOMMENDATION")
    print("=" * 60)
    if ollama_up and ollama_qwen:
        print("Ready! Run: python server.py")
    elif ollama_up and not ollama_qwen:
        print("Ollama is running. Pull Qwen first:")
        print("  ollama pull qwen2.5:1.5b")
        print("Then run:")
        print("  python server.py")
    elif torch_ok:
        print("PyTorch/Transformers works! Run: python server.py")
    else:
        print("PyTorch is blocked by Windows Application Control (do NOT disable security).")
        print("Use the installed signed Ollama runtime instead:")
        print('  1. Start Ollama (Start menu, or run: & "$env:LOCALAPPDATA\\Programs\\Ollama\\ollama.exe" serve)')
        print('  2. Download Qwen 2.5 locally: & "$env:LOCALAPPDATA\\Programs\\Ollama\\ollama.exe" pull qwen2.5:1.5b')
        print("  3. Start PersonaCore AI: python server.py")
    print("=" * 60)


if __name__ == "__main__":
    main()
