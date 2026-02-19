"""Tests for FGUReader and FGU-native models.

Tier 1: Unit tests — inline XML fixtures, no filesystem dependency beyond tmp_path.
Tier 2: Integration tests — reads real StorytimeTest campaign, auto-skips if absent.

No API keys, no network, no FGU installation required for Tier 1.
"""
from __future__ import annotations

import xml.etree.ElementTree as ET
from pathlib import Path

import pytest

from dmops.vtt.fg.models import (
    FGUAbilities,
    FGUAbilityScore,
    FGUAction,
    FGUDatabase,
    FGUDatabaseMeta,
    FGUNoteHolder,
    FGUNoteRecord,
    FGUNPCRecord,
    FGUStoryEntry,
)
from dmops.vtt.fg.reader import (
    FGUReader,
    _is_id_element,
    _parse_cr,
    _read_formattedtext,
    _read_number,
    _read_string,
    _read_token,
)

# ---------------------------------------------------------------------------
# Fixture XML strings — self-contained
# ---------------------------------------------------------------------------

MINIMAL_DB = """<?xml version="1.0" encoding="utf-8"?>
<root version="5" dataversion="20250919" release="8.1|CoreRPG:7">
</root>"""

NPC_DB = """<?xml version="1.0" encoding="utf-8"?>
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
      <speed type="string">30 ft.</speed>
      <hd type="string">2d6</hd>
      <senses type="string">darkvision 60 ft.</senses>
      <languages type="string">Common, Goblin</languages>
      <damageimmunities type="string"></damageimmunities>
      <damageresistances type="string"></damageresistances>
      <conditionimmunities type="string"></conditionimmunities>
      <abilities>
        <strength><score type="number">8</score><bonus type="number">-1</bonus></strength>
        <dexterity><score type="number">14</score><bonus type="number">2</bonus></dexterity>
        <constitution><score type="number">10</score><bonus type="number">0</bonus></constitution>
        <intelligence><score type="number">10</score><bonus type="number">0</bonus></intelligence>
        <wisdom><score type="number">8</score><bonus type="number">-1</bonus></wisdom>
        <charisma><score type="number">8</score><bonus type="number">-1</bonus></charisma>
      </abilities>
      <actions>
        <id-00001>
          <name type="string">Scimitar</name>
          <desc type="string">Melee Weapon Attack: +4 to hit.</desc>
        </id-00001>
      </actions>
      <traits>
        <id-00001>
          <name type="string">Nimble Escape</name>
          <desc type="string">The goblin can take the Disengage or Hide action as a bonus action.</desc>
        </id-00001>
      </traits>
      <token type="token">campaign/tokens/Goblin.png</token>
      <text type="formattedtext"><p>A small, cunning creature.</p></text>
      <important_npc type="number">0</important_npc>
    </id-00001>
    <id-00002>
      <name type="string">Captain Harlon Reed</name>
      <cr type="string">2</cr>
      <hp type="number">52</hp>
      <ac type="number">16</ac>
      <xp type="number">450</xp>
      <important_npc type="number">1</important_npc>
    </id-00002>
  </npc>
</root>"""

# Story entries in the <encounter> section — flat layout (no category wrapper)
STORY_FLAT_DB = """<?xml version="1.0" encoding="utf-8"?>
<root version="5" dataversion="20250919" release="8.1|CoreRPG:7">
  <encounter>
    <id-00001>
      <name type="string">The Broken Bell</name>
      <locked type="number">0</locked>
      <public type="number">0</public>
      <text type="formattedtext">
        <frame>The village bell hangs silent, its rope frayed and forgotten.</frame>
        <p>GM note: The bell was silenced by the ghost three months ago.</p>
        <h>Investigation</h>
        <p>DC 12 Investigation reveals scratch marks on the tower floor.</p>
      </text>
    </id-00001>
  </encounter>
</root>"""

# Story entries wrapped in a <category> element
STORY_CATEGORISED_DB = """<?xml version="1.0" encoding="utf-8"?>
<root version="5" dataversion="20250919" release="8.1|CoreRPG:7">
  <encounter>
    <category name="01 First Act">
      <id-00001>
        <name type="string">01.01 The Road North</name>
        <locked type="number">1</locked>
        <public type="number">0</public>
        <text type="formattedtext">
          <frame>A cold wind blows down from the mountains.</frame>
          <frame>The road stretches ahead, silent and grey.</frame>
          <p>Players begin the journey.</p>
        </text>
      </id-00001>
      <id-00002>
        <name type="string">01.02 The Inn at Dusk</name>
        <locked type="number">0</locked>
        <text type="formattedtext">
          <p>The inn is warm but the patrons are wary.</p>
        </text>
      </id-00002>
    </category>
  </encounter>
</root>"""

NOTES_DB = """<?xml version="1.0" encoding="utf-8"?>
<root version="5" dataversion="20250919" release="8.1|CoreRPG:7">
  <notes>
    <id-00001>
      <name type="string">Session 1 Notes</name>
      <text type="formattedtext"><p>The players arrived at Greywatch.</p><p>They met Harlon.</p></text>
      <holder name="GM" owner="user1"/>
    </id-00001>
  </notes>
</root>"""

EMPTY_SECTIONS_DB = """<?xml version="1.0" encoding="utf-8"?>
<root version="5" dataversion="20250919" release="8.1|CoreRPG:7">
  <npc/>
  <encounter/>
  <notes/>
</root>"""

MALFORMED_NUMBERS_DB = """<?xml version="1.0" encoding="utf-8"?>
<root version="5" dataversion="20250919" release="8.1|CoreRPG:7">
  <npc>
    <id-00001>
      <name type="string">Broken Beast</name>
      <cr type="string">unknown</cr>
      <hp type="number">not_a_number</hp>
      <ac type="number"></ac>
    </id-00001>
  </npc>
</root>"""


# ---------------------------------------------------------------------------
# Helper: build a reader from inline XML using tmp_path
# ---------------------------------------------------------------------------


def _reader_from_xml(xml_str: str, tmp_path: Path) -> FGUReader:
    """Write XML to a temp db.xml and return an FGUReader pointed at it."""
    db_path = tmp_path / "db.xml"
    db_path.write_text(xml_str, encoding="utf-8")
    return FGUReader(campaign_path=tmp_path)


# ---------------------------------------------------------------------------
# Tests: module-level helper functions (pure unit — no files)
# ---------------------------------------------------------------------------


class TestHelpers:
    def test_is_id_element_valid_formats(self):
        assert _is_id_element("id-00001") is True
        assert _is_id_element("id-99999") is True
        assert _is_id_element("id-00000") is True

    def test_is_id_element_invalid_formats(self):
        assert _is_id_element("category") is False
        assert _is_id_element("npc") is False
        assert _is_id_element("id-1") is False        # too short
        assert _is_id_element("id-000001") is False   # too long
        assert _is_id_element("ID-00001") is False    # wrong case
        assert _is_id_element("") is False

    def test_parse_cr_integer_values(self):
        assert _parse_cr("0") == 0.0
        assert _parse_cr("1") == 1.0
        assert _parse_cr("20") == 20.0
        assert _parse_cr("30") == 30.0

    def test_parse_cr_fraction_one_half(self):
        assert _parse_cr("1/2") == pytest.approx(0.5)

    def test_parse_cr_fraction_one_quarter(self):
        assert _parse_cr("1/4") == pytest.approx(0.25)

    def test_parse_cr_fraction_one_eighth(self):
        assert _parse_cr("1/8") == pytest.approx(0.125)

    def test_parse_cr_empty_string(self):
        assert _parse_cr("") == 0.0

    def test_parse_cr_whitespace(self):
        assert _parse_cr("   ") == 0.0

    def test_parse_cr_unknown_string(self):
        assert _parse_cr("unknown") == 0.0
        assert _parse_cr("N/A") == 0.0

    def test_parse_cr_bad_fraction_zero_division(self):
        assert _parse_cr("1/0") == 0.0

    def test_parse_cr_bad_fraction_non_integer(self):
        assert _parse_cr("a/b") == 0.0

    def test_read_formattedtext_single_paragraph(self):
        xml_str = '<root><text type="formattedtext"><p>Hello world.</p></text></root>'
        el = ET.fromstring(xml_str)
        result = _read_formattedtext(el, "text")
        assert "<p>Hello world.</p>" in result

    def test_read_formattedtext_missing_element_returns_empty(self):
        el = ET.fromstring("<root></root>")
        assert _read_formattedtext(el, "text") == ""

    def test_read_formattedtext_preserves_nested_tags(self):
        xml_str = '<root><text type="formattedtext"><p><b>Bold</b> text.</p></text></root>'
        el = ET.fromstring(xml_str)
        result = _read_formattedtext(el, "text")
        assert "<b>Bold</b>" in result

    def test_read_formattedtext_multiple_paragraphs(self):
        xml_str = '<root><text type="formattedtext"><p>A</p><p>B</p></text></root>'
        el = ET.fromstring(xml_str)
        result = _read_formattedtext(el, "text")
        assert "<p>A</p>" in result
        assert "<p>B</p>" in result

    def test_read_string_normal(self):
        el = ET.fromstring('<root><name type="string">Goblin</name></root>')
        assert _read_string(el, "name") == "Goblin"

    def test_read_string_missing(self):
        el = ET.fromstring("<root></root>")
        assert _read_string(el, "name") == ""

    def test_read_number_normal(self):
        el = ET.fromstring('<root><hp type="number">42</hp></root>')
        assert _read_number(el, "hp") == 42

    def test_read_number_negative(self):
        el = ET.fromstring('<root><bonus type="number">-3</bonus></root>')
        assert _read_number(el, "bonus") == -3

    def test_read_number_missing(self):
        el = ET.fromstring("<root></root>")
        assert _read_number(el, "hp") == 0

    def test_read_number_non_integer(self):
        el = ET.fromstring('<root><hp type="number">bad</hp></root>')
        assert _read_number(el, "hp") == 0

    def test_read_token_normal(self):
        el = ET.fromstring('<root><token type="token">campaign/tokens/Goblin.png</token></root>')
        assert _read_token(el, "token") == "campaign/tokens/Goblin.png"

    def test_read_token_missing(self):
        el = ET.fromstring("<root></root>")
        assert _read_token(el, "token") == ""


# ---------------------------------------------------------------------------
# Tests: FGUReader construction
# ---------------------------------------------------------------------------


class TestFGUReaderConstruction:
    def test_raises_if_campaign_path_not_directory(self, tmp_path):
        fake_path = tmp_path / "nonexistent"
        with pytest.raises(FileNotFoundError, match="not a directory"):
            FGUReader(campaign_path=fake_path)

    def test_raises_if_db_xml_missing(self, tmp_path):
        with pytest.raises(FileNotFoundError, match="db.xml not found"):
            FGUReader(campaign_path=tmp_path)

    def test_db_path_property_returns_correct_path(self, tmp_path):
        (tmp_path / "db.xml").write_text(MINIMAL_DB, encoding="utf-8")
        reader = FGUReader(campaign_path=tmp_path)
        assert reader.db_path == tmp_path / "db.xml"

    def test_accepts_path_object(self, tmp_path):
        (tmp_path / "db.xml").write_text(MINIMAL_DB, encoding="utf-8")
        reader = FGUReader(campaign_path=tmp_path)
        assert reader.db_path.is_file()

    def test_accepts_string_path(self, tmp_path):
        (tmp_path / "db.xml").write_text(MINIMAL_DB, encoding="utf-8")
        reader = FGUReader(campaign_path=str(tmp_path))
        assert reader.db_path.is_file()


# ---------------------------------------------------------------------------
# Tests: metadata parsing
# ---------------------------------------------------------------------------


class TestMetaParsing:
    def test_meta_version(self, tmp_path):
        db = _reader_from_xml(MINIMAL_DB, tmp_path).read()
        assert db.meta.version == "5"

    def test_meta_dataversion(self, tmp_path):
        db = _reader_from_xml(MINIMAL_DB, tmp_path).read()
        assert db.meta.dataversion == "20250919"

    def test_meta_release(self, tmp_path):
        db = _reader_from_xml(MINIMAL_DB, tmp_path).read()
        assert db.meta.release == "8.1|CoreRPG:7"

    def test_meta_is_fgu_database_meta_type(self, tmp_path):
        db = _reader_from_xml(MINIMAL_DB, tmp_path).read()
        assert isinstance(db.meta, FGUDatabaseMeta)


# ---------------------------------------------------------------------------
# Tests: NPC section parsing
# ---------------------------------------------------------------------------


class TestNPCParsing:
    def test_returns_fgu_npc_record_instances(self, tmp_path):
        db = _reader_from_xml(NPC_DB, tmp_path).read()
        assert all(isinstance(n, FGUNPCRecord) for n in db.npcs)

    def test_npc_count(self, tmp_path):
        db = _reader_from_xml(NPC_DB, tmp_path).read()
        assert len(db.npcs) == 2

    def test_npc_record_ids(self, tmp_path):
        db = _reader_from_xml(NPC_DB, tmp_path).read()
        assert db.npcs[0].record_id == "id-00001"
        assert db.npcs[1].record_id == "id-00002"

    def test_npc_name(self, tmp_path):
        db = _reader_from_xml(NPC_DB, tmp_path).read()
        assert db.npcs[0].name == "Goblin Scout"

    def test_npc_cr_fraction_normalised_to_float(self, tmp_path):
        db = _reader_from_xml(NPC_DB, tmp_path).read()
        assert db.npcs[0].cr == pytest.approx(0.25)

    def test_npc_cr_raw_preserved(self, tmp_path):
        db = _reader_from_xml(NPC_DB, tmp_path).read()
        assert db.npcs[0].cr_raw == "1/4"

    def test_npc_cr_integer(self, tmp_path):
        db = _reader_from_xml(NPC_DB, tmp_path).read()
        assert db.npcs[1].cr == 2.0

    def test_npc_hp(self, tmp_path):
        db = _reader_from_xml(NPC_DB, tmp_path).read()
        assert db.npcs[0].hp == 7

    def test_npc_ac(self, tmp_path):
        db = _reader_from_xml(NPC_DB, tmp_path).read()
        assert db.npcs[0].ac == 15

    def test_npc_xp(self, tmp_path):
        db = _reader_from_xml(NPC_DB, tmp_path).read()
        assert db.npcs[0].xp == 50

    def test_npc_alignment(self, tmp_path):
        db = _reader_from_xml(NPC_DB, tmp_path).read()
        assert db.npcs[0].alignment == "neutral evil"

    def test_npc_type(self, tmp_path):
        db = _reader_from_xml(NPC_DB, tmp_path).read()
        assert db.npcs[0].type == "humanoid (goblinoid)"

    def test_npc_size(self, tmp_path):
        db = _reader_from_xml(NPC_DB, tmp_path).read()
        assert db.npcs[0].size == "Small"

    def test_npc_speed(self, tmp_path):
        db = _reader_from_xml(NPC_DB, tmp_path).read()
        assert db.npcs[0].speed == "30 ft."

    def test_npc_hd(self, tmp_path):
        db = _reader_from_xml(NPC_DB, tmp_path).read()
        assert db.npcs[0].hd == "2d6"

    def test_npc_senses(self, tmp_path):
        db = _reader_from_xml(NPC_DB, tmp_path).read()
        assert db.npcs[0].senses == "darkvision 60 ft."

    def test_npc_languages(self, tmp_path):
        db = _reader_from_xml(NPC_DB, tmp_path).read()
        assert db.npcs[0].languages == "Common, Goblin"

    def test_npc_token_path(self, tmp_path):
        db = _reader_from_xml(NPC_DB, tmp_path).read()
        assert db.npcs[0].token == "campaign/tokens/Goblin.png"

    def test_npc_important_npc_zero(self, tmp_path):
        db = _reader_from_xml(NPC_DB, tmp_path).read()
        assert db.npcs[0].important_npc == 0

    def test_npc_important_npc_one(self, tmp_path):
        db = _reader_from_xml(NPC_DB, tmp_path).read()
        assert db.npcs[1].important_npc == 1

    def test_npc_description_contains_markup(self, tmp_path):
        db = _reader_from_xml(NPC_DB, tmp_path).read()
        assert "<p>" in db.npcs[0].description
        assert "cunning creature" in db.npcs[0].description

    def test_npc_strength_score(self, tmp_path):
        db = _reader_from_xml(NPC_DB, tmp_path).read()
        assert db.npcs[0].abilities.strength.score == 8

    def test_npc_strength_bonus(self, tmp_path):
        db = _reader_from_xml(NPC_DB, tmp_path).read()
        assert db.npcs[0].abilities.strength.bonus == -1

    def test_npc_dexterity_score(self, tmp_path):
        db = _reader_from_xml(NPC_DB, tmp_path).read()
        assert db.npcs[0].abilities.dexterity.score == 14

    def test_npc_dexterity_bonus(self, tmp_path):
        db = _reader_from_xml(NPC_DB, tmp_path).read()
        assert db.npcs[0].abilities.dexterity.bonus == 2

    def test_npc_actions_count(self, tmp_path):
        db = _reader_from_xml(NPC_DB, tmp_path).read()
        assert len(db.npcs[0].actions) == 1

    def test_npc_action_name(self, tmp_path):
        db = _reader_from_xml(NPC_DB, tmp_path).read()
        assert db.npcs[0].actions[0].name == "Scimitar"

    def test_npc_action_desc(self, tmp_path):
        db = _reader_from_xml(NPC_DB, tmp_path).read()
        assert "Melee Weapon Attack" in db.npcs[0].actions[0].desc

    def test_npc_traits_count(self, tmp_path):
        db = _reader_from_xml(NPC_DB, tmp_path).read()
        assert len(db.npcs[0].traits) == 1

    def test_npc_trait_name(self, tmp_path):
        db = _reader_from_xml(NPC_DB, tmp_path).read()
        assert db.npcs[0].traits[0].name == "Nimble Escape"

    def test_npc_missing_optional_sections_default_to_empty(self, tmp_path):
        db = _reader_from_xml(NPC_DB, tmp_path).read()
        npc = db.npcs[1]  # Captain Harlon Reed — minimal fields
        assert npc.traits == []
        assert npc.reactions == []
        assert npc.legendary_actions == []
        assert npc.token == ""
        assert npc.description == ""

    def test_empty_npc_section_returns_empty_list(self, tmp_path):
        db = _reader_from_xml(EMPTY_SECTIONS_DB, tmp_path).read()
        assert db.npcs == []

    def test_absent_npc_section_returns_empty_list(self, tmp_path):
        db = _reader_from_xml(MINIMAL_DB, tmp_path).read()
        assert db.npcs == []


# ---------------------------------------------------------------------------
# Tests: defensive / malformed content
# ---------------------------------------------------------------------------


class TestDefensiveParsing:
    def test_malformed_hp_defaults_to_zero(self, tmp_path):
        db = _reader_from_xml(MALFORMED_NUMBERS_DB, tmp_path).read()
        assert db.npcs[0].hp == 0

    def test_empty_ac_defaults_to_zero(self, tmp_path):
        db = _reader_from_xml(MALFORMED_NUMBERS_DB, tmp_path).read()
        assert db.npcs[0].ac == 0

    def test_unknown_cr_string_defaults_to_zero_float(self, tmp_path):
        db = _reader_from_xml(MALFORMED_NUMBERS_DB, tmp_path).read()
        assert db.npcs[0].cr == 0.0

    def test_read_never_raises_for_malformed_content(self, tmp_path):
        db = _reader_from_xml(MALFORMED_NUMBERS_DB, tmp_path).read()
        assert isinstance(db, FGUDatabase)

    def test_parse_warnings_is_list(self, tmp_path):
        db = _reader_from_xml(NPC_DB, tmp_path).read()
        assert isinstance(db.parse_warnings, list)

    def test_clean_xml_has_no_parse_warnings(self, tmp_path):
        db = _reader_from_xml(NPC_DB, tmp_path).read()
        assert db.parse_warnings == []


# ---------------------------------------------------------------------------
# Tests: Story section — flat layout
# ---------------------------------------------------------------------------


class TestStoryFlatParsing:
    def test_story_count(self, tmp_path):
        db = _reader_from_xml(STORY_FLAT_DB, tmp_path).read()
        assert len(db.story) == 1

    def test_story_entry_type(self, tmp_path):
        db = _reader_from_xml(STORY_FLAT_DB, tmp_path).read()
        assert isinstance(db.story[0], FGUStoryEntry)

    def test_story_record_id(self, tmp_path):
        db = _reader_from_xml(STORY_FLAT_DB, tmp_path).read()
        assert db.story[0].record_id == "id-00001"

    def test_story_name(self, tmp_path):
        db = _reader_from_xml(STORY_FLAT_DB, tmp_path).read()
        assert db.story[0].name == "The Broken Bell"

    def test_story_locked_is_zero(self, tmp_path):
        db = _reader_from_xml(STORY_FLAT_DB, tmp_path).read()
        assert db.story[0].locked == 0

    def test_story_public_is_zero(self, tmp_path):
        db = _reader_from_xml(STORY_FLAT_DB, tmp_path).read()
        assert db.story[0].public == 0

    def test_story_category_empty_for_flat(self, tmp_path):
        db = _reader_from_xml(STORY_FLAT_DB, tmp_path).read()
        assert db.story[0].category == ""

    def test_story_frames_extracted(self, tmp_path):
        db = _reader_from_xml(STORY_FLAT_DB, tmp_path).read()
        assert len(db.story[0].frames) == 1
        assert "village bell" in db.story[0].frames[0]

    def test_story_text_raw_contains_markup(self, tmp_path):
        db = _reader_from_xml(STORY_FLAT_DB, tmp_path).read()
        assert "<frame>" in db.story[0].text_raw or "village bell" in db.story[0].text_raw

    def test_story_text_raw_contains_gm_note(self, tmp_path):
        db = _reader_from_xml(STORY_FLAT_DB, tmp_path).read()
        assert "GM note" in db.story[0].text_raw

    def test_empty_encounter_section_returns_empty_list(self, tmp_path):
        db = _reader_from_xml(EMPTY_SECTIONS_DB, tmp_path).read()
        assert db.story == []

    def test_absent_encounter_section_returns_empty_list(self, tmp_path):
        db = _reader_from_xml(MINIMAL_DB, tmp_path).read()
        assert db.story == []


# ---------------------------------------------------------------------------
# Tests: Story section — categorised layout
# ---------------------------------------------------------------------------


class TestStoryCategorisedParsing:
    def test_story_count_in_category(self, tmp_path):
        db = _reader_from_xml(STORY_CATEGORISED_DB, tmp_path).read()
        assert len(db.story) == 2

    def test_category_name_captured(self, tmp_path):
        db = _reader_from_xml(STORY_CATEGORISED_DB, tmp_path).read()
        assert db.story[0].category == "01 First Act"

    def test_category_applies_to_all_entries(self, tmp_path):
        db = _reader_from_xml(STORY_CATEGORISED_DB, tmp_path).read()
        assert all(e.category == "01 First Act" for e in db.story)

    def test_entry_inside_category_is_parsed(self, tmp_path):
        db = _reader_from_xml(STORY_CATEGORISED_DB, tmp_path).read()
        assert db.story[0].name == "01.01 The Road North"

    def test_second_entry_inside_category(self, tmp_path):
        db = _reader_from_xml(STORY_CATEGORISED_DB, tmp_path).read()
        assert db.story[1].name == "01.02 The Inn at Dusk"

    def test_locked_flag_is_one(self, tmp_path):
        db = _reader_from_xml(STORY_CATEGORISED_DB, tmp_path).read()
        assert db.story[0].locked == 1

    def test_multiple_frames_extracted(self, tmp_path):
        db = _reader_from_xml(STORY_CATEGORISED_DB, tmp_path).read()
        assert len(db.story[0].frames) == 2
        assert "cold wind" in db.story[0].frames[0]
        assert "road stretches" in db.story[0].frames[1]

    def test_entry_with_no_frame_has_empty_frames(self, tmp_path):
        db = _reader_from_xml(STORY_CATEGORISED_DB, tmp_path).read()
        assert db.story[1].frames == []


# ---------------------------------------------------------------------------
# Tests: Notes section
# ---------------------------------------------------------------------------


class TestNotesParsing:
    def test_note_count(self, tmp_path):
        db = _reader_from_xml(NOTES_DB, tmp_path).read()
        assert len(db.notes) == 1

    def test_note_type(self, tmp_path):
        db = _reader_from_xml(NOTES_DB, tmp_path).read()
        assert isinstance(db.notes[0], FGUNoteRecord)

    def test_note_record_id(self, tmp_path):
        db = _reader_from_xml(NOTES_DB, tmp_path).read()
        assert db.notes[0].record_id == "id-00001"

    def test_note_name(self, tmp_path):
        db = _reader_from_xml(NOTES_DB, tmp_path).read()
        assert db.notes[0].name == "Session 1 Notes"

    def test_note_text_contains_paragraphs(self, tmp_path):
        db = _reader_from_xml(NOTES_DB, tmp_path).read()
        assert "<p>" in db.notes[0].text

    def test_note_text_contains_expected_content(self, tmp_path):
        db = _reader_from_xml(NOTES_DB, tmp_path).read()
        assert "Greywatch" in db.notes[0].text

    def test_note_text_contains_second_paragraph(self, tmp_path):
        db = _reader_from_xml(NOTES_DB, tmp_path).read()
        assert "Harlon" in db.notes[0].text

    def test_note_holder_name(self, tmp_path):
        db = _reader_from_xml(NOTES_DB, tmp_path).read()
        assert db.notes[0].holder.name == "GM"

    def test_note_holder_owner(self, tmp_path):
        db = _reader_from_xml(NOTES_DB, tmp_path).read()
        assert db.notes[0].holder.owner == "user1"

    def test_empty_notes_section_returns_empty_list(self, tmp_path):
        db = _reader_from_xml(EMPTY_SECTIONS_DB, tmp_path).read()
        assert db.notes == []

    def test_absent_notes_section_returns_empty_list(self, tmp_path):
        db = _reader_from_xml(MINIMAL_DB, tmp_path).read()
        assert db.notes == []


# ---------------------------------------------------------------------------
# Tests: FGUDatabase overall structure
# ---------------------------------------------------------------------------


class TestFGUDatabaseStructure:
    def test_returns_fgu_database_instance(self, tmp_path):
        assert isinstance(_reader_from_xml(MINIMAL_DB, tmp_path).read(), FGUDatabase)

    def test_multiple_reads_are_independent(self, tmp_path):
        reader = _reader_from_xml(NPC_DB, tmp_path)
        db1 = reader.read()
        db2 = reader.read()
        assert len(db1.npcs) == len(db2.npcs)
        assert db1.parse_warnings == db2.parse_warnings

    def test_multiple_reads_do_not_accumulate_warnings(self, tmp_path):
        reader = _reader_from_xml(NPC_DB, tmp_path)
        reader.read()
        db2 = reader.read()
        assert db2.parse_warnings == []


# ---------------------------------------------------------------------------
# Integration tests — auto-skip if StorytimeTest not present
# ---------------------------------------------------------------------------


_STORYTIME_PATH = Path("E:/StorytimeTest")
_storytime_available = pytest.mark.skipif(
    not (_STORYTIME_PATH / "db.xml").exists(),
    reason="E:/StorytimeTest/db.xml not present — skipping integration tests",
)


@_storytime_available
class TestStorytimeIntegration:
    """Live integration tests against the real StorytimeTest campaign."""

    @pytest.fixture(scope="class")
    def storytime_db(self):
        reader = FGUReader(campaign_path=_STORYTIME_PATH)
        return reader.read()

    def test_meta_version_is_five(self, storytime_db):
        assert storytime_db.meta.version == "5"

    def test_dataversion_is_nonempty(self, storytime_db):
        assert storytime_db.meta.dataversion != ""

    def test_has_at_least_one_npc(self, storytime_db):
        assert len(storytime_db.npcs) > 0

    def test_all_npcs_have_record_ids(self, storytime_db):
        for npc in storytime_db.npcs:
            assert npc.record_id.startswith("id-")

    def test_all_npc_names_are_strings(self, storytime_db):
        for npc in storytime_db.npcs:
            assert isinstance(npc.name, str)

    def test_all_npc_cr_values_are_valid_floats(self, storytime_db):
        for npc in storytime_db.npcs:
            assert isinstance(npc.cr, float)
            assert npc.cr >= 0.0

    def test_all_npc_hp_values_are_nonnegative(self, storytime_db):
        for npc in storytime_db.npcs:
            assert npc.hp >= 0

    def test_all_npc_ac_values_are_nonnegative(self, storytime_db):
        for npc in storytime_db.npcs:
            assert npc.ac >= 0

    def test_important_npc_flag_is_zero_or_one(self, storytime_db):
        for npc in storytime_db.npcs:
            assert npc.important_npc in (0, 1)

    def test_story_is_a_list(self, storytime_db):
        assert isinstance(storytime_db.story, list)

    def test_has_at_least_one_story_entry(self, storytime_db):
        assert len(storytime_db.story) > 0

    def test_all_story_entries_have_record_ids(self, storytime_db):
        for entry in storytime_db.story:
            assert entry.record_id.startswith("id-")

    def test_all_story_entry_names_are_strings(self, storytime_db):
        for entry in storytime_db.story:
            assert isinstance(entry.name, str)

    def test_all_story_entry_frames_are_lists(self, storytime_db):
        for entry in storytime_db.story:
            assert isinstance(entry.frames, list)

    def test_notes_is_a_list(self, storytime_db):
        assert isinstance(storytime_db.notes, list)

    def test_all_note_names_are_strings(self, storytime_db):
        for note in storytime_db.notes:
            assert isinstance(note.name, str)

    def test_parse_warnings_is_list(self, storytime_db):
        assert isinstance(storytime_db.parse_warnings, list)

    def test_reader_is_nondestructive(self):
        """Verify db.xml mtime is unchanged after reading."""
        db_file = _STORYTIME_PATH / "db.xml"
        mtime_before = db_file.stat().st_mtime
        FGUReader(campaign_path=_STORYTIME_PATH).read()
        mtime_after = db_file.stat().st_mtime
        assert mtime_before == mtime_after
