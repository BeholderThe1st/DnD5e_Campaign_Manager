"""Fantasy Grounds Unity db.xml reader — MCP tool handlers.

Each function is a standalone callable (testable without an MCP server).
The register(app) function attaches them all to a FastMCP instance.

All tools:
- Accept campaign_path: str (multi-campaign isolation — never hardcoded)
- Return dict (FastMCP auto-serializes to JSON TextContent)
- Return {"error": ...} on known failure conditions (FileNotFoundError, not-found)
- Use dataclasses.asdict() for FGU model serialization
"""
from __future__ import annotations

import dataclasses
from pathlib import Path
from typing import TYPE_CHECKING, Any

from dmops.vtt.fg.reader import FGUReader

if TYPE_CHECKING:
    from mcp.server.fastmcp import FastMCP

# ---------------------------------------------------------------------------
# Tool handler functions — pure Python, testable without MCP
# ---------------------------------------------------------------------------


def dmops_fg_campaign_summary(campaign_path: str) -> dict[str, Any]:
    """Return metadata and record counts for a Fantasy Grounds campaign.

    Args:
        campaign_path: Absolute path to the FGU campaign directory (contains db.xml).

    Returns:
        Dict with db version info and counts for npcs, story entries, and notes.
    """
    try:
        reader = FGUReader(Path(campaign_path))
        db = reader.read()
    except FileNotFoundError as exc:
        return {"error": str(exc)}

    return {
        "campaign_path": campaign_path,
        "db_version": db.meta.version,
        "dataversion": db.meta.dataversion,
        "release": db.meta.release,
        "counts": {
            "npcs": len(db.npcs),
            "story": len(db.story),
            "notes": len(db.notes),
        },
        "parse_warnings": db.parse_warnings,
    }


def dmops_fg_list_npcs(campaign_path: str) -> dict[str, Any]:
    """List all NPCs in a Fantasy Grounds campaign (summary fields only).

    Args:
        campaign_path: Absolute path to the FGU campaign directory.

    Returns:
        Dict with a list of NPC summaries: record_id, name, cr, hp, ac,
        type, size, alignment, token, important_npc, category.
    """
    try:
        reader = FGUReader(Path(campaign_path))
        db = reader.read()
    except FileNotFoundError as exc:
        return {"error": str(exc)}

    return {
        "campaign_path": campaign_path,
        "count": len(db.npcs),
        "npcs": [
            {
                "record_id": npc.record_id,
                "name": npc.name,
                "cr": npc.cr,
                "cr_raw": npc.cr_raw,
                "hp": npc.hp,
                "ac": npc.ac,
                "xp": npc.xp,
                "type": npc.type,
                "size": npc.size,
                "alignment": npc.alignment,
                "token": npc.token,
                "important_npc": npc.important_npc,
                "category": npc.category,
            }
            for npc in db.npcs
        ],
    }


def dmops_fg_get_npc(campaign_path: str, record_id: str) -> dict[str, Any]:
    """Get the full details of a single NPC by record_id.

    Args:
        campaign_path: Absolute path to the FGU campaign directory.
        record_id: FGU record ID in id-##### format (e.g. "id-00001").

    Returns:
        Full NPC record as a nested dict, or {"error": ...} if not found.
    """
    try:
        reader = FGUReader(Path(campaign_path))
        db = reader.read()
    except FileNotFoundError as exc:
        return {"error": str(exc)}

    for npc in db.npcs:
        if npc.record_id == record_id:
            return dataclasses.asdict(npc)

    return {"error": f"NPC record_id '{record_id}' not found in {campaign_path}"}


def dmops_fg_list_story(campaign_path: str) -> dict[str, Any]:
    """List all story entries in a Fantasy Grounds campaign (summary fields only).

    Story entries come from the <encounter> section of db.xml — FGU's module
    story structure. Each entry is one narrative room or story beat.
    Categories map to chapters or acts.

    Args:
        campaign_path: Absolute path to the FGU campaign directory.

    Returns:
        Dict with a list of story entry summaries: record_id, name, category,
        locked, public, frame_count.
    """
    try:
        reader = FGUReader(Path(campaign_path))
        db = reader.read()
    except FileNotFoundError as exc:
        return {"error": str(exc)}

    return {
        "campaign_path": campaign_path,
        "count": len(db.story),
        "story": [
            {
                "record_id": entry.record_id,
                "name": entry.name,
                "category": entry.category,
                "locked": entry.locked,
                "public": entry.public,
                "frame_count": len(entry.frames),
            }
            for entry in db.story
        ],
    }


def dmops_fg_get_story_entry(campaign_path: str, record_id: str) -> dict[str, Any]:
    """Get the full content of a single story entry by record_id.

    Args:
        campaign_path: Absolute path to the FGU campaign directory.
        record_id: FGU record ID in id-##### format.

    Returns:
        Full story entry including text_raw (inner XML) and extracted frames,
        or {"error": ...} if not found.
    """
    try:
        reader = FGUReader(Path(campaign_path))
        db = reader.read()
    except FileNotFoundError as exc:
        return {"error": str(exc)}

    for entry in db.story:
        if entry.record_id == record_id:
            return dataclasses.asdict(entry)

    return {"error": f"Story entry record_id '{record_id}' not found in {campaign_path}"}


def dmops_fg_list_notes(campaign_path: str) -> dict[str, Any]:
    """List all GM notes in a Fantasy Grounds campaign.

    Args:
        campaign_path: Absolute path to the FGU campaign directory.

    Returns:
        Dict with a list of note summaries: record_id, name, holder_name.
        (Full text is excluded from the list view — use dmops_fg_get_note.)
    """
    try:
        reader = FGUReader(Path(campaign_path))
        db = reader.read()
    except FileNotFoundError as exc:
        return {"error": str(exc)}

    return {
        "campaign_path": campaign_path,
        "count": len(db.notes),
        "notes": [
            {
                "record_id": note.record_id,
                "name": note.name,
                "holder_name": note.holder.name,
            }
            for note in db.notes
        ],
    }


def dmops_fg_get_note(campaign_path: str, record_id: str) -> dict[str, Any]:
    """Get the full content of a single GM note by record_id.

    Args:
        campaign_path: Absolute path to the FGU campaign directory.
        record_id: FGU record ID in id-##### format.

    Returns:
        Full note record including text (raw inner XML), or {"error": ...}.
    """
    try:
        reader = FGUReader(Path(campaign_path))
        db = reader.read()
    except FileNotFoundError as exc:
        return {"error": str(exc)}

    for note in db.notes:
        if note.record_id == record_id:
            return dataclasses.asdict(note)

    return {"error": f"Note record_id '{record_id}' not found in {campaign_path}"}


# ---------------------------------------------------------------------------
# Registration
# ---------------------------------------------------------------------------

_TOOLS = [
    dmops_fg_campaign_summary,
    dmops_fg_list_npcs,
    dmops_fg_get_npc,
    dmops_fg_list_story,
    dmops_fg_get_story_entry,
    dmops_fg_list_notes,
    dmops_fg_get_note,
]


def register(app: "FastMCP") -> None:
    """Register all FGU reader tools on the given FastMCP instance.

    Call this from dmops.mcp.server after creating the FastMCP app:

        from dmops.mcp.tools import fg_reader
        fg_reader.register(app)
    """
    for tool_fn in _TOOLS:
        app.add_tool(tool_fn)
