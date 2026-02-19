"""Mock model provider for testing — no API keys, no network calls."""
from __future__ import annotations

from typing import Any, Type

from pydantic import BaseModel

from .base import ModelProvider


class MockProvider(ModelProvider):
    """
    In-memory, zero-dependency model provider for use in tests.

    Configure responses upfront; assert on call records afterward.

    Usage::

        provider = MockProvider(text_response="Hello, adventurer.")
        result = provider.generate_text("sys", "user")
        assert result == "Hello, adventurer."
        assert len(provider.generate_text_calls) == 1

    For structured output::

        npc = NPCProfile.model_validate(valid_npc_fixture)
        provider = MockProvider(structured_response=npc)
        result = provider.generate_structured_output("sys", "user", NPCProfile)
        assert isinstance(result, NPCProfile)
    """

    def __init__(
        self,
        text_response: str = "",
        structured_response: BaseModel | None = None,
    ) -> None:
        self.text_response = text_response
        self.structured_response = structured_response
        self.generate_text_calls: list[dict[str, Any]] = []
        self.generate_structured_output_calls: list[dict[str, Any]] = []

    def generate_text(
        self,
        system_prompt: str,
        user_prompt: str,
        max_tokens: int = 4096,
    ) -> str:
        self.generate_text_calls.append(
            {
                "system_prompt": system_prompt,
                "user_prompt": user_prompt,
                "max_tokens": max_tokens,
            }
        )
        return self.text_response

    def generate_structured_output(
        self,
        system_prompt: str,
        user_prompt: str,
        output_model: Type[BaseModel],
        max_tokens: int = 4096,
    ) -> BaseModel:
        self.generate_structured_output_calls.append(
            {
                "system_prompt": system_prompt,
                "user_prompt": user_prompt,
                "output_model": output_model,
                "max_tokens": max_tokens,
            }
        )
        if self.structured_response is None:
            raise ValueError(
                "MockProvider.generate_structured_output called but structured_response "
                "is None. Configure it via MockProvider(structured_response=...)."
            )
        return self.structured_response
