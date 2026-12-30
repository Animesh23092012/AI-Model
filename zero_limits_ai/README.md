# ZERO LIMITS AI

A separate hybrid AI assistant starter project. It can use a local Ollama model, a cloud OpenAI-compatible API, or both.

## What "hybrid" means

- **Local mode:** sends prompts to an Ollama server running on your computer.
- **Cloud mode:** sends prompts to an OpenAI-compatible cloud endpoint that you configure.
- **Hybrid mode:** tries the cloud endpoint first when configured, then falls back to local Ollama.

This project does not train a foundation model from scratch. It is an assistant application that connects to models you choose.

## Requirements

- Python 3.10+
- For local answers: Ollama installed and running, with a model pulled (for example, `ollama pull llama3.2:3b`).
- For cloud answers: an API key and compatible endpoint from a provider you are authorised to use.

## Setup

```bash
cd zero_limits_ai
python -m venv .venv
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```

Edit `.env` and choose a mode. Never commit real API keys.

## Run

```bash
python -m zero_limits_ai
```

Default mode is hybrid. To change it, set `AI_MODE=local` or `AI_MODE=cloud` in `.env`.

## Configuration

- `OLLAMA_URL`: default `http://localhost:11434`
- `OLLAMA_MODEL`: default `llama3.2:3b`
- `CLOUD_BASE_URL`: OpenAI-compatible base URL, ending in `/v1`
- `CLOUD_API_KEY`: provider key (keep private)
- `CLOUD_MODEL`: model name supplied by your provider
- `AI_MODE`: `hybrid`, `local`, or `cloud`

The assistant is designed to be helpful and avoid unnecessary refusals. It still has boundaries for requests that would enable serious harm, violate privacy, or break the law.

## Project layout

- `config.py`: environment-based settings
- `providers.py`: local and cloud model connections
- `assistant.py`: conversation and hybrid fallback logic
- `cli.py`: terminal chat interface
