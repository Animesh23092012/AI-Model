"""Configuration loaded from environment variables and an optional .env file."""
from __future__ import annotations

import os
from pathlib import Path


def _load_dotenv() -> None:
    env_file = Path(__file__).with_name(".env")
    if not env_file.exists():
        return
    for raw in env_file.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key, value = key.strip(), value.strip().strip('"').strip("'")
        if key and key not in os.environ:
            os.environ[key] = value


_load_dotenv()

AI_MODE = os.getenv("AI_MODE", "hybrid").strip().lower()
OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434").rstrip("/")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3.2:3b")
CLOUD_BASE_URL = os.getenv("CLOUD_BASE_URL", "").rstrip("/")
CLOUD_API_KEY = os.getenv("CLOUD_API_KEY", "")
CLOUD_MODEL = os.getenv("CLOUD_MODEL", "")
REQUEST_TIMEOUT = int(os.getenv("REQUEST_TIMEOUT", "90"))

if AI_MODE not in {"hybrid", "local", "cloud"}:
    raise ValueError("AI_MODE must be hybrid, local, or cloud")
