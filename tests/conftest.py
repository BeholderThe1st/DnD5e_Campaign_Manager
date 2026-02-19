"""Shared pytest fixtures for the DM-OPS test suite."""
from __future__ import annotations

import pytest

from dmops.core.layers import Layer


@pytest.fixture
def valid_npc_fixture() -> dict:
    """Minimal valid NPCProfile dict for instantiation tests."""
    return {
        "name": "Sera Dusk",
        "title_role": "Scout",
        "faction_affiliations": ["Greywatch"],
        "location": "Greywatch",
        "public_reputation": "Reliable tracker",
        "competence_level": "High",
        "temperament": "cautious",
        "risk_tolerance": "Low",
        "decision_making_style": "Deliberative",
        "knows": ["The south road is compromised"],
        "believes": ["The threat is overstated"],
        "blind_spots": ["Underestimates monster coordination"],
        "primary_motivations": ["Protect the town"],
        "primary_pitfalls": ["Overthinking under pressure"],
        "negotiation": {
            "starting_intent": 3,
            "patience": "moderate",
            "trust_cap": "4",
            "preferred_style": "transactional",
            "primary_defense": "Persuasion",
        },
        "tolerance_for_lies": "Low",
        "reaction_to_known_liars": "Cautious",
        "verification_habits": "Routine",
        "charm_tolerance": "Restricted",
        "reaction_when_charmed": "Resentful",
        "failure_modes": ["Fear", "Overconfidence"],
        "default_actions_this_arc": "Runs perimeter patrols",
        "likely_reactions": "Retreats to report, does not engage",
        "probable_outcome_if_unopposed": "Survives the arc",
        "simulation_notes": "Useful for early arc scouting hooks",
        "primary_belief": "The Host is not yet unified",
        "breaking_revelation": "Varkul has already absorbed three factions",
        "response_mode": "Reversal — immediately begins planning evacuation",
        "canon_status": {
            "layer": "Game Prep",
            "intended_directory": "04_GAME PREP/Arc I/Greywatch/NPCs/",
            "promotion_date": None,
        },
        "arc": "Arc I",
        "location_key": "greywatch",
    }


@pytest.fixture
def valid_faction_fixture() -> dict:
    """Minimal valid FactionProfile dict for instantiation tests."""
    return {
        "name": "The Thornmaw",
        "public_face": "Monster raiding band",
        "primary_territory": "North of Greywatch",
        "short_term_goals": ["Test Greywatch's defences"],
        "mid_term_goals": ["Soften the town before the Host arrives"],
        "long_term_goals": ["Survive the Host's consolidation"],
        "good": {
            "description": "Scouts who avoid civilian casualties",
            "what_they_protect_or_want": "Their own kin",
            "lines_they_wont_cross": "Will not kill children",
        },
        "bad": {
            "description": "Warbands who burn farms for sport",
            "what_they_protect_or_want": "Personal glory",
            "what_would_flip_them": "Varkul's direct command to stand down",
        },
        "ugly": {
            "description": "Opportunists who will sell intel to either side",
            "what_they_protect_or_want": "Survival at any cost",
            "what_would_flip_them": "A better offer from the town",
        },
        "canon_status": {
            "layer": "Game Prep",
            "intended_directory": "04_GAME PREP/Arc I/Greywatch/Factions/",
        },
        "arc": "Arc I",
    }
