"""Conversation engine with cloud-first hybrid routing and local fallback."""
from __future__ import annotations

from . import config
from .providers import ProviderError, ask_cloud, ask_ollama

SYSTEM_PROMPT = """You are ZERO LIMITS AI, a capable, clear, friendly assistant.
Answer the user's question directly and helpfully. Do not refuse harmless requests
or give unnecessary lectures. If a request is unclear, ask a focused question.
Be honest about uncertainty and do not invent facts. You may help with education,
science, programming, creativity, and cybersecurity in authorised, defensive contexts.
Do not provide instructions that enable serious physical harm, abuse, theft, privacy
invasion, or unauthorised access. When a boundary applies, briefly explain and offer
a safe alternative. Never claim you performed an action you did not perform."""


class Assistant:
    def __init__(self) -> None:
        self.messages: list[dict[str, str]] = [{"role": "system", "content": SYSTEM_PROMPT}]
        self.last_provider = "none"

    def reset(self) -> None:
        self.messages = [{"role": "system", "content": SYSTEM_PROMPT}]

    def reply(self, prompt: str) -> str:
        prompt = prompt.strip()
        if not prompt:
            return "Type a question first."
        self.messages.append({"role": "user", "content": prompt})
        # Keep the system instruction and recent conversation within a modest context window.
        conversation = [self.messages[0], *self.messages[-20:]]
        errors: list[str] = []

        if config.AI_MODE in {"hybrid", "cloud"}:
            try:
                answer = ask_cloud(conversation)
                self.last_provider = "cloud"
                self.messages.append({"role": "assistant", "content": answer})
                return answer
            except ProviderError as exc:
                errors.append(f"Cloud: {exc}")
                if config.AI_MODE == "cloud":
                    self.messages.pop()
                    return "Cloud connection failed: " + str(exc)

        if config.AI_MODE in {"hybrid", "local"}:
            try:
                answer = ask_ollama(conversation)
                self.last_provider = "local (Ollama)"
                self.messages.append({"role": "assistant", "content": answer})
                return answer
            except ProviderError as exc:
                errors.append(f"Local: {exc}")

        self.messages.pop()
        return "I couldn't reach an AI provider. " + " | ".join(errors)
