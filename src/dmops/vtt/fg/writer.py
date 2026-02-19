"""Fantasy Grounds Unity NPC writer.

Serialises FGUNPCRecord objects to the standalone FGU XML export format.

The standalone export format differs from db.xml in one critical way:
  - db.xml:     <root><npc><id-00001>...fields...</id-00001></npc></root>
  - standalone: <root><npc>...fields directly...</npc></root>

Action/trait sub-lists still use id-00001, id-00002 children internally.

The standalone format is importable by FGU's built-in NPC import tool, making
it the lowest-friction path to get DM-OPS output into Fantasy Grounds.

Design principles (mirrors reader.py):
- stdlib only: xml.etree.ElementTree, pathlib, re (CLAUDE.md invariant 3)
- Deterministic: identical input always produces identical output
- Defensive: never raises for missing/empty NPC fields — uses zero-values
- Multi-campaign isolation: all paths explicit, never hardcoded
- Human-auditable: every build step is a named private helper
"""
from __future__ import annotations

import re
import xml.etree.ElementTree as ET
from pathlib import Path

from .models import FGUAbilities, FGUNPCRecord

# ---------------------------------------------------------------------------
# Public constants
# ---------------------------------------------------------------------------

FGU_VERSION: str = "5.1"
FGU_DATAVERSION_DEFAULT: str = "20260124"
FGU_RELEASE_DEFAULT: str = "9|CoreRPG:7"

# ---------------------------------------------------------------------------
# Module-level private constants
# ---------------------------------------------------------------------------

# CR float → fraction string for non-integer CRs
_CR_FRACTION_MAP: dict[float, str] = {
    0.125: "1/8",
    0.25: "1/4",
    0.5: "1/2",
}

_SAFE_CHAR_PATTERN = re.compile(r"[^a-z0-9_]")


# ---------------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------------


class FGUNPCWriter:
    """Writes FGUNPCRecord objects to standalone FGU-format XML files.

    The output XML can be imported directly into Fantasy Grounds Unity using
    FGU's built-in NPC import tool (right-click in the NPC list → Import).

    Usage::

        writer = FGUNPCWriter()
        path = writer.write_npc(npc, output_path=Path("output/goblin.xml"))

        # Batch-write to a directory (filenames derived from NPC names):
        paths = writer.write_npcs(npcs, output_dir=Path("output/"))

    The writer never reads from or modifies any existing files.
    """

    def __init__(
        self,
        dataversion: str = FGU_DATAVERSION_DEFAULT,
        release: str = FGU_RELEASE_DEFAULT,
    ) -> None:
        """
        Args:
            dataversion: FGU dataversion string for the <root> attribute.
                         Defaults to FGU_DATAVERSION_DEFAULT ("20260124").
            release:     FGU release string for the <root> attribute.
                         Defaults to FGU_RELEASE_DEFAULT ("9|CoreRPG:7").
        """
        self._dataversion = dataversion
        self._release = release

    def write_npc(self, npc: FGUNPCRecord, output_path: Path) -> Path:
        """Serialise one NPC to a standalone FGU XML file.

        Args:
            npc:         The NPC record to serialise.
            output_path: Full path including filename (e.g. Path("out/goblin.xml")).
                         Parent directory must exist.

        Returns:
            The resolved output_path (normalised via Path).

        Raises:
            FileNotFoundError: If parent directory does not exist.

        Never raises for missing or empty NPC fields — uses zero-values.
        """
        output_path = Path(output_path)
        if not output_path.parent.is_dir():
            raise FileNotFoundError(
                f"Output directory does not exist: {output_path.parent}"
            )
        root = self._build_document(npc)
        ET.indent(root, space="    ")
        tree = ET.ElementTree(root)
        # str() required: ET.write() does not accept Path in Python 3.10
        tree.write(str(output_path), xml_declaration=True, encoding="utf-8")
        return output_path

    def write_npcs(self, npcs: list[FGUNPCRecord], output_dir: Path) -> list[Path]:
        """Serialise multiple NPCs to individual XML files in output_dir.

        Filenames are derived from each NPC's name via _sanitize_filename().
        Collision deduplication: first occurrence gets no suffix; subsequent
        occurrences get _2, _3, etc. to prevent silent overwrites.

        Args:
            npcs:       List of NPC records to serialise (order preserved).
            output_dir: Directory to write files into. Must exist.

        Returns:
            List of written file paths, in the same order as input npcs.

        Raises:
            FileNotFoundError: If output_dir does not exist.
        """
        output_dir = Path(output_dir)
        if not output_dir.is_dir():
            raise FileNotFoundError(
                f"Output directory does not exist: {output_dir}"
            )
        written: list[Path] = []
        used_names: dict[str, int] = {}
        for npc in npcs:
            base = _sanitize_filename(npc.name) or "unnamed_npc"
            count = used_names.get(base, 0) + 1
            used_names[base] = count
            stem = base if count == 1 else f"{base}_{count}"
            path = self.write_npc(npc, output_dir / f"{stem}.xml")
            written.append(path)
        return written

    # -----------------------------------------------------------------------
    # Private builder methods
    # -----------------------------------------------------------------------

    def _build_document(self, npc: FGUNPCRecord) -> ET.Element:
        """Build the complete <root> element tree for one NPC.

        Field order matches the observed FGU standalone export format.
        FGU runtime fields not present in FGUNPCRecord (bonusactions,
        damagethreshold, death_indicator_token, etc.) are emitted with
        safe zero/empty defaults so FGU can open the file without errors.
        """
        root = ET.Element(
            "root",
            {
                "version": FGU_VERSION,
                "dataversion": self._dataversion,
                "release": self._release,
            },
        )
        npc_el = ET.SubElement(root, "npc")

        self._build_abilities(npc_el, npc.abilities)
        _set_number(npc_el, "ac", npc.ac)
        self._build_action_list(npc_el, "actions", npc.actions)
        _set_string(npc_el, "alignment", npc.alignment)
        ET.SubElement(npc_el, "bonusactions")          # FGU runtime — always empty
        _set_string(npc_el, "cr", _format_cr(npc.cr_raw, npc.cr))
        _set_number(npc_el, "damagethreshold", 0)      # FGU combat field — always 0
        _set_token(npc_el, "death_indicator_token", "")
        _set_number(npc_el, "deathsavefail", 0)
        _set_number(npc_el, "deathsavesuccess", 0)
        _set_string(npc_el, "hd", npc.hd)
        _set_number(npc_el, "hp", npc.hp)
        _set_number(npc_el, "important_npc", npc.important_npc)
        ET.SubElement(npc_el, "innatespells")          # FGU runtime — always empty
        ET.SubElement(npc_el, "lairactions")           # FGU runtime — always empty
        _set_string(npc_el, "languages", npc.languages)
        self._build_action_list(npc_el, "legendaryactions", npc.legendary_actions)
        _set_string(npc_el, "name", npc.name)
        _set_token(npc_el, "picture", "")              # FGU UI field — always empty
        self._build_action_list(npc_el, "reactions", npc.reactions)
        _set_string(npc_el, "senses", npc.senses)

        # Damage/condition immunities — not in standalone example but preserved
        # for round-trip fidelity when converting from db.xml NPCs
        if npc.damage_immunities:
            _set_string(npc_el, "damageimmunities", npc.damage_immunities)
        if npc.damage_resistances:
            _set_string(npc_el, "damageresistances", npc.damage_resistances)
        if npc.damage_vulnerabilities:
            _set_string(npc_el, "damagevulnerabilities", npc.damage_vulnerabilities)
        if npc.condition_immunities:
            _set_string(npc_el, "conditionimmunities", npc.condition_immunities)

        _set_string(npc_el, "size", npc.size)
        _set_string(npc_el, "speed", npc.speed)
        ET.SubElement(npc_el, "spells")                # FGU runtime — always empty
        self._build_spellslots(npc_el)
        _set_token(npc_el, "token", npc.token)
        _set_token(npc_el, "token3Dflat", "")          # FGU 3D field — always empty
        self._build_action_list(npc_el, "traits", npc.traits)
        _set_string(npc_el, "type", npc.type)
        _set_number(npc_el, "xp", npc.xp)

        # TODO: Phase 2 — emit description as <text type="formattedtext"> block

        return root

    def _build_abilities(self, parent: ET.Element, abilities: FGUAbilities) -> None:
        """Build the <abilities> block with six nested ability elements.

        Each ability element contains:
            <bonus type="number">N</bonus>
            <score type="number">N</score>
        """
        ab_el = ET.SubElement(parent, "abilities")
        for name, ability in [
            ("charisma", abilities.charisma),
            ("constitution", abilities.constitution),
            ("dexterity", abilities.dexterity),
            ("intelligence", abilities.intelligence),
            ("strength", abilities.strength),
            ("wisdom", abilities.wisdom),
        ]:
            tag_el = ET.SubElement(ab_el, name)
            _set_number(tag_el, "bonus", ability.bonus)
            _set_number(tag_el, "score", ability.score)

    def _build_action_list(
        self,
        parent: ET.Element,
        section_tag: str,
        actions: list,
    ) -> None:
        """Build one of: <actions>, <traits>, <reactions>, <legendaryactions>.

        Empty list → self-closing tag (e.g. <actions />).
        Non-empty  → sequential id-##### children starting at id-00001.

        NOTE: Source record_ids from FGUAction are ignored. Output always
        re-numbers from id-00001 for clean, gap-free output.
        """
        section_el = ET.SubElement(parent, section_tag)
        for i, action in enumerate(actions, start=1):
            child_id = f"id-{i:05d}"
            child_el = ET.SubElement(section_el, child_id)
            _set_string(child_el, "desc", action.desc)
            _set_string(child_el, "name", action.name)

    def _build_spellslots(self, parent: ET.Element) -> None:
        """Build <spellslots> with level1 through level9, all zero.

        Spellcasting support is a future phase concern. The NPC writer always
        emits spellslots as zeros to satisfy FGU's expected XML structure.
        """
        slots_el = ET.SubElement(parent, "spellslots")
        for level in range(1, 10):
            _set_number(slots_el, f"level{level}", 0)


# ---------------------------------------------------------------------------
# Module-level helper functions — all pure, stateless (mirrors reader.py)
# ---------------------------------------------------------------------------


def _set_string(parent: ET.Element, tag: str, value: str) -> ET.Element:
    """Append a <tag type="string">value</tag> child. Returns the new element."""
    el = ET.SubElement(parent, tag)
    el.set("type", "string")
    el.text = value
    return el


def _set_number(parent: ET.Element, tag: str, value: int) -> ET.Element:
    """Append a <tag type="number">value</tag> child. Returns the new element."""
    el = ET.SubElement(parent, tag)
    el.set("type", "number")
    el.text = str(value)
    return el


def _set_token(parent: ET.Element, tag: str, value: str) -> ET.Element:
    """Append a <tag type="token">value</tag> child. Returns the new element.

    Empty value → el.text = None, which produces a self-closing tag
    (<token type="token" />) matching FGU's own output format.
    """
    el = ET.SubElement(parent, tag)
    el.set("type", "token")
    el.text = value if value else None
    return el


def _format_cr(cr_raw: str, cr: float) -> str:
    """Format CR for the <cr type="string"> element.

    Priority:
    1. Use cr_raw verbatim if non-empty (round-trip fidelity from db.xml).
    2. Use _CR_FRACTION_MAP for known fractional CRs (1/8, 1/4, 1/2).
    3. Use integer string for whole-number CRs (0.0 → "0", 3.0 → "3").
    4. Fall back to str(cr) for unusual values (e.g. 1.5 → "1.5").

    Never raises.
    """
    if cr_raw.strip():
        return cr_raw.strip()
    if cr in _CR_FRACTION_MAP:
        return _CR_FRACTION_MAP[cr]
    if cr == int(cr):
        return str(int(cr))
    return str(cr)


def _sanitize_filename(name: str) -> str:
    """Convert an NPC name to a safe filename stem (no extension).

    Steps:
    1. Lowercase.
    2. Replace spaces and hyphens with underscores.
    3. Strip all characters not in [a-z0-9_].
    4. Collapse multiple consecutive underscores to one.
    5. Strip leading/trailing underscores.

    Returns "" if the result is empty (caller provides a fallback).

    Examples:
        "Goblin Scout"         → "goblin_scout"
        "Captain Harlon Reed"  → "captain_harlon_reed"
        "Krik-Tik the Clever"  → "krik_tik_the_clever"
        "Mother Thornmaw"      → "mother_thornmaw"
        "!!!"                  → ""
    """
    s = name.lower()
    s = s.replace(" ", "_").replace("-", "_")
    s = _SAFE_CHAR_PATTERN.sub("", s)
    s = re.sub(r"_+", "_", s)
    return s.strip("_")
