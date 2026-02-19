"""Abstract VTT exporter interface."""
from __future__ import annotations

from abc import ABC, abstractmethod
from pathlib import Path

from .models import VTTExportBundle


class VTTExporter(ABC):
    """Base class for all VTT export targets.

    Implement this interface for each VTT (Fantasy Grounds, Foundry, etc.).
    Generation code depends only on this interface — never on a concrete exporter.
    """

    @abstractmethod
    def export(self, bundle: VTTExportBundle, output_dir: Path) -> list[Path]:
        """Export a bundle to the given output directory.

        Returns the list of files written (e.g., the .mod path for FGU).
        """

    @property
    @abstractmethod
    def vtt_name(self) -> str:
        """Human-readable VTT name, e.g. 'Fantasy Grounds Unity'."""
