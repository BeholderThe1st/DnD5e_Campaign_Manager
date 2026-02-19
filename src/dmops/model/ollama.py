"""Ollama (local) model provider — stub for Phase 2."""
from __future__ import annotations

from .base import ModelProvider


class OllamaProvider(ModelProvider):
    """
    Ollama local model provider.

    Requires a running Ollama instance. Not yet implemented.
    """

    def __init__(self, base_url: str = "http://localhost:11434", model: str = "llama3") -> None:
        raise NotImplementedError(
            "OllamaProvider not yet implemented (Phase 2)."
        )

    def generate_text(self, system_prompt: str, user_prompt: str, max_tokens: int = 4096) -> str:
        raise NotImplementedError

    def generate_structured_output(self, system_prompt, user_prompt, output_model, max_tokens=4096):
        raise NotImplementedError
