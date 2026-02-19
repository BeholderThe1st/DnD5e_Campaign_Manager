"""Tests for the VERSION.md registry reader."""
from __future__ import annotations

from pathlib import Path

import pytest

from dmops.core.versions import VersionRegistry, load_version_registry, validate_version_registry

VERSION_MD_CONTENT = """\
# VERSION.md

Status: ACTIVE

## Current Authoritative System Documents

- Reset Prompt: `00_BOOTSTRAP/00_Reset_Prompt_web_v1.0.md`
- Artifact Generation Protocol: `00_BOOTSTRAP/00_Artifact_Generation_Protocol_v1.0.md`
- Campaign Simulation Charter: `01_RULES/02_Campaign_Simulation_Charter_v1.2.md`
- NPC Profile Template: `01_RULES/03a_NPC_Profile_Template_v1.1.md`
"""


class TestLoadVersionRegistry:
    def test_parses_status(self, tmp_path: Path):
        (tmp_path / "VERSION.md").write_text(VERSION_MD_CONTENT, encoding="utf-8")
        registry = load_version_registry(tmp_path)
        assert registry.status == "ACTIVE"

    def test_parses_entries(self, tmp_path: Path):
        (tmp_path / "VERSION.md").write_text(VERSION_MD_CONTENT, encoding="utf-8")
        registry = load_version_registry(tmp_path)
        assert "Reset Prompt" in registry.entries
        assert registry.entries["Reset Prompt"] == "00_BOOTSTRAP/00_Reset_Prompt_web_v1.0.md"

    def test_parses_multiple_entries(self, tmp_path: Path):
        (tmp_path / "VERSION.md").write_text(VERSION_MD_CONTENT, encoding="utf-8")
        registry = load_version_registry(tmp_path)
        assert len(registry.entries) == 4

    def test_raises_if_version_md_missing(self, tmp_path: Path):
        with pytest.raises(FileNotFoundError, match="VERSION.md"):
            load_version_registry(tmp_path)


class TestValidateVersionRegistry:
    def test_returns_empty_when_all_files_exist(self, tmp_path: Path):
        rel = "01_RULES/some_doc.md"
        path = tmp_path / "01_RULES"
        path.mkdir()
        (path / "some_doc.md").write_text("content", encoding="utf-8")
        registry = VersionRegistry(status="ACTIVE", entries={"Some Doc": rel})
        missing = validate_version_registry(registry, tmp_path)
        assert missing == []

    def test_returns_entry_for_missing_file(self, tmp_path: Path):
        registry = VersionRegistry(
            status="ACTIVE",
            entries={"Missing Doc": "01_RULES/nonexistent.md"},
        )
        missing = validate_version_registry(registry, tmp_path)
        assert len(missing) == 1
        assert "Missing Doc" in missing[0]

    def test_mixed_present_and_missing(self, tmp_path: Path):
        present = tmp_path / "present.md"
        present.write_text("ok", encoding="utf-8")
        registry = VersionRegistry(
            status="ACTIVE",
            entries={
                "Present": "present.md",
                "Absent": "absent.md",
            },
        )
        missing = validate_version_registry(registry, tmp_path)
        assert len(missing) == 1
        assert "Absent" in missing[0]
