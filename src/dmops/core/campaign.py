from __future__ import annotations

from pathlib import Path

try:
    import tomllib
except ImportError:
    import tomli as tomllib  # type: ignore[no-redef]

from .layers import Layer


class Campaign:
    """
    Represents a single campaign workspace.

    All file path resolution for a campaign routes through this class,
    enforcing multi-campaign isolation: no operation ever reaches outside
    self.root without explicit intent.
    """

    def __init__(self, root: Path) -> None:
        if not root.exists():
            raise FileNotFoundError(f"Campaign directory not found: {root}")
        config_path = root / "dmops.toml"
        if not config_path.exists():
            raise FileNotFoundError(
                f"dmops.toml not found in {root}. "
                "Run the migration script or create a campaign config."
            )
        self.root = root
        self.name = root.name
        with open(config_path, "rb") as f:
            self._config = tomllib.load(f)

    @property
    def display_name(self) -> str:
        return self._config["campaign"].get("display_name", self.name)

    @property
    def default_arc(self) -> str:
        return self._config["campaign"].get("default_arc", "Arc I")

    @property
    def rules(self) -> dict[str, str]:
        return self._config["campaign"]["rules"]

    @property
    def structure(self) -> dict[str, str]:
        return self._config["campaign"]["structure"]

    def rules_path(self, key: str) -> Path:
        """Resolve a rules file by its dmops.toml rules config key."""
        if key not in self.rules:
            raise KeyError(f"Rules key {key!r} not found in dmops.toml [campaign.rules]")
        return self.root / self.rules[key]

    def layer_base_dir(self, layer: Layer) -> Path:
        """Resolve the base directory for a given layer."""
        key = layer.output_dir_key()
        if key not in self.structure:
            raise KeyError(f"Structure key {key!r} not found in dmops.toml [campaign.structure]")
        return self.root / self.structure[key]

    def resolve_content_dir(
        self, layer: Layer, arc: str, location: str, subdir: str = ""
    ) -> Path:
        """
        Resolve the full path for content at arc/location/subdir within a layer.

        Example:
            resolve_content_dir(Layer.GAME_PREP, "Arc I", "greywatch", "NPCs")
            → <root>/04_GAME PREP/Arc I/Greywatch/NPCs
        """
        base = self.layer_base_dir(layer) / arc / location.title()
        if subdir:
            return base / subdir
        return base
