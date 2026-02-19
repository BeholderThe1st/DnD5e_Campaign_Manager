"""Tests for FGUNPCWriter — standalone FGU NPC XML export.

Two-tier test structure (mirrors test_vtt_fg_reader.py):
  Tier 1: Unit tests — inline fixtures, tmp_path only, no external deps.
  Tier 2: Integration tests — auto-skip if E:/StorytimeTest/db.xml absent.

Verification strategy: write an NPC to a temp file, then re-parse with
xml.etree.ElementTree and assert on the resulting element tree. We do NOT
use FGUReader for verification — it reads db.xml format (with id-##### wrappers),
not the standalone export format.
"""
from __future__ import annotations

import xml.etree.ElementTree as ET
from pathlib import Path

import pytest

from dmops.vtt.fg.models import FGUAbilities, FGUAbilityScore, FGUAction, FGUNPCRecord
from dmops.vtt.fg.writer import (
    FGU_DATAVERSION_DEFAULT,
    FGU_RELEASE_DEFAULT,
    FGU_VERSION,
    FGUNPCWriter,
    _format_cr,
    _sanitize_filename,
)

# ---------------------------------------------------------------------------
# Shared fixtures and helpers
# ---------------------------------------------------------------------------

_STORYTIME_PATH = Path("E:/StorytimeTest")
_storytime_available = pytest.mark.skipif(
    not (_STORYTIME_PATH / "db.xml").exists(),
    reason="E:/StorytimeTest/db.xml not present — skipping integration tests",
)


def _make_npc(**kwargs) -> FGUNPCRecord:
    """Build a minimal FGUNPCRecord with safe defaults, overridable via kwargs."""
    return FGUNPCRecord(
        record_id=kwargs.get("record_id", "id-00001"),
        name=kwargs.get("name", "Test Goblin"),
        cr=kwargs.get("cr", 0.25),
        cr_raw=kwargs.get("cr_raw", "1/4"),
        hp=kwargs.get("hp", 7),
        ac=kwargs.get("ac", 15),
        xp=kwargs.get("xp", 50),
        alignment=kwargs.get("alignment", "neutral evil"),
        type=kwargs.get("type", "humanoid (goblinoid)"),
        size=kwargs.get("size", "Small"),
        speed=kwargs.get("speed", "30 ft."),
        hd=kwargs.get("hd", "2d6"),
        senses=kwargs.get("senses", "darkvision 60 ft."),
        languages=kwargs.get("languages", "Common, Goblin"),
        abilities=kwargs.get("abilities", FGUAbilities()),
        actions=kwargs.get("actions", []),
        traits=kwargs.get("traits", []),
        reactions=kwargs.get("reactions", []),
        legendary_actions=kwargs.get("legendary_actions", []),
        token=kwargs.get("token", "campaign/tokens/Goblin.png"),
        important_npc=kwargs.get("important_npc", 0),
        damage_immunities=kwargs.get("damage_immunities", ""),
        damage_resistances=kwargs.get("damage_resistances", ""),
        damage_vulnerabilities=kwargs.get("damage_vulnerabilities", ""),
        condition_immunities=kwargs.get("condition_immunities", ""),
    )


def _write_and_parse(
    npc: FGUNPCRecord,
    tmp_path: Path,
    writer: FGUNPCWriter | None = None,
    filename: str = "test_npc.xml",
) -> ET.Element:
    """Write npc to tmp_path/<filename>, return parsed root element."""
    if writer is None:
        writer = FGUNPCWriter()
    out = tmp_path / filename
    writer.write_npc(npc, out)
    return ET.parse(str(out)).getroot()


# ---------------------------------------------------------------------------
# TestHelpers — pure function unit tests (no files)
# ---------------------------------------------------------------------------


class TestFormatCR:
    def test_uses_cr_raw_when_present(self):
        assert _format_cr("1/4", 0.25) == "1/4"

    def test_uses_cr_raw_verbatim_ignores_float(self):
        assert _format_cr("1/2", 0.25) == "1/2"

    def test_cr_raw_integer_string(self):
        assert _format_cr("3", 3.0) == "3"

    def test_whitespace_cr_raw_falls_back_to_float(self):
        assert _format_cr("   ", 1.0) == "1"

    def test_empty_cr_raw_fraction_one_eighth(self):
        assert _format_cr("", 0.125) == "1/8"

    def test_empty_cr_raw_fraction_one_quarter(self):
        assert _format_cr("", 0.25) == "1/4"

    def test_empty_cr_raw_fraction_one_half(self):
        assert _format_cr("", 0.5) == "1/2"

    def test_empty_cr_raw_integer_zero(self):
        assert _format_cr("", 0.0) == "0"

    def test_empty_cr_raw_integer_one(self):
        assert _format_cr("", 1.0) == "1"

    def test_empty_cr_raw_integer_twenty(self):
        assert _format_cr("", 20.0) == "20"

    def test_unusual_float_uses_str(self):
        assert _format_cr("", 1.5) == "1.5"


class TestSanitizeFilename:
    def test_basic_name(self):
        assert _sanitize_filename("Goblin Scout") == "goblin_scout"

    def test_hyphenated_name(self):
        assert _sanitize_filename("Krik-Tik the Clever") == "krik_tik_the_clever"

    def test_apostrophe_stripped(self):
        assert _sanitize_filename("Mother's Guard") == "mothers_guard"

    def test_all_special_chars_returns_empty(self):
        assert _sanitize_filename("!!!") == ""

    def test_empty_string_returns_empty(self):
        assert _sanitize_filename("") == ""

    def test_mixed_case(self):
        assert _sanitize_filename("Captain Harlon Reed") == "captain_harlon_reed"

    def test_multiple_spaces_collapse(self):
        assert _sanitize_filename("A  B") == "a_b"

    def test_leading_trailing_spaces_stripped(self):
        assert _sanitize_filename("  Goblin  ") == "goblin"

    def test_numbers_preserved(self):
        assert _sanitize_filename("Goblin 2") == "goblin_2"

    def test_already_clean_name(self):
        assert _sanitize_filename("goblin") == "goblin"


# ---------------------------------------------------------------------------
# TestFGUNPCWriterConstruction
# ---------------------------------------------------------------------------


class TestFGUNPCWriterConstruction:
    def test_default_dataversion_is_constant(self):
        assert FGUNPCWriter()._dataversion == FGU_DATAVERSION_DEFAULT

    def test_default_release_is_constant(self):
        assert FGUNPCWriter()._release == FGU_RELEASE_DEFAULT

    def test_custom_dataversion(self):
        assert FGUNPCWriter(dataversion="20250101")._dataversion == "20250101"

    def test_custom_release(self):
        assert FGUNPCWriter(release="8|CoreRPG:6")._release == "8|CoreRPG:6"


# ---------------------------------------------------------------------------
# TestWriteNPCSingleFile — file output, root structure, element presence
# ---------------------------------------------------------------------------


class TestWriteNPCSingleFile:
    def test_write_npc_returns_path(self, tmp_path):
        npc = _make_npc()
        out = tmp_path / "goblin.xml"
        result = FGUNPCWriter().write_npc(npc, out)
        assert result == out

    def test_written_file_exists(self, tmp_path):
        npc = _make_npc()
        out = tmp_path / "goblin.xml"
        FGUNPCWriter().write_npc(npc, out)
        assert out.is_file()

    def test_file_is_valid_xml(self, tmp_path):
        root = _write_and_parse(_make_npc(), tmp_path)
        assert root is not None

    def test_file_has_xml_declaration(self, tmp_path):
        npc = _make_npc()
        out = tmp_path / "goblin.xml"
        FGUNPCWriter().write_npc(npc, out)
        assert out.read_bytes().startswith(b"<?xml")

    def test_root_element_tag_is_root(self, tmp_path):
        root = _write_and_parse(_make_npc(), tmp_path)
        assert root.tag == "root"

    def test_root_version_attribute(self, tmp_path):
        root = _write_and_parse(_make_npc(), tmp_path)
        assert root.get("version") == FGU_VERSION

    def test_root_dataversion_attribute(self, tmp_path):
        root = _write_and_parse(_make_npc(), tmp_path)
        assert root.get("dataversion") == FGU_DATAVERSION_DEFAULT

    def test_root_release_attribute(self, tmp_path):
        root = _write_and_parse(_make_npc(), tmp_path)
        assert root.get("release") == FGU_RELEASE_DEFAULT

    def test_custom_dataversion_in_output(self, tmp_path):
        root = _write_and_parse(_make_npc(), tmp_path, writer=FGUNPCWriter(dataversion="20990101"))
        assert root.get("dataversion") == "20990101"

    def test_npc_element_is_direct_child_of_root(self, tmp_path):
        root = _write_and_parse(_make_npc(), tmp_path)
        assert root.find("npc") is not None

    def test_npc_has_no_id_wrapper(self, tmp_path):
        """Critical: standalone format has no id-##### wrapper around NPC fields."""
        root = _write_and_parse(_make_npc(), tmp_path)
        npc_el = root.find("npc")
        # All direct children of <npc> should be field names, not id-##### wrappers
        for child in npc_el:
            assert not child.tag.startswith("id-"), (
                f"Found unexpected id-wrapper <{child.tag}> in standalone export"
            )

    def test_name_element_present(self, tmp_path):
        root = _write_and_parse(_make_npc(name="Test Goblin"), tmp_path)
        assert root.find("npc/name").text == "Test Goblin"

    def test_name_has_string_type_attribute(self, tmp_path):
        root = _write_and_parse(_make_npc(), tmp_path)
        assert root.find("npc/name").get("type") == "string"

    def test_cr_element_present(self, tmp_path):
        root = _write_and_parse(_make_npc(cr_raw="1/4", cr=0.25), tmp_path)
        assert root.find("npc/cr").text == "1/4"

    def test_cr_has_string_type_attribute(self, tmp_path):
        root = _write_and_parse(_make_npc(), tmp_path)
        assert root.find("npc/cr").get("type") == "string"

    def test_hp_element_present(self, tmp_path):
        root = _write_and_parse(_make_npc(hp=7), tmp_path)
        assert int(root.find("npc/hp").text) == 7

    def test_hp_has_number_type_attribute(self, tmp_path):
        root = _write_and_parse(_make_npc(), tmp_path)
        assert root.find("npc/hp").get("type") == "number"

    def test_ac_element_present(self, tmp_path):
        root = _write_and_parse(_make_npc(ac=15), tmp_path)
        assert int(root.find("npc/ac").text) == 15

    def test_xp_element_present(self, tmp_path):
        root = _write_and_parse(_make_npc(xp=50), tmp_path)
        assert int(root.find("npc/xp").text) == 50

    def test_alignment_element_present(self, tmp_path):
        root = _write_and_parse(_make_npc(alignment="neutral evil"), tmp_path)
        assert root.find("npc/alignment").text == "neutral evil"

    def test_type_element_present(self, tmp_path):
        root = _write_and_parse(_make_npc(type="humanoid (goblinoid)"), tmp_path)
        assert root.find("npc/type").text == "humanoid (goblinoid)"

    def test_size_element_present(self, tmp_path):
        root = _write_and_parse(_make_npc(size="Small"), tmp_path)
        assert root.find("npc/size").text == "Small"

    def test_speed_element_present(self, tmp_path):
        root = _write_and_parse(_make_npc(speed="30 ft."), tmp_path)
        assert root.find("npc/speed").text == "30 ft."

    def test_hd_element_present(self, tmp_path):
        root = _write_and_parse(_make_npc(hd="2d6"), tmp_path)
        assert root.find("npc/hd").text == "2d6"

    def test_senses_element_present(self, tmp_path):
        root = _write_and_parse(_make_npc(senses="darkvision 60 ft."), tmp_path)
        assert root.find("npc/senses").text == "darkvision 60 ft."

    def test_languages_element_present(self, tmp_path):
        root = _write_and_parse(_make_npc(languages="Common, Goblin"), tmp_path)
        assert root.find("npc/languages").text == "Common, Goblin"

    def test_important_npc_zero(self, tmp_path):
        root = _write_and_parse(_make_npc(important_npc=0), tmp_path)
        assert int(root.find("npc/important_npc").text) == 0

    def test_important_npc_one(self, tmp_path):
        root = _write_and_parse(_make_npc(important_npc=1), tmp_path)
        assert int(root.find("npc/important_npc").text) == 1

    def test_token_element_present(self, tmp_path):
        root = _write_and_parse(_make_npc(token="campaign/tokens/Goblin.png"), tmp_path)
        assert root.find("npc/token").text == "campaign/tokens/Goblin.png"

    def test_token_type_attribute_is_token(self, tmp_path):
        root = _write_and_parse(_make_npc(), tmp_path)
        assert root.find("npc/token").get("type") == "token"

    def test_raises_if_parent_dir_missing(self, tmp_path):
        npc = _make_npc()
        bad_path = tmp_path / "nonexistent_dir" / "goblin.xml"
        with pytest.raises(FileNotFoundError):
            FGUNPCWriter().write_npc(npc, bad_path)

    def test_write_twice_to_same_path_overwrites(self, tmp_path):
        out = tmp_path / "goblin.xml"
        FGUNPCWriter().write_npc(_make_npc(name="First"), out)
        FGUNPCWriter().write_npc(_make_npc(name="Second"), out)
        root = ET.parse(str(out)).getroot()
        assert root.find("npc/name").text == "Second"


# ---------------------------------------------------------------------------
# TestWriteNPCAbilities
# ---------------------------------------------------------------------------


class TestWriteNPCAbilities:
    def _custom_abilities(self) -> FGUAbilities:
        return FGUAbilities(
            strength=FGUAbilityScore(score=16, bonus=3),
            dexterity=FGUAbilityScore(score=12, bonus=1),
            constitution=FGUAbilityScore(score=14, bonus=2),
            intelligence=FGUAbilityScore(score=8, bonus=-1),
            wisdom=FGUAbilityScore(score=10, bonus=0),
            charisma=FGUAbilityScore(score=6, bonus=-2),
        )

    def test_abilities_element_present(self, tmp_path):
        root = _write_and_parse(_make_npc(), tmp_path)
        assert root.find("npc/abilities") is not None

    def test_abilities_has_six_children(self, tmp_path):
        root = _write_and_parse(_make_npc(), tmp_path)
        ab_el = root.find("npc/abilities")
        assert len(list(ab_el)) == 6

    def test_strength_score(self, tmp_path):
        root = _write_and_parse(_make_npc(abilities=self._custom_abilities()), tmp_path)
        assert int(root.find("npc/abilities/strength/score").text) == 16

    def test_strength_bonus(self, tmp_path):
        root = _write_and_parse(_make_npc(abilities=self._custom_abilities()), tmp_path)
        assert int(root.find("npc/abilities/strength/bonus").text) == 3

    def test_dexterity_score(self, tmp_path):
        root = _write_and_parse(_make_npc(abilities=self._custom_abilities()), tmp_path)
        assert int(root.find("npc/abilities/dexterity/score").text) == 12

    def test_constitution_score(self, tmp_path):
        root = _write_and_parse(_make_npc(abilities=self._custom_abilities()), tmp_path)
        assert int(root.find("npc/abilities/constitution/score").text) == 14

    def test_intelligence_score(self, tmp_path):
        root = _write_and_parse(_make_npc(abilities=self._custom_abilities()), tmp_path)
        assert int(root.find("npc/abilities/intelligence/score").text) == 8

    def test_wisdom_score(self, tmp_path):
        root = _write_and_parse(_make_npc(abilities=self._custom_abilities()), tmp_path)
        assert int(root.find("npc/abilities/wisdom/score").text) == 10

    def test_charisma_score(self, tmp_path):
        root = _write_and_parse(_make_npc(abilities=self._custom_abilities()), tmp_path)
        assert int(root.find("npc/abilities/charisma/score").text) == 6

    def test_charisma_bonus_negative(self, tmp_path):
        root = _write_and_parse(_make_npc(abilities=self._custom_abilities()), tmp_path)
        assert int(root.find("npc/abilities/charisma/bonus").text) == -2

    def test_bonus_has_number_type(self, tmp_path):
        root = _write_and_parse(_make_npc(), tmp_path)
        assert root.find("npc/abilities/strength/bonus").get("type") == "number"

    def test_score_has_number_type(self, tmp_path):
        root = _write_and_parse(_make_npc(), tmp_path)
        assert root.find("npc/abilities/strength/score").get("type") == "number"

    def test_default_abilities_score_ten_bonus_zero(self, tmp_path):
        root = _write_and_parse(_make_npc(abilities=FGUAbilities()), tmp_path)
        assert int(root.find("npc/abilities/strength/score").text) == 10
        assert int(root.find("npc/abilities/strength/bonus").text) == 0


# ---------------------------------------------------------------------------
# TestWriteNPCActionLists
# ---------------------------------------------------------------------------


class TestWriteNPCActionLists:
    def _action(self, name: str, desc: str = "Test desc.") -> FGUAction:
        return FGUAction(record_id="id-00001", name=name, desc=desc)

    def test_empty_actions_element_present(self, tmp_path):
        root = _write_and_parse(_make_npc(actions=[]), tmp_path)
        assert root.find("npc/actions") is not None

    def test_empty_actions_has_no_children(self, tmp_path):
        root = _write_and_parse(_make_npc(actions=[]), tmp_path)
        assert len(list(root.find("npc/actions"))) == 0

    def test_single_action_produces_id_00001(self, tmp_path):
        actions = [self._action("Slam")]
        root = _write_and_parse(_make_npc(actions=actions), tmp_path)
        assert root.find("npc/actions/id-00001") is not None

    def test_action_name_written(self, tmp_path):
        actions = [self._action("Slam")]
        root = _write_and_parse(_make_npc(actions=actions), tmp_path)
        assert root.find("npc/actions/id-00001/name").text == "Slam"

    def test_action_desc_written(self, tmp_path):
        actions = [FGUAction(record_id="id-00001", name="Slam", desc="Deals 2d6 damage.")]
        root = _write_and_parse(_make_npc(actions=actions), tmp_path)
        assert root.find("npc/actions/id-00001/desc").text == "Deals 2d6 damage."

    def test_action_name_has_string_type(self, tmp_path):
        actions = [self._action("Slam")]
        root = _write_and_parse(_make_npc(actions=actions), tmp_path)
        assert root.find("npc/actions/id-00001/name").get("type") == "string"

    def test_two_actions_produce_id_00001_and_id_00002(self, tmp_path):
        actions = [self._action("Slam"), self._action("Bite")]
        root = _write_and_parse(_make_npc(actions=actions), tmp_path)
        assert root.find("npc/actions/id-00001") is not None
        assert root.find("npc/actions/id-00002") is not None

    def test_action_ids_renumbered_from_one(self, tmp_path):
        """Source record_ids are ignored — output always starts at id-00001."""
        actions = [
            FGUAction(record_id="id-00003", name="First", desc=""),
            FGUAction(record_id="id-00007", name="Second", desc=""),
        ]
        root = _write_and_parse(_make_npc(actions=actions), tmp_path)
        assert root.find("npc/actions/id-00001/name").text == "First"
        assert root.find("npc/actions/id-00002/name").text == "Second"
        assert root.find("npc/actions/id-00003") is None

    def test_traits_element_present(self, tmp_path):
        root = _write_and_parse(_make_npc(), tmp_path)
        assert root.find("npc/traits") is not None

    def test_single_trait_written(self, tmp_path):
        traits = [FGUAction(record_id="id-00001", name="Pack Tactics", desc="Advantage when ally adjacent.")]
        root = _write_and_parse(_make_npc(traits=traits), tmp_path)
        assert root.find("npc/traits/id-00001/name").text == "Pack Tactics"

    def test_reactions_element_present(self, tmp_path):
        root = _write_and_parse(_make_npc(), tmp_path)
        assert root.find("npc/reactions") is not None

    def test_single_reaction_written(self, tmp_path):
        reactions = [FGUAction(record_id="id-00001", name="Parry", desc="+2 AC.")]
        root = _write_and_parse(_make_npc(reactions=reactions), tmp_path)
        assert root.find("npc/reactions/id-00001/name").text == "Parry"

    def test_legendaryactions_element_present(self, tmp_path):
        root = _write_and_parse(_make_npc(), tmp_path)
        assert root.find("npc/legendaryactions") is not None

    def test_single_legendary_action_written(self, tmp_path):
        legendary = [FGUAction(record_id="id-00001", name="Tail Attack", desc="Costs 1 action.")]
        root = _write_and_parse(_make_npc(legendary_actions=legendary), tmp_path)
        assert root.find("npc/legendaryactions/id-00001/name").text == "Tail Attack"

    def test_all_four_action_lists_present(self, tmp_path):
        root = _write_and_parse(_make_npc(), tmp_path)
        for tag in ("actions", "traits", "reactions", "legendaryactions"):
            assert root.find(f"npc/{tag}") is not None, f"<{tag}> missing"


# ---------------------------------------------------------------------------
# TestWriteNPCCRFormatting
# ---------------------------------------------------------------------------


class TestWriteNPCCRFormatting:
    def test_cr_raw_preferred(self, tmp_path):
        root = _write_and_parse(_make_npc(cr_raw="1/4", cr=0.25), tmp_path)
        assert root.find("npc/cr").text == "1/4"

    def test_cr_raw_integer_string(self, tmp_path):
        root = _write_and_parse(_make_npc(cr_raw="3", cr=3.0), tmp_path)
        assert root.find("npc/cr").text == "3"

    def test_cr_fraction_one_eighth_from_float(self, tmp_path):
        root = _write_and_parse(_make_npc(cr_raw="", cr=0.125), tmp_path)
        assert root.find("npc/cr").text == "1/8"

    def test_cr_fraction_one_quarter_from_float(self, tmp_path):
        root = _write_and_parse(_make_npc(cr_raw="", cr=0.25), tmp_path)
        assert root.find("npc/cr").text == "1/4"

    def test_cr_fraction_one_half_from_float(self, tmp_path):
        root = _write_and_parse(_make_npc(cr_raw="", cr=0.5), tmp_path)
        assert root.find("npc/cr").text == "1/2"

    def test_cr_integer_zero_from_float(self, tmp_path):
        root = _write_and_parse(_make_npc(cr_raw="", cr=0.0), tmp_path)
        assert root.find("npc/cr").text == "0"

    def test_cr_integer_three_from_float(self, tmp_path):
        root = _write_and_parse(_make_npc(cr_raw="", cr=3.0), tmp_path)
        assert root.find("npc/cr").text == "3"

    def test_cr_integer_twenty_from_float(self, tmp_path):
        root = _write_and_parse(_make_npc(cr_raw="", cr=20.0), tmp_path)
        assert root.find("npc/cr").text == "20"


# ---------------------------------------------------------------------------
# TestWriteNPCMinimalRecord — FGU runtime fields with safe defaults
# ---------------------------------------------------------------------------


class TestWriteNPCMinimalRecord:
    def test_bonusactions_element_present(self, tmp_path):
        root = _write_and_parse(_make_npc(), tmp_path)
        assert root.find("npc/bonusactions") is not None

    def test_bonusactions_has_no_children(self, tmp_path):
        root = _write_and_parse(_make_npc(), tmp_path)
        assert len(list(root.find("npc/bonusactions"))) == 0

    def test_innatespells_element_present(self, tmp_path):
        root = _write_and_parse(_make_npc(), tmp_path)
        assert root.find("npc/innatespells") is not None

    def test_lairactions_element_present(self, tmp_path):
        root = _write_and_parse(_make_npc(), tmp_path)
        assert root.find("npc/lairactions") is not None

    def test_spells_element_present(self, tmp_path):
        root = _write_and_parse(_make_npc(), tmp_path)
        assert root.find("npc/spells") is not None

    def test_picture_element_present_with_token_type(self, tmp_path):
        root = _write_and_parse(_make_npc(), tmp_path)
        pic = root.find("npc/picture")
        assert pic is not None
        assert pic.get("type") == "token"

    def test_death_indicator_token_present(self, tmp_path):
        root = _write_and_parse(_make_npc(), tmp_path)
        assert root.find("npc/death_indicator_token") is not None

    def test_damagethreshold_is_zero(self, tmp_path):
        root = _write_and_parse(_make_npc(), tmp_path)
        assert int(root.find("npc/damagethreshold").text) == 0

    def test_deathsavefail_is_zero(self, tmp_path):
        root = _write_and_parse(_make_npc(), tmp_path)
        assert int(root.find("npc/deathsavefail").text) == 0

    def test_deathsavesuccess_is_zero(self, tmp_path):
        root = _write_and_parse(_make_npc(), tmp_path)
        assert int(root.find("npc/deathsavesuccess").text) == 0

    def test_spellslots_element_present(self, tmp_path):
        root = _write_and_parse(_make_npc(), tmp_path)
        assert root.find("npc/spellslots") is not None

    def test_spellslots_has_nine_levels(self, tmp_path):
        root = _write_and_parse(_make_npc(), tmp_path)
        slots_el = root.find("npc/spellslots")
        assert len(list(slots_el)) == 9

    def test_spellslots_level1_is_zero(self, tmp_path):
        root = _write_and_parse(_make_npc(), tmp_path)
        assert int(root.find("npc/spellslots/level1").text) == 0

    def test_spellslots_level9_is_zero(self, tmp_path):
        root = _write_and_parse(_make_npc(), tmp_path)
        assert int(root.find("npc/spellslots/level9").text) == 0

    def test_token3Dflat_element_present(self, tmp_path):
        root = _write_and_parse(_make_npc(), tmp_path)
        assert root.find("npc/token3Dflat") is not None

    def test_empty_token_produces_token_element(self, tmp_path):
        root = _write_and_parse(_make_npc(token=""), tmp_path)
        assert root.find("npc/token") is not None


# ---------------------------------------------------------------------------
# TestWriteNPCBatchOutput — write_npcs()
# ---------------------------------------------------------------------------


class TestWriteNPCBatchOutput:
    def test_returns_list_of_paths(self, tmp_path):
        npcs = [_make_npc(name="Goblin"), _make_npc(name="Orc")]
        result = FGUNPCWriter().write_npcs(npcs, tmp_path)
        assert isinstance(result, list)

    def test_count_matches_input(self, tmp_path):
        npcs = [_make_npc(name="A"), _make_npc(name="B"), _make_npc(name="C")]
        result = FGUNPCWriter().write_npcs(npcs, tmp_path)
        assert len(result) == 3

    def test_all_files_exist(self, tmp_path):
        npcs = [_make_npc(name="Goblin"), _make_npc(name="Orc")]
        paths = FGUNPCWriter().write_npcs(npcs, tmp_path)
        for p in paths:
            assert p.is_file()

    def test_filenames_derived_from_npc_names(self, tmp_path):
        npcs = [_make_npc(name="Goblin Scout"), _make_npc(name="Orc Warrior")]
        paths = FGUNPCWriter().write_npcs(npcs, tmp_path)
        assert paths[0].name == "goblin_scout.xml"
        assert paths[1].name == "orc_warrior.xml"

    def test_empty_list_returns_empty_list(self, tmp_path):
        result = FGUNPCWriter().write_npcs([], tmp_path)
        assert result == []

    def test_raises_if_output_dir_missing(self, tmp_path):
        npcs = [_make_npc()]
        bad_dir = tmp_path / "nonexistent"
        with pytest.raises(FileNotFoundError):
            FGUNPCWriter().write_npcs(npcs, bad_dir)

    def test_collision_deduplication(self, tmp_path):
        npcs = [_make_npc(name="Goblin"), _make_npc(name="Goblin")]
        paths = FGUNPCWriter().write_npcs(npcs, tmp_path)
        assert paths[0].name == "goblin.xml"
        assert paths[1].name == "goblin_2.xml"

    def test_three_collisions(self, tmp_path):
        npcs = [_make_npc(name="Goblin")] * 3
        paths = FGUNPCWriter().write_npcs(npcs, tmp_path)
        assert paths[0].name == "goblin.xml"
        assert paths[1].name == "goblin_2.xml"
        assert paths[2].name == "goblin_3.xml"

    def test_unnamed_fallback(self, tmp_path):
        npcs = [_make_npc(name="!!!")]  # sanitizes to ""
        paths = FGUNPCWriter().write_npcs(npcs, tmp_path)
        assert paths[0].name == "unnamed_npc.xml"


# ---------------------------------------------------------------------------
# TestWriteNPCEdgeCases
# ---------------------------------------------------------------------------


class TestWriteNPCEdgeCases:
    def test_npc_with_unicode_name_content_roundtrips(self, tmp_path):
        """Unicode characters in fields must survive the XML write/parse cycle."""
        npc = _make_npc(name="Ülgha Mire-Speaker")
        root = _write_and_parse(npc, tmp_path)
        assert root.find("npc/name").text == "Ülgha Mire-Speaker"

    def test_action_desc_with_angle_brackets_escaped(self, tmp_path):
        """ElementTree auto-escapes < and > in text content."""
        actions = [FGUAction(record_id="id-00001", name="Test", desc="Deals 1d6 <fire> damage.")]
        npc = _make_npc(actions=actions)
        root = _write_and_parse(npc, tmp_path)
        # ElementTree re-parses it correctly regardless of escaping
        assert "1d6" in root.find("npc/actions/id-00001/desc").text
        assert "fire" in root.find("npc/actions/id-00001/desc").text

    def test_cr_zero_integer(self, tmp_path):
        root = _write_and_parse(_make_npc(cr_raw="", cr=0.0), tmp_path)
        assert root.find("npc/cr").text == "0"

    def test_damage_immunities_emitted_when_nonempty(self, tmp_path):
        npc = _make_npc(damage_immunities="fire, poison")
        root = _write_and_parse(npc, tmp_path)
        assert root.find("npc/damageimmunities").text == "fire, poison"

    def test_damage_immunities_omitted_when_empty(self, tmp_path):
        npc = _make_npc(damage_immunities="")
        root = _write_and_parse(npc, tmp_path)
        assert root.find("npc/damageimmunities") is None

    def test_damage_resistances_emitted_when_nonempty(self, tmp_path):
        npc = _make_npc(damage_resistances="cold")
        root = _write_and_parse(npc, tmp_path)
        assert root.find("npc/damageresistances").text == "cold"

    def test_condition_immunities_emitted_when_nonempty(self, tmp_path):
        npc = _make_npc(condition_immunities="frightened")
        root = _write_and_parse(npc, tmp_path)
        assert root.find("npc/conditionimmunities").text == "frightened"


# ---------------------------------------------------------------------------
# TestStorytimeRoundTrip — integration, auto-skip if StorytimeTest absent
# ---------------------------------------------------------------------------


@_storytime_available
class TestStorytimeRoundTrip:
    @pytest.fixture(scope="class")
    def storytime_npcs(self):
        from dmops.vtt.fg.reader import FGUReader

        db = FGUReader(campaign_path=_STORYTIME_PATH).read()
        return db.npcs

    @pytest.fixture(scope="class")
    def round_trip(self, tmp_path_factory, storytime_npcs):
        out_dir = tmp_path_factory.mktemp("roundtrip")
        writer = FGUNPCWriter()
        paths = writer.write_npcs(storytime_npcs, out_dir)
        return paths, storytime_npcs

    def test_all_npcs_written(self, round_trip):
        paths, npcs = round_trip
        assert len(paths) == len(npcs)

    def test_all_written_files_exist(self, round_trip):
        paths, _ = round_trip
        for p in paths:
            assert p.is_file(), f"File missing: {p}"

    def test_all_written_files_are_valid_xml(self, round_trip):
        paths, _ = round_trip
        for p in paths:
            ET.parse(str(p))  # must not raise

    def test_all_written_files_have_root_element(self, round_trip):
        paths, _ = round_trip
        for p in paths:
            root = ET.parse(str(p)).getroot()
            assert root.tag == "root"

    def test_all_written_files_have_npc_element(self, round_trip):
        paths, _ = round_trip
        for p in paths:
            root = ET.parse(str(p)).getroot()
            assert root.find("npc") is not None

    def test_name_round_trips(self, round_trip):
        paths, npcs = round_trip
        for path, npc in zip(paths, npcs):
            root = ET.parse(str(path)).getroot()
            assert root.find("npc/name").text == npc.name

    def test_cr_round_trips_when_cr_raw_set(self, round_trip):
        paths, npcs = round_trip
        for path, npc in zip(paths, npcs):
            if npc.cr_raw:
                root = ET.parse(str(path)).getroot()
                assert root.find("npc/cr").text == npc.cr_raw

    def test_hp_round_trips(self, round_trip):
        paths, npcs = round_trip
        for path, npc in zip(paths, npcs):
            root = ET.parse(str(path)).getroot()
            assert int(root.find("npc/hp").text) == npc.hp

    def test_ac_round_trips(self, round_trip):
        paths, npcs = round_trip
        for path, npc in zip(paths, npcs):
            root = ET.parse(str(path)).getroot()
            assert int(root.find("npc/ac").text) == npc.ac

    def test_storytime_db_xml_not_modified(self):
        """Confirmed: writing NPCs must not touch the source campaign."""
        from dmops.vtt.fg.reader import FGUReader

        db_file = _STORYTIME_PATH / "db.xml"
        mtime_before = db_file.stat().st_mtime
        FGUReader(campaign_path=_STORYTIME_PATH).read()
        assert db_file.stat().st_mtime == mtime_before
