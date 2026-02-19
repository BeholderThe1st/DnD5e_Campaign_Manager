"""Tests for VTT-agnostic intermediate models — no API keys, no network."""
from __future__ import annotations

import pytest

from dmops.vtt.models import (
    VTTEncounterRecord,
    VTTExportBundle,
    VTTNPCRecord,
    VTTStoryEntry,
)


class TestVTTNPCRecord:
    def test_required_field_only(self):
        npc = VTTNPCRecord(name="Harlon Reed")
        assert npc.name == "Harlon Reed"

    def test_defaults(self):
        npc = VTTNPCRecord(name="X")
        assert npc.cr == 0.0
        assert npc.hp == 0
        assert npc.ac == 10
        assert npc.gm_notes == ""
        assert npc.faction == ""
        assert npc.canon_status == ""

    def test_all_fields(self):
        npc = VTTNPCRecord(
            name="Gorren Ash-Scar",
            cr=5.0,
            hp=78,
            ac=16,
            gm_notes="Faction: Coming Host. Canon status: Game Prep.",
            faction="Coming Host",
            canon_status="Game Prep",
        )
        assert npc.cr == 5.0
        assert npc.hp == 78
        assert npc.ac == 16
        assert npc.faction == "Coming Host"

    def test_fractional_cr(self):
        npc = VTTNPCRecord(name="Kobold", cr=0.25)
        assert npc.cr == 0.25


class TestVTTEncounterRecord:
    def test_defaults(self):
        enc = VTTEncounterRecord(name="Ambush at the Gate")
        assert enc.description == ""
        assert enc.npcs == []

    def test_npcs_list_is_not_shared(self):
        enc1 = VTTEncounterRecord(name="Enc A")
        enc2 = VTTEncounterRecord(name="Enc B")
        enc1.npcs.append("Harlon")
        assert enc2.npcs == []

    def test_with_npcs(self):
        enc = VTTEncounterRecord(
            name="Defense",
            description="Players defend the gate.",
            npcs=["Harlon Reed", "Garrick Holt"],
        )
        assert len(enc.npcs) == 2


class TestVTTStoryEntry:
    def test_defaults(self):
        entry = VTTStoryEntry(title="The Broken Bell")
        assert entry.body == ""

    def test_with_body(self):
        entry = VTTStoryEntry(title="Smoke on the Road", body="A column of smoke rises.")
        assert entry.body == "A column of smoke rises."


class TestVTTExportBundle:
    def test_defaults(self):
        bundle = VTTExportBundle(campaign="broken_marches", arc="Arc I", location="Greywatch")
        assert bundle.npcs == []
        assert bundle.encounters == []
        assert bundle.story_entries == []

    def test_lists_are_not_shared(self):
        b1 = VTTExportBundle(campaign="c", arc="a", location="l")
        b2 = VTTExportBundle(campaign="c", arc="a", location="l")
        b1.npcs.append(VTTNPCRecord(name="X"))
        assert b2.npcs == []

    def test_with_content(self):
        npc = VTTNPCRecord(name="Krik-Tik", cr=1.0, hp=22, ac=13)
        enc = VTTEncounterRecord(name="Stoneburrow Depths")
        story = VTTStoryEntry(title="The Kobold Den")

        bundle = VTTExportBundle(
            campaign="broken_marches",
            arc="Arc I",
            location="Greywatch",
            npcs=[npc],
            encounters=[enc],
            story_entries=[story],
        )
        assert len(bundle.npcs) == 1
        assert bundle.npcs[0].name == "Krik-Tik"
        assert bundle.encounters[0].name == "Stoneburrow Depths"
        assert bundle.story_entries[0].title == "The Kobold Den"

    def test_campaign_arc_location_stored(self):
        bundle = VTTExportBundle(campaign="broken_marches", arc="Arc I", location="Saltreach")
        assert bundle.campaign == "broken_marches"
        assert bundle.arc == "Arc I"
        assert bundle.location == "Saltreach"
