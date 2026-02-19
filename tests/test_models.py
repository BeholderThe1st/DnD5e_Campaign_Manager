"""Tests for core Pydantic data models."""
from __future__ import annotations

import pytest
from pydantic import ValidationError

from dmops.core.layers import Layer
from dmops.core.models import (
    CanonEntry,
    CanonStatusHeader,
    ComplianceDeclaration,
    FactionProfile,
    NPCProfile,
)


class TestNPCProfile:
    def test_valid_npc_profile(self, valid_npc_fixture):
        profile = NPCProfile.model_validate(valid_npc_fixture)
        assert profile.name == "Sera Dusk"
        assert profile.canon_status.layer == Layer.GAME_PREP

    def test_negotiation_intent_too_high(self, valid_npc_fixture):
        valid_npc_fixture["negotiation"]["starting_intent"] = 7
        with pytest.raises(ValidationError):
            NPCProfile.model_validate(valid_npc_fixture)

    def test_negotiation_intent_zero(self, valid_npc_fixture):
        valid_npc_fixture["negotiation"]["starting_intent"] = 0
        with pytest.raises(ValidationError):
            NPCProfile.model_validate(valid_npc_fixture)

    def test_negotiation_intent_boundary_low(self, valid_npc_fixture):
        valid_npc_fixture["negotiation"]["starting_intent"] = 1
        profile = NPCProfile.model_validate(valid_npc_fixture)
        assert profile.negotiation.starting_intent == 1

    def test_negotiation_intent_boundary_high(self, valid_npc_fixture):
        valid_npc_fixture["negotiation"]["starting_intent"] = 6
        profile = NPCProfile.model_validate(valid_npc_fixture)
        assert profile.negotiation.starting_intent == 6

    def test_secret_reputation_optional(self, valid_npc_fixture):
        valid_npc_fixture.pop("secret_reputation", None)
        profile = NPCProfile.model_validate(valid_npc_fixture)
        assert profile.secret_reputation is None

    def test_divergence_log_empty_by_default(self, valid_npc_fixture):
        valid_npc_fixture.pop("player_interactions", None)
        profile = NPCProfile.model_validate(valid_npc_fixture)
        assert profile.player_interactions == []


class TestComplianceDeclaration:
    def test_valid_verified(self):
        decl = ComplianceDeclaration(
            applicable_rule_files=["01_RULES/03a_NPC_Profile_Template_v1.1.md"],
            compliance_status="VERIFIED",
        )
        assert decl.compliance_status == "VERIFIED"

    def test_valid_failed(self):
        decl = ComplianceDeclaration(applicable_rule_files=[], compliance_status="FAILED")
        assert decl.compliance_status == "FAILED"

    def test_valid_pending(self):
        decl = ComplianceDeclaration(applicable_rule_files=[], compliance_status="PENDING")
        assert decl.compliance_status == "PENDING"

    def test_invalid_status(self):
        with pytest.raises(ValidationError):
            ComplianceDeclaration(applicable_rule_files=[], compliance_status="MAYBE")


class TestCanonStatusHeader:
    def test_layer_parses_from_string(self):
        header = CanonStatusHeader(
            layer="Game Prep",
            intended_directory="04_GAME PREP/Arc I/Greywatch/NPCs/",
        )
        assert header.layer == Layer.GAME_PREP

    def test_promotion_date_optional(self):
        header = CanonStatusHeader(layer=Layer.CANON, intended_directory="02_CANON/World/")
        assert header.promotion_date is None


class TestFactionProfile:
    def test_valid_faction_profile(self, valid_faction_fixture):
        faction = FactionProfile.model_validate(valid_faction_fixture)
        assert faction.name == "The Thornmaw"
        assert faction.good.description == "Scouts who avoid civilian casualties"
        assert faction.bad.description == "Warbands who burn farms for sport"
        assert faction.ugly.description == "Opportunists who will sell intel to either side"

    def test_faction_requires_good(self, valid_faction_fixture):
        del valid_faction_fixture["good"]
        with pytest.raises(ValidationError):
            FactionProfile.model_validate(valid_faction_fixture)

    def test_faction_requires_bad(self, valid_faction_fixture):
        del valid_faction_fixture["bad"]
        with pytest.raises(ValidationError):
            FactionProfile.model_validate(valid_faction_fixture)

    def test_faction_requires_ugly(self, valid_faction_fixture):
        del valid_faction_fixture["ugly"]
        with pytest.raises(ValidationError):
            FactionProfile.model_validate(valid_faction_fixture)


class TestCanonEntry:
    def test_valid_canon_entry(self):
        entry = CanonEntry(
            title="The Harvest Cycle",
            content="The harvest comes every hundred years.",
            canon_status=CanonStatusHeader(
                layer=Layer.CANON,
                intended_directory="02_CANON/World/",
                promotion_date="2025-01-01",
            ),
            compliance=ComplianceDeclaration(
                applicable_rule_files=["01_RULES/02_Campaign_Simulation_Charter_v1.2.md"],
                compliance_status="VERIFIED",
            ),
        )
        assert entry.contradicts == []
        assert entry.tags == []

    def test_canon_entry_with_contradictions(self):
        entry = CanonEntry(
            title="Test Entry",
            content="Some fact.",
            canon_status=CanonStatusHeader(layer=Layer.CANON, intended_directory="02_CANON/World/"),
            compliance=ComplianceDeclaration(
                applicable_rule_files=[],
                compliance_status="VERIFIED",
            ),
            contradicts=["The False History"],
        )
        assert "The False History" in entry.contradicts
