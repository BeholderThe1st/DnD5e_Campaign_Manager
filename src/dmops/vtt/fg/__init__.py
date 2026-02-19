"""Fantasy Grounds Unity sub-package — exporter stub, db.xml reader, and NPC writer."""
from __future__ import annotations

from .exporter import FGUExporter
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
from .reader import FGUReader
from .writer import FGUNPCWriter

__all__ = [
    # Exporter (existing stub)
    "FGUExporter",
    # Reader
    "FGUReader",
    # Writer
    "FGUNPCWriter",
    # Models
    "FGUDatabase",
    "FGUDatabaseMeta",
    "FGUNPCRecord",
    "FGUStoryEntry",
    "FGUNoteRecord",
    "FGUAbilities",
    "FGUAbilityScore",
    "FGUAction",
    "FGUNoteHolder",
]
