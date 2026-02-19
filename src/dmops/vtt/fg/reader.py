"""Fantasy Grounds Unity db.xml reader.

Reads a campaign db.xml and returns a fully-typed FGUDatabase object.

Design principles:
- stdlib only: xml.etree.ElementTree, pathlib, re (CLAUDE.md invariant 3)
- Non-destructive: never writes to source path
- Defensive: missing / malformed nodes produce warnings, not exceptions
- Multi-campaign isolation: campaign_path is always explicit, never hardcoded
- Human-auditable: every parsing step is a named private helper
"""
from __future__ import annotations

import re
import xml.etree.ElementTree as ET
from pathlib import Path

from .models import (
    FGUAbilities,
    FGUAbilityScore,
    FGUAction,
    FGUDatabase,
    FGUDatabaseMeta,
    FGUNoteHolder,
    FGUNoteRecord,
    FGUNPCRecord,
    FGUStoryEntry,
)

# ---------------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------------


class FGUReader:
    """Reads a Fantasy Grounds Unity db.xml file and returns typed Python objects.

    Usage::

        reader = FGUReader(campaign_path=Path("E:/StorytimeTest"))
        db = reader.read()
        print(db.meta.dataversion)
        for npc in db.npcs:
            print(npc.name, npc.cr)
        for entry in db.story:
            print(entry.name, entry.category)

    The reader never writes to `campaign_path`. It raises FileNotFoundError
    if db.xml is absent — all other parse problems are recorded in
    `db.parse_warnings` and never raise.
    """

    DB_FILENAME = "db.xml"

    def __init__(self, campaign_path: Path) -> None:
        """
        Args:
            campaign_path: Directory containing db.xml (e.g. Path("E:/StorytimeTest")).
                           Accepts both Path objects and strings.
        Raises:
            FileNotFoundError: If campaign_path is not a directory or has no db.xml.
        """
        self._campaign_path = Path(campaign_path)
        self._db_path = self._campaign_path / self.DB_FILENAME
        if not self._campaign_path.is_dir():
            raise FileNotFoundError(
                f"Campaign path is not a directory: {self._campaign_path}"
            )
        if not self._db_path.is_file():
            raise FileNotFoundError(
                f"db.xml not found at: {self._db_path}"
            )
        self._warnings: list[str] = []

    @property
    def db_path(self) -> Path:
        """The resolved path to db.xml (read-only)."""
        return self._db_path

    def read(self) -> FGUDatabase:
        """Parse db.xml and return a populated FGUDatabase.

        Returns:
            FGUDatabase with all Phase 1 sections populated.
            parse_warnings contains any non-fatal issues encountered.

        Never raises for malformed content — only for missing db.xml (raised
        at construction time).
        """
        self._warnings = []
        tree = ET.parse(str(self._db_path))
        root = tree.getroot()

        meta = self._parse_meta(root)
        npcs = self._parse_npc_section(root)
        story = self._parse_story_section(root)
        notes = self._parse_notes_section(root)

        return FGUDatabase(
            meta=meta,
            npcs=npcs,
            story=story,
            notes=notes,
            parse_warnings=list(self._warnings),
        )

    # -----------------------------------------------------------------------
    # Section parsers
    # -----------------------------------------------------------------------

    def _parse_meta(self, root: ET.Element) -> FGUDatabaseMeta:
        """Parse the <root> element attributes into FGUDatabaseMeta."""
        return FGUDatabaseMeta(
            version=root.get("version", ""),
            dataversion=root.get("dataversion", ""),
            release=root.get("release", ""),
        )

    def _parse_npc_section(self, root: ET.Element) -> list[FGUNPCRecord]:
        """Parse all <id-#####> records from the <npc> section.

        Handles two layouts:
        - Flat: <npc><id-#####> (no categories)
        - Categorised: <npc><category name="..."><id-#####>
        """
        npc_el = root.find("npc")
        if npc_el is None:
            return []
        records: list[FGUNPCRecord] = []
        for child in npc_el:
            if child.tag == "category":
                category_name = child.get("name", "")
                for npc_el_inner in child:
                    if _is_id_element(npc_el_inner.tag):
                        rec = self._parse_npc_record(npc_el_inner)
                        rec.category = category_name
                        records.append(rec)
            elif _is_id_element(child.tag):
                records.append(self._parse_npc_record(child))
        return records

    def _parse_story_section(self, root: ET.Element) -> list[FGUStoryEntry]:
        """Parse all <id-#####> records from the <encounter> section.

        FGU uses <encounter> for the module story structure (narrative rooms /
        story beats). Categories map to chapters or acts.

        Handles two layouts:
        - Flat: <encounter><id-#####>
        - Categorised: <encounter><category name="..."><id-#####>
        """
        enc_el = root.find("encounter")
        if enc_el is None:
            return []
        records: list[FGUStoryEntry] = []
        for child in enc_el:
            if child.tag == "category":
                category_name = child.get("name", "")
                for entry_el in child:
                    if _is_id_element(entry_el.tag):
                        rec = self._parse_story_record(entry_el)
                        rec.category = category_name
                        records.append(rec)
            elif _is_id_element(child.tag):
                records.append(self._parse_story_record(child))
        return records

    def _parse_notes_section(self, root: ET.Element) -> list[FGUNoteRecord]:
        """Parse all <id-#####> records from the <notes> section.

        Notes are direct children — no category wrappers observed.
        """
        notes_el = root.find("notes")
        if notes_el is None:
            return []
        records: list[FGUNoteRecord] = []
        for child in notes_el:
            if not _is_id_element(child.tag):
                continue
            records.append(self._parse_note_record(child))
        return records

    # -----------------------------------------------------------------------
    # Record parsers
    # -----------------------------------------------------------------------

    def _parse_npc_record(self, el: ET.Element) -> FGUNPCRecord:
        """Parse one <id-#####> element from the npc section."""
        record_id = el.tag
        cr_raw = _read_string(el, "cr")
        return FGUNPCRecord(
            record_id=record_id,
            name=_read_string(el, "name"),
            cr_raw=cr_raw,
            cr=_parse_cr(cr_raw),
            hp=_read_number(el, "hp"),
            ac=_read_number(el, "ac"),
            xp=_read_number(el, "xp"),
            alignment=_read_string(el, "alignment"),
            type=_read_string(el, "type"),
            size=_read_string(el, "size"),
            speed=_read_string(el, "speed"),
            hd=_read_string(el, "hd"),
            senses=_read_string(el, "senses"),
            languages=_read_string(el, "languages"),
            damage_immunities=_read_string(el, "damageimmunities"),
            damage_resistances=_read_string(el, "damageresistances"),
            damage_vulnerabilities=_read_string(el, "damagevulnerabilities"),
            condition_immunities=_read_string(el, "conditionimmunities"),
            abilities=self._parse_abilities(el),
            actions=self._parse_action_list(el, "actions", record_id),
            traits=self._parse_action_list(el, "traits", record_id),
            reactions=self._parse_action_list(el, "reactions", record_id),
            legendary_actions=self._parse_action_list(el, "legendaryactions", record_id),
            token=_read_token(el, "token"),
            description=_read_formattedtext(el, "text"),
            important_npc=_read_number(el, "important_npc"),
        )

    def _parse_abilities(self, npc_el: ET.Element) -> FGUAbilities:
        """Parse <abilities> block with nested <strength>, <dexterity> etc."""
        abilities_el = npc_el.find("abilities")
        if abilities_el is None:
            return FGUAbilities()

        def _read_ability(tag: str) -> FGUAbilityScore:
            ab_el = abilities_el.find(tag)
            if ab_el is None:
                return FGUAbilityScore()
            return FGUAbilityScore(
                score=_read_number(ab_el, "score"),
                bonus=_read_number(ab_el, "bonus"),
            )

        return FGUAbilities(
            strength=_read_ability("strength"),
            dexterity=_read_ability("dexterity"),
            constitution=_read_ability("constitution"),
            intelligence=_read_ability("intelligence"),
            wisdom=_read_ability("wisdom"),
            charisma=_read_ability("charisma"),
        )

    def _parse_action_list(
        self, parent: ET.Element, section_tag: str, npc_id: str
    ) -> list[FGUAction]:
        """Parse one of: actions, traits, reactions, legendaryactions."""
        section_el = parent.find(section_tag)
        if section_el is None:
            return []
        actions: list[FGUAction] = []
        for child in section_el:
            if not _is_id_element(child.tag):
                self._warnings.append(
                    f"NPC {npc_id} / {section_tag}: unexpected non-id child <{child.tag}>"
                )
                continue
            actions.append(
                FGUAction(
                    record_id=child.tag,
                    name=_read_string(child, "name"),
                    desc=_read_string(child, "desc"),
                )
            )
        return actions

    def _parse_story_record(self, el: ET.Element) -> FGUStoryEntry:
        """Parse one <id-#####> element from the encounter/story section."""
        return FGUStoryEntry(
            record_id=el.tag,
            name=_read_string(el, "name"),
            locked=_read_number(el, "locked"),
            public=_read_number(el, "public"),
            text_raw=_read_formattedtext(el, "text"),
            frames=_read_frames(el, "text"),
        )

    def _parse_note_record(self, el: ET.Element) -> FGUNoteRecord:
        """Parse one <id-#####> element from the notes section."""
        return FGUNoteRecord(
            record_id=el.tag,
            name=_read_string(el, "name"),
            text=_read_formattedtext(el, "text"),
            holder=_read_holder(el, "holder"),
        )


# ---------------------------------------------------------------------------
# Module-level helper functions — all pure, stateless
# ---------------------------------------------------------------------------

_ID_PATTERN = re.compile(r"^id-\d{5}$")


def _is_id_element(tag: str) -> bool:
    """Return True if `tag` matches the FGU id-##### pattern."""
    return bool(_ID_PATTERN.match(tag))


def _read_string(parent: ET.Element, tag: str) -> str:
    """Read a `type="string"` child element. Returns "" if absent."""
    el = parent.find(tag)
    if el is None:
        return ""
    return (el.text or "").strip()


def _read_number(parent: ET.Element, tag: str) -> int:
    """Read a `type="number"` child element. Returns 0 if absent or non-integer."""
    el = parent.find(tag)
    if el is None:
        return 0
    raw = (el.text or "").strip()
    try:
        return int(raw)
    except ValueError:
        return 0


def _read_token(parent: ET.Element, tag: str) -> str:
    """Read a `type="token"` child element (path string). Returns "" if absent."""
    el = parent.find(tag)
    if el is None:
        return ""
    return (el.text or "").strip()


def _read_formattedtext(parent: ET.Element, tag: str) -> str:
    """Serialise the inner XML of a `type="formattedtext"` child as a raw string.

    Uses ET.tostring() with method="unicode" to preserve all child markup.
    Returns "" if the element is absent.

    The returned string contains only the *content* of the element, not the
    outer tag itself — consistent with how FGU renders it.
    """
    el = parent.find(tag)
    if el is None:
        return ""
    # Collect inner XML: leading text + serialised children
    inner_parts: list[str] = []
    if el.text:
        inner_parts.append(el.text)
    for child in el:
        inner_parts.append(ET.tostring(child, encoding="unicode"))
    return "".join(inner_parts).strip()


def _read_frames(parent: ET.Element, tag: str) -> list[str]:
    """Extract text from all <frame> elements inside a formattedtext child.

    <frame> elements contain player-facing read-aloud text in FGU story entries.
    Returns an empty list if the element is absent or contains no <frame> children.
    """
    el = parent.find(tag)
    if el is None:
        return []
    return [
        (frame.text or "").strip()
        for frame in el.findall("frame")
        if (frame.text or "").strip()
    ]


def _read_holder(parent: ET.Element, tag: str) -> FGUNoteHolder:
    """Parse a <holder> element — reads XML *attributes*, not typed children."""
    el = parent.find(tag)
    if el is None:
        return FGUNoteHolder()
    return FGUNoteHolder(
        name=el.get("name", ""),
        owner=el.get("owner", ""),
    )


def _parse_cr(raw: str) -> float:
    """Normalise a CR string to float.

    FGU uses: "0", "1/8", "1/4", "1/2", "1" through "30".
    Unknown / empty values resolve to 0.0.
    """
    raw = raw.strip()
    if not raw:
        return 0.0
    if "/" in raw:
        parts = raw.split("/", 1)
        try:
            return int(parts[0]) / int(parts[1])
        except (ValueError, ZeroDivisionError):
            return 0.0
    try:
        return float(raw)
    except ValueError:
        return 0.0
