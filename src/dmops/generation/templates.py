from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


@dataclass
class LoadedTemplate:
    name: str
    path: Path
    content: str


class TemplateLoader:
    """
    Loads template files at runtime from a campaign's 01_RULES/ directory.

    Templates are read from disk on each call, so changes to template files
    are always reflected without restarting. This is critical for auditability:
    the templates that govern generation are the actual files in the campaign.
    """

    def __init__(self, campaign_root: Path, rules_config: dict[str, str]) -> None:
        self._root = campaign_root
        self._rules = rules_config

    def _load(self, key: str, display_name: str) -> LoadedTemplate:
        rel_path = self._rules.get(key)
        if rel_path is None:
            raise KeyError(f"Template key {key!r} not found in dmops.toml [campaign.rules]")
        path = self._root / rel_path
        if not path.exists():
            raise FileNotFoundError(f"Template file not found: {path}")
        return LoadedTemplate(name=display_name, path=path, content=path.read_text("utf-8"))

    def load_npc_template(self) -> LoadedTemplate:
        return self._load("npc_template", "NPC Profile Template")

    def load_faction_template(self) -> LoadedTemplate:
        return self._load("faction_template", "Faction Template")

    def load_simulation_charter(self) -> LoadedTemplate:
        return self._load("simulation_charter", "Campaign Simulation Charter")

    def load_negotiation_system(self) -> LoadedTemplate:
        return self._load("negotiation_system", "Negotiation System")

    def load_enchantment_policy(self) -> LoadedTemplate:
        return self._load("enchantment_policy", "Enchantment and Consent")
