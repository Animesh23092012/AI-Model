"""Small HTTP clients for Ollama and OpenAI-compatible chat APIs."""
from __future__ import annotations

import json
import urllib.error
import urllib.request

from . import config


class ProviderError(RuntimeError):
    pass


def _post_json(url: str, payload: dict, headers: dict | None = None) -> dict:
    data = json.dumps(payload).encode("utf-8")
    request = urllib.request.Request(
        url,
        data=data,
        headers={"Content-Type": "application/json", **(headers or {})},
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=config.REQUEST_TIMEOUT) as response:
            return json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")[:1000]
        raise ProviderError(f"HTTP {exc.code}: {detail}") from exc
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
        raise ProviderError(str(exc)) from exc


def ask_ollama(messages: list[dict[str, str]]) -> str:
    result = _post_json(
        f"{config.OLLAMA_URL}/api/chat",
        {"model": config.OLLAMA_MODEL, "messages": messages, "stream": False},
    )
    try:
        return result["message"]["content"].strip()
    except (KeyError, TypeError) as exc:
        raise ProviderError("Unexpected response from Ollama") from exc


def ask_cloud(messages: list[dict[str, str]]) -> str:
    if not (config.CLOUD_BASE_URL and config.CLOUD_API_KEY and config.CLOUD_MODEL):
        raise ProviderError("Cloud settings are incomplete. Set CLOUD_BASE_URL, CLOUD_API_KEY, and CLOUD_MODEL.")
    result = _post_json(
        f"{config.CLOUD_BASE_URL}/chat/completions",
        {"model": config.CLOUD_MODEL, "messages": messages, "temperature": 0.7},
        {"Authorization": f"Bearer {config.CLOUD_API_KEY}"},
    )
    try:
        return result["choices"][0]["message"]["content"].strip()
    except (KeyError, IndexError, TypeError) as exc:
        raise ProviderError("Unexpected response from cloud provider") from exc
