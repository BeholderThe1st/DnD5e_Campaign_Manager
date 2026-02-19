from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path
from typing import Optional


CANON_STATUS_PATTERN = re.compile(
    r"#\s*Canon Status\s*\n"
    r"Layer:\s*(?P<layer>[^\n]+)\n"
    r"Intended Directory:\s*(?P<directory>[^\n]+)\n"
    r"Promotion Date:[ \t]*(?P<promotion_date>[^\n]*)",
    re.IGNORECASE,
)


@dataclass
class ParsedFile:
    path: Path
    layer: Optional[str]
    intended_directory: Optional[str]
    promotion_date: Optional[str]
    raw_content: str
    has_canon_status: bool


def parse_markdown_file(path: Path) -> ParsedFile:
    """
    Read a markdown file and extract its Canon Status header if present.

    Many existing Broken Marches files predate the Canon Status header format.
    These are handled gracefully: has_canon_status=False, all metadata fields None.
    """
    content = path.read_text(encoding="utf-8")
    match = CANON_STATUS_PATTERN.search(content)
    if match:
        return ParsedFile(
            path=path,
            layer=match.group("layer").strip(),
            intended_directory=match.group("directory").strip(),
            promotion_date=match.group("promotion_date").strip() or None,
            raw_content=content,
            has_canon_status=True,
        )
    return ParsedFile(
        path=path,
        layer=None,
        intended_directory=None,
        promotion_date=None,
        raw_content=content,
        has_canon_status=False,
    )


def scan_layer_directory(directory: Path) -> list[ParsedFile]:
    """
    Recursively scan a directory for .md files and parse each.

    Returns an empty list if the directory does not exist,
    rather than raising an error (many layer/location dirs may not exist yet).
    """
    if not directory.exists():
        return []
    return [parse_markdown_file(p) for p in sorted(directory.rglob("*.md"))]
