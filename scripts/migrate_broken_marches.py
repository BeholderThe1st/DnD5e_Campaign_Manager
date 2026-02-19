"""
One-time migration script: copies Broken Marches content into the DM-OPS campaign structure.

Usage:
    uv run python scripts/migrate_broken_marches.py

This script is idempotent — running it twice does not corrupt anything.
The source directory is never modified or deleted.
"""
from __future__ import annotations

import shutil
from pathlib import Path

SOURCE = Path(r"E:\CLI\Broken_Marches")
DEST = Path(__file__).parent.parent / "campaigns" / "broken_marches"

REQUIRED_FILES = [
    "VERSION.md",
    "BOOTSTRAP.md",
    "01_RULES/03a_NPC_Profile_Template_v1.1.md",
    "01_RULES/03_Faction_Template_v1.1.md",
    "01_RULES/02_Campaign_Simulation_Charter_v1.2.md",
    "02_CANON/World/01_World_Axioms_v1.0.md",
]

DMOPS_TOML = """\
[campaign]
name = "broken_marches"
display_name = "The Broken Marches"
version_file = "VERSION.md"
default_arc = "Arc I"

[campaign.rules]
npc_template = "01_RULES/03a_NPC_Profile_Template_v1.1.md"
faction_template = "01_RULES/03_Faction_Template_v1.1.md"
simulation_charter = "01_RULES/02_Campaign_Simulation_Charter_v1.2.md"
negotiation_system = "01_RULES/04_Negotiation_System_v1.6.md"
enchantment_policy = "01_RULES/05_Enchantment_and_Consent_v1.1.md"
promotion_rules = "06_EVOLUTION QUEUE/11_Promotion_Rules_Framework_v1.0.md"

[campaign.structure]
brainstorm_dir = "05_BRAINSTORM"
simulation_dir = "03_SIMULATION"
canon_dir = "02_CANON"
game_prep_dir = "04_GAME PREP"
evolution_dir = "06_EVOLUTION QUEUE"
"""


def main() -> None:
    if not SOURCE.exists():
        print(f"ERROR: Source directory not found: {SOURCE}")
        print("Ensure E:\\CLI\\Broken_Marches exists before running this script.")
        raise SystemExit(1)

    print(f"Source : {SOURCE}")
    print(f"Dest   : {DEST}")
    print()

    print("Copying files...")
    shutil.copytree(SOURCE, DEST, dirs_exist_ok=True)
    print(f"  Copied {sum(1 for _ in DEST.rglob('*') if _.is_file())} files.")

    config_path = DEST / "dmops.toml"
    config_path.write_text(DMOPS_TOML, encoding="utf-8")
    print(f"  Wrote {config_path.name}")
    print()

    print("Validating required files...")
    missing = [f for f in REQUIRED_FILES if not (DEST / f).exists()]
    if missing:
        print("MISSING FILES:")
        for m in missing:
            print(f"  - {m}")
        raise SystemExit(1)

    print("  All required files present.")
    print()
    print("Migration successful.")
    print(f"Campaign ready at: {DEST}")
    print()
    print("Next step: uv run dmops campaign list")


if __name__ == "__main__":
    main()
