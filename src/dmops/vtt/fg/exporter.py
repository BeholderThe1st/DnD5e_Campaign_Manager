"""Fantasy Grounds Unity exporter — Phase 1 stub.

Full implementation requires:
1. Confirming FGU XML schema from an observed db.xml (see dmops-fg-db SKILL.md)
2. Creating a Broken Marches FGU campaign directory as isolated test target
3. Implementing builder.py and module.py

Until those steps are done, calling export() raises NotImplementedError.
"""
from __future__ import annotations

from pathlib import Path

from dmops.vtt.base import VTTExporter
from dmops.vtt.models import VTTExportBundle


class FGUExporter(VTTExporter):
    """Fantasy Grounds Unity .mod exporter.

    Output: a ZIP archive (<name>.mod) containing db.xml + definition.xml.
    Uses only stdlib: xml.etree.ElementTree + zipfile.

    Phase 1: stub — raises NotImplementedError.
    Phase 2: full implementation after FGU schema is confirmed from observation.
    """

    @property
    def vtt_name(self) -> str:
        return "Fantasy Grounds Unity"

    def export(self, bundle: VTTExportBundle, output_dir: Path) -> list[Path]:
        raise NotImplementedError(
            "FGUExporter.export() is not yet implemented. "
            "See .claude/skills/dmops-fg-db/SKILL.md for the implementation plan."
        )
