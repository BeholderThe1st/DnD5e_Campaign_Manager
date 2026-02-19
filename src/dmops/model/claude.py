"""Claude (Anthropic) model provider — Phase 2 implementation."""
from __future__ import annotations

import os
from typing import Type

import anthropic
from pydantic import BaseModel

from .base import ModelProvider


class ClaudeProvider(ModelProvider):
    """
    Anthropic Claude model provider.

    Wraps the official 'anthropic' Python SDK.
    All AI calls in dmops that target Claude must go through this class.

    API key resolution order:
        1. Explicit api_key argument (highest priority)
        2. ANTHROPIC_API_KEY environment variable
        3. ValueError raised immediately (no silent failures)
    """

    def __init__(
        self,
        api_key: str | None = None,
        model: str = "claude-opus-4-6",
    ) -> None:
        resolved_key = api_key or os.environ.get("ANTHROPIC_API_KEY")
        if not resolved_key:
            raise ValueError(
                "No Anthropic API key provided. "
                "Pass api_key= explicitly or set the ANTHROPIC_API_KEY environment variable."
            )
        self.model = model
        self._client = anthropic.Anthropic(api_key=resolved_key)

    def generate_text(
        self,
        system_prompt: str,
        user_prompt: str,
        max_tokens: int = 4096,
    ) -> str:
        """
        Generate free-form text via the Claude Messages API.

        Returns the text content of the first content block in the response.
        SDK exceptions propagate directly for auditability.
        """
        response = self._client.messages.create(
            model=self.model,
            max_tokens=max_tokens,
            system=system_prompt,
            messages=[{"role": "user", "content": user_prompt}],
        )
        return response.content[0].text

    def generate_structured_output(
        self,
        system_prompt: str,
        user_prompt: str,
        output_model: Type[BaseModel],
        max_tokens: int = 4096,
    ) -> BaseModel:
        """
        Generate structured output using Claude's forced tool-call pattern.

        The output_model's JSON schema is used as the tool's input_schema.
        tool_choice forces Claude to always invoke the tool, guaranteeing
        a parseable structured response.

        Returns a validated instance of output_model.
        SDK exceptions propagate directly for auditability.
        """
        tool_definition = {
            "name": "structured_output",
            "description": (
                "Return a structured response that conforms exactly to the provided schema."
            ),
            "input_schema": output_model.model_json_schema(),
        }

        response = self._client.messages.create(
            model=self.model,
            max_tokens=max_tokens,
            system=system_prompt,
            messages=[{"role": "user", "content": user_prompt}],
            tools=[tool_definition],
            tool_choice={"type": "tool", "name": "structured_output"},
        )

        tool_block = next(
            block for block in response.content if block.type == "tool_use"
        )
        return output_model.model_validate(tool_block.input)
