"""Fantasy Grounds Unity native data models — read from db.xml.

These dataclasses mirror the FGU XML schema exactly. They are the output
of FGUReader and the input to future FGU→VTT adapters.

Deliberately not Pydantic: stdlib dataclasses only (CLAUDE.md invariant 3).
No business logic lives here — pure data containers.
"""
from __future__ import annotations

from dataclasses import dataclass, field


# ---------------------------------------------------------------------------
# Metadata
# ---------------------------------------------------------------------------


@dataclass
class FGUDatabaseMeta:
    """Parsed from the <root> element attributes."""

    version: str = ""      # e.g. "5"
    dataversion: str = ""  # e.g. "20250919"
    release: str = ""      # e.g. "8.1|CoreRPG:7"


# ---------------------------------------------------------------------------
# NPC models
# ---------------------------------------------------------------------------


@dataclass
class FGUAbilityScore:
    """One D&D ability score block (str/dex/con/int/wis/cha)."""

    score: int = 10
    bonus: int = 0


@dataclass
class FGUAbilities:
    """Six D&D ability scores."""

    strength: FGUAbilityScore = field(default_factory=FGUAbilityScore)
    dexterity: FGUAbilityScore = field(default_factory=FGUAbilityScore)
    constitution: FGUAbilityScore = field(default_factory=FGUAbilityScore)
    intelligence: FGUAbilityScore = field(default_factory=FGUAbilityScore)
    wisdom: FGUAbilityScore = field(default_factory=FGUAbilityScore)
    charisma: FGUAbilityScore = field(default_factory=FGUAbilityScore)


@dataclass
class FGUAction:
    """One entry under <actions>, <traits>, <reactions>, or <legendaryactions>."""

    record_id: str = ""  # e.g. "id-00001"
    name: str = ""
    desc: str = ""


@dataclass
class FGUNPCRecord:
    """One <id-#####> record from the <npc> section of db.xml.

    All fields have safe defaults so partial XML never crashes the reader.
    `record_id` is always populated (it is the XML tag name itself).
    """

    record_id: str = ""  # "id-00001"

    # Core identity
    name: str = ""
    cr: float = 0.0           # normalised from "1/2", "1", "0" etc.
    cr_raw: str = ""          # original string value for round-trip fidelity
    hp: int = 0
    ac: int = 10
    xp: int = 0
    alignment: str = ""
    type: str = ""            # "humanoid (human)", "beast" etc.
    size: str = ""
    speed: str = ""
    hd: str = ""              # hit dice expression e.g. "(5d8+10)"

    # Senses / Language
    senses: str = ""
    languages: str = ""

    # Damage / Condition tags
    damage_immunities: str = ""
    damage_resistances: str = ""
    damage_vulnerabilities: str = ""
    condition_immunities: str = ""

    # Ability scores
    abilities: FGUAbilities = field(default_factory=FGUAbilities)

    # Actions and traits
    actions: list[FGUAction] = field(default_factory=list)
    traits: list[FGUAction] = field(default_factory=list)
    reactions: list[FGUAction] = field(default_factory=list)
    legendary_actions: list[FGUAction] = field(default_factory=list)

    # Token path (relative to campaign folder)
    token: str = ""

    # Rich text description (raw inner XML of <formattedtext>)
    description: str = ""

    # FGU flag: 1 = important NPC (named character), 0 = generic creature
    important_npc: int = 0

    # Category name if the NPC was inside a <category> wrapper (empty string if flat)
    category: str = ""


# ---------------------------------------------------------------------------
# Story / Encounter models
#
# FGU stores the module story structure in the <encounter> XML section.
# Each <id-#####> record is one narrative room or story beat.
# Categories map to chapters/acts.
#
# NOTE: The <battle> section (combat tracker data) is runtime session state
# and is not relevant to game prep — it is intentionally not parsed.
# ---------------------------------------------------------------------------


@dataclass
class FGUStoryEntry:
    """One <id-#####> record from the <encounter> section of db.xml.

    Each entry is a story beat / module room. The <encounter> section is
    FGU's module story structure, not a combat tracker record.

    `text_raw` holds the inner XML of the <text> formattedtext node verbatim,
    preserving <frame>, <p>, <h>, <linklist> markup for round-trip fidelity.
    `frames` extracts just the <frame> elements (player-facing read-aloud text).
    """

    record_id: str = ""  # "id-00001"
    name: str = ""
    category: str = ""   # chapter/act name from the <category> wrapper, or "" if flat

    # FGU lock flag: 1 = locked (read-only in FGU), 0 = editable
    locked: int = 0
    # FGU public flag: 1 = visible to players, 0 = GM only
    public: int = 0

    # Full inner XML of <text type="formattedtext"> — preserved for export
    text_raw: str = ""

    # Player-facing read-aloud text extracted from <frame> elements
    frames: list[str] = field(default_factory=list)


# ---------------------------------------------------------------------------
# Notes models
# ---------------------------------------------------------------------------


@dataclass
class FGUNoteHolder:
    """The <holder> element — carries XML attributes, not typed children."""

    name: str = ""
    owner: str = ""


@dataclass
class FGUNoteRecord:
    """One <id-#####> from the <notes> section."""

    record_id: str = ""

    name: str = ""
    text: str = ""           # raw inner XML of <formattedtext>
    holder: FGUNoteHolder = field(default_factory=FGUNoteHolder)


# ---------------------------------------------------------------------------
# Top-level database bundle
# ---------------------------------------------------------------------------


@dataclass
class FGUDatabase:
    """Complete parsed output of FGUReader.read().

    Sections not parsed in Phase 1 are left as empty lists.
    parse_warnings collects non-fatal anomalies encountered during parsing.
    """

    meta: FGUDatabaseMeta = field(default_factory=FGUDatabaseMeta)

    npcs: list[FGUNPCRecord] = field(default_factory=list)
    story: list[FGUStoryEntry] = field(default_factory=list)
    notes: list[FGUNoteRecord] = field(default_factory=list)

    # Non-fatal parse problems collected during read (never raises)
    parse_warnings: list[str] = field(default_factory=list)
