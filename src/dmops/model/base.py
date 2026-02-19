"""Model provider abstraction layer — interface definition."""
from __future__ import annotations

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING, Type

if TYPE_CHECKING:
    from pydantic import BaseModel


class ModelProvider(ABC):
    """
    Abstract base class for all AI model providers.

    All AI calls in dmops must go through a concrete implementation of this class.
    Business logic never imports an AI SDK directly — it receives a ModelProvider instance.
    This makes all generation code testable without API keys via MockProvider.
    """

    @abstractmethod
    def generate_text(
        self,
        system_prompt: str,
        user_prompt: str,
        max_tokens: int = 4096,
    ) -> str:
        """Generate free-form text."""
        ...

    @abstractmethod
    def generate_structured_output(
        self,
        system_prompt: str,
        user_prompt: str,
        output_model: "Type[BaseModel]",
        max_tokens: int = 4096,
    ) -> "BaseModel":
        """Generate structured output validated against a Pydantic model."""
        ...
