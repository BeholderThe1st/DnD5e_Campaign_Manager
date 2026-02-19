"""Canon conflict detection — stub for Phase 2."""
from __future__ import annotations

from .reader import ParsedFile


def detect_conflicts(entries: list[ParsedFile]) -> list[str]:
    """
    Detect canon conflicts across a list of parsed files.

    Phase 2 implementation will check for:
    - Duplicate canon fact declarations
    - Contradicting layer claims
    - Missing compliance declarations on Canon-layer files

    Returns a list of human-readable conflict descriptions.
    """
    raise NotImplementedError("Canon conflict detection not yet implemented (Phase 2).")
