from __future__ import annotations

from enum import Enum


class Layer(str, Enum):
    BRAINSTORM = "Brainstorm"
    SIMULATION_DRAFT = "Simulation Draft"
    GAME_PREP = "Game Prep"
    CANON = "Canon"

    def output_dir_key(self) -> str:
        """Maps this layer to the dmops.toml structure config key for its directory."""
        return {
            Layer.BRAINSTORM: "brainstorm_dir",
            Layer.SIMULATION_DRAFT: "simulation_dir",
            Layer.GAME_PREP: "game_prep_dir",
            Layer.CANON: "canon_dir",
        }[self]

    def requires_compliance_declaration(self) -> bool:
        """Only Canon layer artifacts require a Compliance Declaration block."""
        return self == Layer.CANON


# Promotion paths: maps each layer to the layers it is allowed to promote INTO.
# This is the single source of truth for governance routing.
VALID_PROMOTION_TARGETS: dict[Layer, list[Layer]] = {
    Layer.BRAINSTORM: [Layer.GAME_PREP, Layer.SIMULATION_DRAFT],
    Layer.GAME_PREP: [Layer.SIMULATION_DRAFT],
    Layer.SIMULATION_DRAFT: [Layer.CANON],
    Layer.CANON: [],  # terminal — no further promotion
}


def can_promote(source: Layer, target: Layer) -> bool:
    """Return True if promoting from source to target is a valid operation."""
    return target in VALID_PROMOTION_TARGETS.get(source, [])
