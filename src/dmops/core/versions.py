from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path


@dataclass
class VersionRegistry:
    status: str
    entries: dict[str, str] = field(default_factory=dict)  # document_name → relative_path


_ENTRY_PATTERN = re.compile(r"-\s+([^:]+):\s+`([^`]+)`")


def load_version_registry(campaign_root: Path) -> VersionRegistry:
    """Parse VERSION.md into a VersionRegistry. Raises FileNotFoundError if absent."""
    version_file = campaign_root / "VERSION.md"
    if not version_file.exists():
        raise FileNotFoundError(
            f"VERSION.md not found at {version_file} — required by BOOTSTRAP.md"
        )
    content = version_file.read_text(encoding="utf-8")
    status_match = re.search(r"Status:\s*(\w+)", content)
    status = status_match.group(1) if status_match else "UNKNOWN"
    entries: dict[str, str] = {}
    for match in _ENTRY_PATTERN.finditer(content):
        entries[match.group(1).strip()] = match.group(2).strip()
    return VersionRegistry(status=status, entries=entries)


def validate_version_registry(registry: VersionRegistry, campaign_root: Path) -> list[str]:
    """Return list of human-readable messages for declared files that are missing."""
    missing = []
    for name, rel_path in registry.entries.items():
        full_path = campaign_root / rel_path
        if not full_path.exists():
            missing.append(f"{name}: {rel_path}")
    return missing
