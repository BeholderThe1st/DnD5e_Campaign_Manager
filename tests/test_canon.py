"""Tests for the canon file reader."""
from __future__ import annotations

from pathlib import Path

import pytest

from dmops.canon.reader import ParsedFile, parse_markdown_file, scan_layer_directory

HEADED_CONTENT = """\
# Canon Status
Layer: Game Prep
Intended Directory: 04_GAME PREP/Arc I/Greywatch/NPCs/
Promotion Date:

# NPC Profile — Test NPC

Some content here.
"""

HEADED_WITH_PROMOTION = """\
# Canon Status
Layer: Canon
Intended Directory: 02_CANON/World/
Promotion Date: 2025-06-01

# World Axioms

Authoritative world truth.
"""

UNHEADED_CONTENT = """\
# NPC Profile — Old Style NPC

This file predates the Canon Status header format.

## Identity
- Name: Legacy NPC
"""


class TestParseMarkdownFile:
    def test_parses_layer_from_header(self, tmp_path: Path):
        f = tmp_path / "test.md"
        f.write_text(HEADED_CONTENT, encoding="utf-8")
        result = parse_markdown_file(f)
        assert result.has_canon_status is True
        assert result.layer == "Game Prep"

    def test_parses_directory_from_header(self, tmp_path: Path):
        f = tmp_path / "test.md"
        f.write_text(HEADED_CONTENT, encoding="utf-8")
        result = parse_markdown_file(f)
        assert result.intended_directory == "04_GAME PREP/Arc I/Greywatch/NPCs/"

    def test_empty_promotion_date_is_none(self, tmp_path: Path):
        f = tmp_path / "test.md"
        f.write_text(HEADED_CONTENT, encoding="utf-8")
        result = parse_markdown_file(f)
        assert result.promotion_date is None

    def test_populated_promotion_date(self, tmp_path: Path):
        f = tmp_path / "test.md"
        f.write_text(HEADED_WITH_PROMOTION, encoding="utf-8")
        result = parse_markdown_file(f)
        assert result.promotion_date == "2025-06-01"
        assert result.layer == "Canon"

    def test_file_without_header_returns_no_canon_status(self, tmp_path: Path):
        f = tmp_path / "legacy.md"
        f.write_text(UNHEADED_CONTENT, encoding="utf-8")
        result = parse_markdown_file(f)
        assert result.has_canon_status is False
        assert result.layer is None
        assert result.intended_directory is None
        assert result.promotion_date is None

    def test_unheaded_file_still_returns_raw_content(self, tmp_path: Path):
        f = tmp_path / "legacy.md"
        f.write_text(UNHEADED_CONTENT, encoding="utf-8")
        result = parse_markdown_file(f)
        assert "Legacy NPC" in result.raw_content

    def test_path_is_preserved(self, tmp_path: Path):
        f = tmp_path / "test.md"
        f.write_text(HEADED_CONTENT, encoding="utf-8")
        result = parse_markdown_file(f)
        assert result.path == f


class TestScanLayerDirectory:
    def test_finds_all_md_files(self, tmp_path: Path):
        for i in range(3):
            (tmp_path / f"file{i}.md").write_text(UNHEADED_CONTENT, encoding="utf-8")
        results = scan_layer_directory(tmp_path)
        assert len(results) == 3

    def test_ignores_non_md_files(self, tmp_path: Path):
        (tmp_path / "file.md").write_text(UNHEADED_CONTENT, encoding="utf-8")
        (tmp_path / "file.txt").write_text("not markdown", encoding="utf-8")
        (tmp_path / "file.json").write_text("{}", encoding="utf-8")
        results = scan_layer_directory(tmp_path)
        assert len(results) == 1

    def test_scans_subdirectories(self, tmp_path: Path):
        subdir = tmp_path / "NPCs"
        subdir.mkdir()
        (subdir / "npc.md").write_text(HEADED_CONTENT, encoding="utf-8")
        (tmp_path / "module.md").write_text(UNHEADED_CONTENT, encoding="utf-8")
        results = scan_layer_directory(tmp_path)
        assert len(results) == 2

    def test_nonexistent_directory_returns_empty(self, tmp_path: Path):
        nonexistent = tmp_path / "does_not_exist"
        results = scan_layer_directory(nonexistent)
        assert results == []

    def test_empty_directory_returns_empty(self, tmp_path: Path):
        results = scan_layer_directory(tmp_path)
        assert results == []
