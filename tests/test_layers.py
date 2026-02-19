"""Tests for the Layer enum and promotion logic."""
from __future__ import annotations

from dmops.core.layers import Layer, can_promote


class TestLayerEnum:
    def test_game_prep_dir_key(self):
        assert Layer.GAME_PREP.output_dir_key() == "game_prep_dir"

    def test_brainstorm_dir_key(self):
        assert Layer.BRAINSTORM.output_dir_key() == "brainstorm_dir"

    def test_simulation_draft_dir_key(self):
        assert Layer.SIMULATION_DRAFT.output_dir_key() == "simulation_dir"

    def test_canon_dir_key(self):
        assert Layer.CANON.output_dir_key() == "canon_dir"

    def test_canon_requires_compliance(self):
        assert Layer.CANON.requires_compliance_declaration() is True

    def test_game_prep_no_compliance(self):
        assert Layer.GAME_PREP.requires_compliance_declaration() is False

    def test_brainstorm_no_compliance(self):
        assert Layer.BRAINSTORM.requires_compliance_declaration() is False

    def test_simulation_no_compliance(self):
        assert Layer.SIMULATION_DRAFT.requires_compliance_declaration() is False

    def test_layer_value_strings(self):
        assert Layer.BRAINSTORM.value == "Brainstorm"
        assert Layer.SIMULATION_DRAFT.value == "Simulation Draft"
        assert Layer.GAME_PREP.value == "Game Prep"
        assert Layer.CANON.value == "Canon"


class TestPromotionPaths:
    def test_brainstorm_can_promote_to_game_prep(self):
        assert can_promote(Layer.BRAINSTORM, Layer.GAME_PREP) is True

    def test_brainstorm_can_promote_to_simulation(self):
        assert can_promote(Layer.BRAINSTORM, Layer.SIMULATION_DRAFT) is True

    def test_game_prep_can_promote_to_simulation(self):
        assert can_promote(Layer.GAME_PREP, Layer.SIMULATION_DRAFT) is True

    def test_simulation_can_promote_to_canon(self):
        assert can_promote(Layer.SIMULATION_DRAFT, Layer.CANON) is True

    def test_canon_cannot_promote_to_anything(self):
        assert can_promote(Layer.CANON, Layer.BRAINSTORM) is False
        assert can_promote(Layer.CANON, Layer.GAME_PREP) is False
        assert can_promote(Layer.CANON, Layer.SIMULATION_DRAFT) is False
        assert can_promote(Layer.CANON, Layer.CANON) is False

    def test_game_prep_cannot_skip_to_canon(self):
        assert can_promote(Layer.GAME_PREP, Layer.CANON) is False

    def test_brainstorm_cannot_skip_to_canon(self):
        assert can_promote(Layer.BRAINSTORM, Layer.CANON) is False

    def test_no_demotion_simulation_to_brainstorm(self):
        assert can_promote(Layer.SIMULATION_DRAFT, Layer.BRAINSTORM) is False
