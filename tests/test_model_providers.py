"""Tests for ClaudeProvider and MockProvider — no API keys required."""
from __future__ import annotations

from typing import Any
from unittest.mock import MagicMock, patch

import pytest
from pydantic import BaseModel

from dmops.core.models import NPCProfile
from dmops.model import ClaudeProvider, MockProvider, ModelProvider


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

class _SimpleModel(BaseModel):
    value: str


# ---------------------------------------------------------------------------
# MockProvider tests
# ---------------------------------------------------------------------------

class TestMockProvider:
    def test_implements_model_provider(self):
        provider = MockProvider(text_response="hi")
        assert isinstance(provider, ModelProvider)

    def test_generate_text_returns_configured_response(self):
        provider = MockProvider(text_response="The tavern is quiet tonight.")
        result = provider.generate_text("system", "user")
        assert result == "The tavern is quiet tonight."

    def test_generate_text_default_response_is_empty_string(self):
        provider = MockProvider()
        result = provider.generate_text("system", "user")
        assert result == ""

    def test_generate_text_records_call(self):
        provider = MockProvider(text_response="anything")
        provider.generate_text("sys_a", "usr_a", max_tokens=512)
        assert len(provider.generate_text_calls) == 1
        call = provider.generate_text_calls[0]
        assert call["system_prompt"] == "sys_a"
        assert call["user_prompt"] == "usr_a"
        assert call["max_tokens"] == 512

    def test_generate_text_records_multiple_calls(self):
        provider = MockProvider(text_response="x")
        provider.generate_text("s1", "u1")
        provider.generate_text("s2", "u2")
        assert len(provider.generate_text_calls) == 2
        assert provider.generate_text_calls[1]["system_prompt"] == "s2"

    def test_generate_text_default_max_tokens(self):
        provider = MockProvider(text_response="x")
        provider.generate_text("s", "u")
        assert provider.generate_text_calls[0]["max_tokens"] == 4096

    def test_generate_structured_output_returns_configured_response(self):
        expected = _SimpleModel(value="canon")
        provider = MockProvider(structured_response=expected)
        result = provider.generate_structured_output("sys", "usr", _SimpleModel)
        assert result is expected

    def test_generate_structured_output_records_call(self):
        expected = _SimpleModel(value="test")
        provider = MockProvider(structured_response=expected)
        provider.generate_structured_output("sys", "usr", _SimpleModel, max_tokens=1024)
        assert len(provider.generate_structured_output_calls) == 1
        call = provider.generate_structured_output_calls[0]
        assert call["system_prompt"] == "sys"
        assert call["user_prompt"] == "usr"
        assert call["output_model"] is _SimpleModel
        assert call["max_tokens"] == 1024

    def test_generate_structured_output_raises_when_unconfigured(self):
        provider = MockProvider()
        with pytest.raises(ValueError, match="structured_response is None"):
            provider.generate_structured_output("sys", "usr", _SimpleModel)

    def test_generate_structured_output_call_recorded_before_error(self):
        """Call is recorded even when the ValueError is raised."""
        provider = MockProvider()
        with pytest.raises(ValueError):
            provider.generate_structured_output("sys", "usr", _SimpleModel)
        assert len(provider.generate_structured_output_calls) == 1

    def test_call_lists_start_empty(self):
        provider = MockProvider()
        assert provider.generate_text_calls == []
        assert provider.generate_structured_output_calls == []

    def test_structured_output_default_max_tokens(self):
        provider = MockProvider(structured_response=_SimpleModel(value="x"))
        provider.generate_structured_output("s", "u", _SimpleModel)
        assert provider.generate_structured_output_calls[0]["max_tokens"] == 4096


# ---------------------------------------------------------------------------
# ClaudeProvider constructor tests
# ---------------------------------------------------------------------------

class TestClaudeProviderConstructor:
    """
    Test ClaudeProvider.__init__ exclusively.
    anthropic.Anthropic is patched so no HTTP occurs.
    """

    def test_raises_if_no_key_and_no_env_var(self, monkeypatch):
        monkeypatch.delenv("ANTHROPIC_API_KEY", raising=False)
        with patch("dmops.model.claude.anthropic.Anthropic"):
            with pytest.raises(ValueError, match="No Anthropic API key"):
                ClaudeProvider()

    def test_accepts_explicit_api_key(self, monkeypatch):
        monkeypatch.delenv("ANTHROPIC_API_KEY", raising=False)
        with patch("dmops.model.claude.anthropic.Anthropic") as mock_client_cls:
            ClaudeProvider(api_key="sk-explicit-key")
        mock_client_cls.assert_called_once_with(api_key="sk-explicit-key")

    def test_reads_api_key_from_env_var(self, monkeypatch):
        monkeypatch.setenv("ANTHROPIC_API_KEY", "sk-env-key")
        with patch("dmops.model.claude.anthropic.Anthropic") as mock_client_cls:
            ClaudeProvider()
        mock_client_cls.assert_called_once_with(api_key="sk-env-key")

    def test_explicit_key_takes_priority_over_env(self, monkeypatch):
        monkeypatch.setenv("ANTHROPIC_API_KEY", "sk-env-key")
        with patch("dmops.model.claude.anthropic.Anthropic") as mock_client_cls:
            ClaudeProvider(api_key="sk-override")
        mock_client_cls.assert_called_once_with(api_key="sk-override")

    def test_default_model_is_claude_opus(self, monkeypatch):
        monkeypatch.delenv("ANTHROPIC_API_KEY", raising=False)
        with patch("dmops.model.claude.anthropic.Anthropic"):
            provider = ClaudeProvider(api_key="sk-test")
        assert provider.model == "claude-opus-4-6"

    def test_custom_model_is_stored(self, monkeypatch):
        monkeypatch.delenv("ANTHROPIC_API_KEY", raising=False)
        with patch("dmops.model.claude.anthropic.Anthropic"):
            provider = ClaudeProvider(api_key="sk-test", model="claude-haiku-4-5-20251001")
        assert provider.model == "claude-haiku-4-5-20251001"

    def test_implements_model_provider(self, monkeypatch):
        monkeypatch.delenv("ANTHROPIC_API_KEY", raising=False)
        with patch("dmops.model.claude.anthropic.Anthropic"):
            provider = ClaudeProvider(api_key="sk-test")
        assert isinstance(provider, ModelProvider)

    def test_empty_string_key_raises(self, monkeypatch):
        """An empty string is falsy — no silent acceptance of blank keys."""
        monkeypatch.delenv("ANTHROPIC_API_KEY", raising=False)
        with patch("dmops.model.claude.anthropic.Anthropic"):
            with pytest.raises(ValueError, match="No Anthropic API key"):
                ClaudeProvider(api_key="")


# ---------------------------------------------------------------------------
# ClaudeProvider.generate_text tests
# ---------------------------------------------------------------------------

class TestClaudeProviderGenerateText:
    """Patch the Anthropic client to verify generate_text call shape."""

    def _make_provider(self, mock_client_instance: MagicMock) -> ClaudeProvider:
        with patch("dmops.model.claude.anthropic.Anthropic", return_value=mock_client_instance):
            return ClaudeProvider(api_key="sk-test")

    def test_returns_text_from_first_content_block(self):
        mock_client = MagicMock()
        text_block = MagicMock()
        text_block.text = "A hooded figure enters the tavern."
        mock_client.messages.create.return_value = MagicMock(content=[text_block])

        provider = self._make_provider(mock_client)
        result = provider.generate_text("DM system prompt", "Describe the scene")
        assert result == "A hooded figure enters the tavern."

    def test_passes_system_prompt_as_system_kwarg(self):
        mock_client = MagicMock()
        text_block = MagicMock()
        text_block.text = "response"
        mock_client.messages.create.return_value = MagicMock(content=[text_block])

        provider = self._make_provider(mock_client)
        provider.generate_text("my system prompt", "my user prompt", max_tokens=2048)

        call_kwargs = mock_client.messages.create.call_args.kwargs
        assert call_kwargs["system"] == "my system prompt"
        assert call_kwargs["messages"] == [{"role": "user", "content": "my user prompt"}]
        assert call_kwargs["max_tokens"] == 2048
        assert call_kwargs["model"] == "claude-opus-4-6"

    def test_uses_provider_model_attribute(self):
        mock_client = MagicMock()
        text_block = MagicMock()
        text_block.text = "x"
        mock_client.messages.create.return_value = MagicMock(content=[text_block])

        with patch("dmops.model.claude.anthropic.Anthropic", return_value=mock_client):
            provider = ClaudeProvider(api_key="sk-test", model="claude-haiku-4-5-20251001")

        provider.generate_text("s", "u")
        assert mock_client.messages.create.call_args.kwargs["model"] == "claude-haiku-4-5-20251001"


# ---------------------------------------------------------------------------
# ClaudeProvider.generate_structured_output tests
# ---------------------------------------------------------------------------

class TestClaudeProviderGenerateStructuredOutput:
    """Verify forced tool-call pattern in generate_structured_output."""

    def _make_provider(self, mock_client_instance: MagicMock) -> ClaudeProvider:
        with patch("dmops.model.claude.anthropic.Anthropic", return_value=mock_client_instance):
            return ClaudeProvider(api_key="sk-test")

    def test_returns_validated_model_instance(self, valid_npc_fixture):
        mock_client = MagicMock()
        tool_block = MagicMock()
        tool_block.type = "tool_use"
        tool_block.input = valid_npc_fixture
        mock_client.messages.create.return_value = MagicMock(content=[tool_block])

        provider = self._make_provider(mock_client)
        result = provider.generate_structured_output("sys", "usr", NPCProfile)

        assert isinstance(result, NPCProfile)
        assert result.name == "Sera Dusk"

    def test_calls_api_with_correct_tool_definition(self):
        mock_client = MagicMock()
        tool_block = MagicMock()
        tool_block.type = "tool_use"
        tool_block.input = {"value": "test-value"}
        mock_client.messages.create.return_value = MagicMock(content=[tool_block])

        provider = self._make_provider(mock_client)
        provider.generate_structured_output("sys", "usr", _SimpleModel, max_tokens=512)

        call_kwargs = mock_client.messages.create.call_args.kwargs
        assert call_kwargs["tool_choice"] == {"type": "tool", "name": "structured_output"}
        assert len(call_kwargs["tools"]) == 1
        tool = call_kwargs["tools"][0]
        assert tool["name"] == "structured_output"
        assert tool["input_schema"] == _SimpleModel.model_json_schema()
        assert call_kwargs["max_tokens"] == 512

    def test_passes_system_and_user_prompts(self):
        mock_client = MagicMock()
        tool_block = MagicMock()
        tool_block.type = "tool_use"
        tool_block.input = {"value": "x"}
        mock_client.messages.create.return_value = MagicMock(content=[tool_block])

        provider = self._make_provider(mock_client)
        provider.generate_structured_output("the system", "the user", _SimpleModel)

        call_kwargs = mock_client.messages.create.call_args.kwargs
        assert call_kwargs["system"] == "the system"
        assert call_kwargs["messages"] == [{"role": "user", "content": "the user"}]

    def test_uses_output_model_json_schema_as_input_schema(self):
        mock_client = MagicMock()
        tool_block = MagicMock()
        tool_block.type = "tool_use"
        tool_block.input = {"value": "x"}
        mock_client.messages.create.return_value = MagicMock(content=[tool_block])

        provider = self._make_provider(mock_client)
        provider.generate_structured_output("s", "u", _SimpleModel)

        tool = mock_client.messages.create.call_args.kwargs["tools"][0]
        assert tool["input_schema"] == _SimpleModel.model_json_schema()
