"""VTT-agnostic intermediate data models.

These sit between DM-OPS domain models (NPCProfile, etc.) and VTT-specific
export code. Adapters in vtt/adapters/ convert domain → VTT models; exporters
convert VTT models → VTT-specific output.

Deliberately lossy: DM-OPS fields without a VTT equivalent (negotiation intent,
canon status, promotion history) are folded into gm_notes as plain text.
"""
from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class VTTNPCRecord:
    """VTT-neutral NPC record.

    Combat stats are required by FGU's combat tracker.
    DM-OPS-specific fields go into gm_notes as GM-only text.
    """

    name: str
    cr: float = 0.0
    hp: int = 0
    ac: int = 10
    gm_notes: str = ""
    faction: str = ""
    canon_status: str = ""


@dataclass
class VTTEncounterRecord:
    """VTT-neutral encounter record."""

    name: str
    description: str = ""
    npcs: list[str] = field(default_factory=list)


@dataclass
class VTTStoryEntry:
    """VTT-neutral story/handout entry."""

    title: str
    body: str = ""


@dataclass
class VTTExportBundle:
    """Complete export payload for one location/arc."""

    campaign: str
    arc: str
    location: str
    npcs: list[VTTNPCRecord] = field(default_factory=list)
    encounters: list[VTTEncounterRecord] = field(default_factory=list)
    story_entries: list[VTTStoryEntry] = field(default_factory=list)
