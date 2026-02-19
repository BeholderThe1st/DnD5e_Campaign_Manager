"""Tests for the Campaign class and path resolution."""
from __future__ import annotations

from pathlib import Path

import pytest

from dmops.core.campaign import Campaign
from dmops.core.layers import Layer

DMOPS_TOML_CONTENT = """\
[campaign]
name = "test_campaign"
display_name = "Test Campaign"
default_arc = "Arc I"

[campaign.rules]
npc_template = "01_RULES/03a_NPC_Profile_Template_v1.1.md"
faction_template = "01_RULES/03_Faction_Template_v1.1.md"
simulation_charter = "01_RULES/02_Campaign_Simulation_Charter_v1.2.md"
negotiation_system = "01_RULES/04_Negotiation_System_v1.6.md"
enchantment_policy = "01_RULES/05_Enchantment_and_Consent_v1.1.md"
promotion_rules = "06_EVOLUTION QUEUE/11_Promotion_Rules_Framework_v1.0.md"

[campaign.structure]
brainstorm_dir = "05_BRAINSTORM"
simulation_dir = "03_SIMULATION"
canon_dir = "02_CANON"
game_prep_dir = "04_GAME PREP"
evolution_dir = "06_EVOLUTION QUEUE"
"""


@pytest.fixture
def campaign_root(tmp_path: Path) -> Path:
    """Create a minimal campaign folder with a valid dmops.toml."""
    (tmp_path / "dmops.toml").write_text(DMOPS_TOML_CONTENT, encoding="utf-8")
    return tmp_path


class TestCampaignInit:
    def test_loads_successfully(self, campaign_root: Path):
        campaign = Campaign(campaign_root)
        assert campaign.name == campaign_root.name

    def test_display_name(self, campaign_root: Path):
        campaign = Campaign(campaign_root)
        assert campaign.display_name == "Test Campaign"

    def test_default_arc(self, campaign_root: Path):
        campaign = Campaign(campaign_root)
        assert campaign.default_arc == "Arc I"

    def test_raises_if_root_missing(self, tmp_path: Path):
        nonexistent = tmp_path / "no_such_campaign"
        with pytest.raises(FileNotFoundError, match="Campaign directory not found"):
            Campaign(nonexistent)

    def test_raises_if_config_missing(self, tmp_path: Path):
        with pytest.raises(FileNotFoundError, match="dmops.toml not found"):
            Campaign(tmp_path)


class TestCampaignPaths:
    def test_rules_path_npc_template(self, campaign_root: Path):
        campaign = Campaign(campaign_root)
        path = campaign.rules_path("npc_template")
        assert path == campaign_root / "01_RULES/03a_NPC_Profile_Template_v1.1.md"

    def test_rules_path_invalid_key(self, campaign_root: Path):
        campaign = Campaign(campaign_root)
        with pytest.raises(KeyError):
            campaign.rules_path("nonexistent_key")

    def test_layer_base_dir_game_prep(self, campaign_root: Path):
        campaign = Campaign(campaign_root)
        path = campaign.layer_base_dir(Layer.GAME_PREP)
        assert path == campaign_root / "04_GAME PREP"

    def test_layer_base_dir_canon(self, campaign_root: Path):
        campaign = Campaign(campaign_root)
        path = campaign.layer_base_dir(Layer.CANON)
        assert path == campaign_root / "02_CANON"

    def test_resolve_content_dir_with_subdir(self, campaign_root: Path):
        campaign = Campaign(campaign_root)
        path = campaign.resolve_content_dir(Layer.GAME_PREP, "Arc I", "greywatch", "NPCs")
        assert path == campaign_root / "04_GAME PREP" / "Arc I" / "Greywatch" / "NPCs"

    def test_resolve_content_dir_capitalises_location(self, campaign_root: Path):
        campaign = Campaign(campaign_root)
        path = campaign.resolve_content_dir(Layer.GAME_PREP, "Arc I", "saltreach", "Factions")
        assert "Saltreach" in str(path)

    def test_resolve_content_dir_no_subdir(self, campaign_root: Path):
        campaign = Campaign(campaign_root)
        path = campaign.resolve_content_dir(Layer.BRAINSTORM, "Arc I", "greywatch")
        assert path == campaign_root / "05_BRAINSTORM" / "Arc I" / "Greywatch"
