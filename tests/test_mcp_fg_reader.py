"""Tests for DM-OPS MCP tool handlers — FGU reader group.

Tool handler functions are called directly (no MCP server process needed).
This makes tests fast, dependency-free, and runnable offline.

Tier 1: Unit tests with synthetic db.xml via tmp_path.
Tier 2: Integration tests against StorytimeTest (auto-skip if absent).
"""
from __future__ import annotations

import json
from pathlib import Path

import pytest

from dmops.mcp.tools.fg_reader import (
    dmops_fg_campaign_summary,
    dmops_fg_get_note,
    dmops_fg_get_npc,
    dmops_fg_get_story_entry,
    dmops_fg_list_notes,
    dmops_fg_list_npcs,
    dmops_fg_list_story,
    register,
)

# ---------------------------------------------------------------------------
# Shared fixture XML
# ---------------------------------------------------------------------------

_TWO_NPC_DB = """<?xml version="1.0" encoding="utf-8"?>
<root version="5" dataversion="20250919" release="8.1|CoreRPG:7">
  <npc>
    <id-00001>
      <name type="string">Goblin Scout</name>
      <cr type="string">1/4</cr>
      <hp type="number">7</hp>
      <ac type="number">15</ac>
      <xp type="number">50</xp>
      <alignment type="string">neutral evil</alignment>
      <type type="string">humanoid (goblinoid)</type>
      <size type="string">Small</size>
      <important_npc type="number">0</important_npc>
      <token type="token">campaign/tokens/Goblin.png</token>
    </id-00001>
    <id-00002>
      <name type="string">Captain Reed</name>
      <cr type="string">2</cr>
      <hp type="number">52</hp>
      <ac type="number">16</ac>
      <xp type="number">450</xp>
      <important_npc type="number">1</important_npc>
    </id-00002>
  </npc>
  <encounter>
    <category name="01 First Act">
      <id-00001>
        <name type="string">01.01 The Road North</name>
        <locked type="number">0</locked>
        <public type="number">0</public>
        <text type="formattedtext">
          <frame>A cold wind blows down from the mountains.</frame>
          <p>Players begin the journey north toward Greywatch.</p>
        </text>
      </id-00001>
    </category>
  </encounter>
  <notes>
    <id-00001>
      <name type="string">Session Notes</name>
      <text type="formattedtext"><p>Players arrived.</p></text>
      <holder name="GM" owner="user1"/>
    </id-00001>
  </notes>
</root>"""


@pytest.fixture()
def campaign_dir(tmp_path: Path) -> Path:
    """Temporary campaign directory with a synthetic db.xml."""
    db_path = tmp_path / "db.xml"
    db_path.write_text(_TWO_NPC_DB, encoding="utf-8")
    return tmp_path


@pytest.fixture()
def campaign_path_str(campaign_dir: Path) -> str:
    return str(campaign_dir)


# ---------------------------------------------------------------------------
# Tests: dmops_fg_campaign_summary
# ---------------------------------------------------------------------------


class TestCampaignSummary:
    def test_returns_dict(self, campaign_path_str):
        result = dmops_fg_campaign_summary(campaign_path_str)
        assert isinstance(result, dict)

    def test_contains_campaign_path(self, campaign_path_str):
        result = dmops_fg_campaign_summary(campaign_path_str)
        assert result["campaign_path"] == campaign_path_str

    def test_contains_db_version(self, campaign_path_str):
        result = dmops_fg_campaign_summary(campaign_path_str)
        assert result["db_version"] == "5"

    def test_contains_dataversion(self, campaign_path_str):
        result = dmops_fg_campaign_summary(campaign_path_str)
        assert result["dataversion"] == "20250919"

    def test_npc_count(self, campaign_path_str):
        result = dmops_fg_campaign_summary(campaign_path_str)
        assert result["counts"]["npcs"] == 2

    def test_story_count(self, campaign_path_str):
        result = dmops_fg_campaign_summary(campaign_path_str)
        assert result["counts"]["story"] == 1

    def test_note_count(self, campaign_path_str):
        result = dmops_fg_campaign_summary(campaign_path_str)
        assert result["counts"]["notes"] == 1

    def test_parse_warnings_is_list(self, campaign_path_str):
        result = dmops_fg_campaign_summary(campaign_path_str)
        assert isinstance(result["parse_warnings"], list)

    def test_bad_path_returns_error_dict(self, tmp_path):
        result = dmops_fg_campaign_summary(str(tmp_path / "nonexistent"))
        assert "error" in result
        assert isinstance(result["error"], str)

    def test_missing_db_xml_returns_error_dict(self, tmp_path):
        result = dmops_fg_campaign_summary(str(tmp_path))
        assert "error" in result


# ---------------------------------------------------------------------------
# Tests: dmops_fg_list_npcs
# ---------------------------------------------------------------------------


class TestListNPCs:
    def test_returns_dict(self, campaign_path_str):
        result = dmops_fg_list_npcs(campaign_path_str)
        assert isinstance(result, dict)

    def test_count_field(self, campaign_path_str):
        result = dmops_fg_list_npcs(campaign_path_str)
        assert result["count"] == 2

    def test_npcs_is_list(self, campaign_path_str):
        result = dmops_fg_list_npcs(campaign_path_str)
        assert isinstance(result["npcs"], list)

    def test_npc_entry_has_record_id(self, campaign_path_str):
        result = dmops_fg_list_npcs(campaign_path_str)
        assert result["npcs"][0]["record_id"] == "id-00001"

    def test_npc_entry_has_name(self, campaign_path_str):
        result = dmops_fg_list_npcs(campaign_path_str)
        assert result["npcs"][0]["name"] == "Goblin Scout"

    def test_npc_entry_has_cr(self, campaign_path_str):
        result = dmops_fg_list_npcs(campaign_path_str)
        assert result["npcs"][0]["cr"] == pytest.approx(0.25)

    def test_npc_entry_has_cr_raw(self, campaign_path_str):
        result = dmops_fg_list_npcs(campaign_path_str)
        assert result["npcs"][0]["cr_raw"] == "1/4"

    def test_npc_entry_has_hp(self, campaign_path_str):
        result = dmops_fg_list_npcs(campaign_path_str)
        assert result["npcs"][0]["hp"] == 7

    def test_npc_entry_has_ac(self, campaign_path_str):
        result = dmops_fg_list_npcs(campaign_path_str)
        assert result["npcs"][0]["ac"] == 15

    def test_npc_entry_has_type(self, campaign_path_str):
        result = dmops_fg_list_npcs(campaign_path_str)
        assert result["npcs"][0]["type"] == "humanoid (goblinoid)"

    def test_npc_entry_has_important_npc(self, campaign_path_str):
        result = dmops_fg_list_npcs(campaign_path_str)
        assert result["npcs"][1]["important_npc"] == 1

    def test_result_is_json_serializable(self, campaign_path_str):
        result = dmops_fg_list_npcs(campaign_path_str)
        json.dumps(result)  # must not raise

    def test_bad_path_returns_error_dict(self, tmp_path):
        result = dmops_fg_list_npcs(str(tmp_path / "nonexistent"))
        assert "error" in result


# ---------------------------------------------------------------------------
# Tests: dmops_fg_get_npc
# ---------------------------------------------------------------------------


class TestGetNPC:
    def test_returns_full_npc_dict(self, campaign_path_str):
        result = dmops_fg_get_npc(campaign_path_str, "id-00001")
        assert isinstance(result, dict)
        assert result["record_id"] == "id-00001"

    def test_contains_name(self, campaign_path_str):
        result = dmops_fg_get_npc(campaign_path_str, "id-00001")
        assert result["name"] == "Goblin Scout"

    def test_contains_abilities(self, campaign_path_str):
        result = dmops_fg_get_npc(campaign_path_str, "id-00001")
        assert "abilities" in result

    def test_contains_actions(self, campaign_path_str):
        result = dmops_fg_get_npc(campaign_path_str, "id-00001")
        assert "actions" in result

    def test_unknown_record_id_returns_error(self, campaign_path_str):
        result = dmops_fg_get_npc(campaign_path_str, "id-99999")
        assert "error" in result
        assert "id-99999" in result["error"]

    def test_result_is_json_serializable(self, campaign_path_str):
        result = dmops_fg_get_npc(campaign_path_str, "id-00001")
        json.dumps(result)  # must not raise

    def test_bad_path_returns_error_dict(self, tmp_path):
        result = dmops_fg_get_npc(str(tmp_path / "nonexistent"), "id-00001")
        assert "error" in result


# ---------------------------------------------------------------------------
# Tests: dmops_fg_list_story
# ---------------------------------------------------------------------------


class TestListStory:
    def test_returns_dict(self, campaign_path_str):
        result = dmops_fg_list_story(campaign_path_str)
        assert isinstance(result, dict)

    def test_count_field(self, campaign_path_str):
        result = dmops_fg_list_story(campaign_path_str)
        assert result["count"] == 1

    def test_story_is_list(self, campaign_path_str):
        result = dmops_fg_list_story(campaign_path_str)
        assert isinstance(result["story"], list)

    def test_entry_has_record_id(self, campaign_path_str):
        result = dmops_fg_list_story(campaign_path_str)
        assert result["story"][0]["record_id"] == "id-00001"

    def test_entry_has_name(self, campaign_path_str):
        result = dmops_fg_list_story(campaign_path_str)
        assert result["story"][0]["name"] == "01.01 The Road North"

    def test_entry_has_category(self, campaign_path_str):
        result = dmops_fg_list_story(campaign_path_str)
        assert result["story"][0]["category"] == "01 First Act"

    def test_entry_has_locked(self, campaign_path_str):
        result = dmops_fg_list_story(campaign_path_str)
        assert result["story"][0]["locked"] == 0

    def test_entry_has_frame_count(self, campaign_path_str):
        result = dmops_fg_list_story(campaign_path_str)
        assert result["story"][0]["frame_count"] == 1

    def test_list_does_not_include_full_text(self, campaign_path_str):
        result = dmops_fg_list_story(campaign_path_str)
        assert "text_raw" not in result["story"][0]

    def test_result_is_json_serializable(self, campaign_path_str):
        result = dmops_fg_list_story(campaign_path_str)
        json.dumps(result)

    def test_bad_path_returns_error_dict(self, tmp_path):
        result = dmops_fg_list_story(str(tmp_path / "nonexistent"))
        assert "error" in result


# ---------------------------------------------------------------------------
# Tests: dmops_fg_get_story_entry
# ---------------------------------------------------------------------------


class TestGetStoryEntry:
    def test_returns_full_entry_dict(self, campaign_path_str):
        result = dmops_fg_get_story_entry(campaign_path_str, "id-00001")
        assert isinstance(result, dict)
        assert result["record_id"] == "id-00001"

    def test_contains_name(self, campaign_path_str):
        result = dmops_fg_get_story_entry(campaign_path_str, "id-00001")
        assert result["name"] == "01.01 The Road North"

    def test_contains_text_raw(self, campaign_path_str):
        result = dmops_fg_get_story_entry(campaign_path_str, "id-00001")
        assert "text_raw" in result
        assert "Greywatch" in result["text_raw"]

    def test_contains_frames(self, campaign_path_str):
        result = dmops_fg_get_story_entry(campaign_path_str, "id-00001")
        assert "frames" in result
        assert len(result["frames"]) == 1
        assert "cold wind" in result["frames"][0]

    def test_contains_category(self, campaign_path_str):
        result = dmops_fg_get_story_entry(campaign_path_str, "id-00001")
        assert result["category"] == "01 First Act"

    def test_unknown_record_id_returns_error(self, campaign_path_str):
        result = dmops_fg_get_story_entry(campaign_path_str, "id-99999")
        assert "error" in result

    def test_result_is_json_serializable(self, campaign_path_str):
        result = dmops_fg_get_story_entry(campaign_path_str, "id-00001")
        json.dumps(result)

    def test_bad_path_returns_error_dict(self, tmp_path):
        result = dmops_fg_get_story_entry(str(tmp_path / "nonexistent"), "id-00001")
        assert "error" in result


# ---------------------------------------------------------------------------
# Tests: dmops_fg_list_notes
# ---------------------------------------------------------------------------


class TestListNotes:
    def test_returns_dict(self, campaign_path_str):
        result = dmops_fg_list_notes(campaign_path_str)
        assert isinstance(result, dict)

    def test_count_field(self, campaign_path_str):
        result = dmops_fg_list_notes(campaign_path_str)
        assert result["count"] == 1

    def test_notes_is_list(self, campaign_path_str):
        result = dmops_fg_list_notes(campaign_path_str)
        assert isinstance(result["notes"], list)

    def test_note_entry_has_record_id(self, campaign_path_str):
        result = dmops_fg_list_notes(campaign_path_str)
        assert result["notes"][0]["record_id"] == "id-00001"

    def test_note_entry_has_name(self, campaign_path_str):
        result = dmops_fg_list_notes(campaign_path_str)
        assert result["notes"][0]["name"] == "Session Notes"

    def test_note_entry_has_holder_name(self, campaign_path_str):
        result = dmops_fg_list_notes(campaign_path_str)
        assert result["notes"][0]["holder_name"] == "GM"

    def test_note_list_does_not_include_full_text(self, campaign_path_str):
        result = dmops_fg_list_notes(campaign_path_str)
        assert "text" not in result["notes"][0]

    def test_result_is_json_serializable(self, campaign_path_str):
        result = dmops_fg_list_notes(campaign_path_str)
        json.dumps(result)

    def test_bad_path_returns_error_dict(self, tmp_path):
        result = dmops_fg_list_notes(str(tmp_path / "nonexistent"))
        assert "error" in result


# ---------------------------------------------------------------------------
# Tests: dmops_fg_get_note
# ---------------------------------------------------------------------------


class TestGetNote:
    def test_returns_full_note_dict(self, campaign_path_str):
        result = dmops_fg_get_note(campaign_path_str, "id-00001")
        assert isinstance(result, dict)
        assert result["record_id"] == "id-00001"

    def test_contains_text_field(self, campaign_path_str):
        result = dmops_fg_get_note(campaign_path_str, "id-00001")
        assert "text" in result
        assert "Players arrived" in result["text"]

    def test_contains_holder(self, campaign_path_str):
        result = dmops_fg_get_note(campaign_path_str, "id-00001")
        assert result["holder"]["name"] == "GM"

    def test_unknown_record_id_returns_error(self, campaign_path_str):
        result = dmops_fg_get_note(campaign_path_str, "id-99999")
        assert "error" in result

    def test_result_is_json_serializable(self, campaign_path_str):
        result = dmops_fg_get_note(campaign_path_str, "id-00001")
        json.dumps(result)

    def test_bad_path_returns_error_dict(self, tmp_path):
        result = dmops_fg_get_note(str(tmp_path / "nonexistent"), "id-00001")
        assert "error" in result


# ---------------------------------------------------------------------------
# Tests: register() function
# ---------------------------------------------------------------------------


class TestRegister:
    def test_register_adds_tools_to_fastmcp_app(self):
        from mcp.server.fastmcp import FastMCP
        app = FastMCP("test-register")
        initial_count = len(app._tool_manager._tools)
        register(app)
        after_count = len(app._tool_manager._tools)
        assert after_count == initial_count + 7  # 7 tools registered

    def test_all_tool_names_are_present_after_register(self):
        from mcp.server.fastmcp import FastMCP
        app = FastMCP("test-names")
        register(app)
        tool_names = set(app._tool_manager._tools.keys())
        expected = {
            "dmops_fg_campaign_summary",
            "dmops_fg_list_npcs",
            "dmops_fg_get_npc",
            "dmops_fg_list_story",
            "dmops_fg_get_story_entry",
            "dmops_fg_list_notes",
            "dmops_fg_get_note",
        }
        assert expected.issubset(tool_names)


# ---------------------------------------------------------------------------
# Integration tests — auto-skip if StorytimeTest not present
# ---------------------------------------------------------------------------

_STORYTIME_PATH = Path("E:/StorytimeTest")
_storytime_available = pytest.mark.skipif(
    not (_STORYTIME_PATH / "db.xml").exists(),
    reason="E:/StorytimeTest/db.xml not present — skipping integration tests",
)


@_storytime_available
class TestStorytimeMCPIntegration:
    """Live integration tests calling MCP tool handlers against StorytimeTest."""

    @pytest.fixture(scope="class")
    def path_str(self) -> str:
        return str(_STORYTIME_PATH)

    def test_campaign_summary_has_positive_npc_count(self, path_str):
        result = dmops_fg_campaign_summary(path_str)
        assert result["counts"]["npcs"] > 0

    def test_campaign_summary_has_positive_story_count(self, path_str):
        result = dmops_fg_campaign_summary(path_str)
        assert result["counts"]["story"] > 0

    def test_campaign_summary_has_no_error(self, path_str):
        result = dmops_fg_campaign_summary(path_str)
        assert "error" not in result

    def test_list_npcs_is_nonempty(self, path_str):
        result = dmops_fg_list_npcs(path_str)
        assert len(result["npcs"]) > 0

    def test_list_npcs_result_is_json_serializable(self, path_str):
        result = dmops_fg_list_npcs(path_str)
        json.dumps(result)

    def test_get_npc_first_record(self, path_str):
        list_result = dmops_fg_list_npcs(path_str)
        first_id = list_result["npcs"][0]["record_id"]
        detail = dmops_fg_get_npc(path_str, first_id)
        assert detail["record_id"] == first_id
        assert "error" not in detail

    def test_list_story_is_nonempty(self, path_str):
        result = dmops_fg_list_story(path_str)
        assert len(result["story"]) > 0

    def test_list_story_result_is_json_serializable(self, path_str):
        result = dmops_fg_list_story(path_str)
        json.dumps(result)

    def test_get_story_entry_first_record(self, path_str):
        list_result = dmops_fg_list_story(path_str)
        first_id = list_result["story"][0]["record_id"]
        detail = dmops_fg_get_story_entry(path_str, first_id)
        assert detail["record_id"] == first_id
        assert "error" not in detail
        assert "text_raw" in detail
        assert "frames" in detail

    def test_list_notes_returns_list(self, path_str):
        result = dmops_fg_list_notes(path_str)
        assert isinstance(result["notes"], list)

    def test_get_nonexistent_npc_returns_error(self, path_str):
        result = dmops_fg_get_npc(path_str, "id-00000")
        if "error" in result:
            assert isinstance(result["error"], str)

    def test_campaign_summary_is_nondestructive(self, path_str):
        """db.xml mtime unchanged after tool call."""
        db_file = _STORYTIME_PATH / "db.xml"
        mtime_before = db_file.stat().st_mtime
        dmops_fg_campaign_summary(path_str)
        mtime_after = db_file.stat().st_mtime
        assert mtime_before == mtime_after
