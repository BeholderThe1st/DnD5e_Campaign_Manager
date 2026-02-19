from __future__ import annotations

from pathlib import Path

import typer
from rich.console import Console
from rich.table import Table

campaign_app = typer.Typer(help="Campaign management commands.")
console = Console()

# Resolve campaigns/ directory relative to this file's location in the installed package.
# Structure: src/dmops/cli/campaign.py → ../../../../campaigns/
_CAMPAIGNS_DIR = Path(__file__).parent.parent.parent.parent / "campaigns"


@campaign_app.command("list")
def list_campaigns() -> None:
    """List all campaigns found in the campaigns/ directory."""
    if not _CAMPAIGNS_DIR.exists():
        console.print(f"[red]Campaigns directory not found: {_CAMPAIGNS_DIR}[/red]")
        raise typer.Exit(1)

    table = Table(title="DM-OPS Campaigns")
    table.add_column("Name", style="cyan", no_wrap=True)
    table.add_column("Display Name", style="white")
    table.add_column("Config", style="green")
    table.add_column("Status", style="bold")

    found_any = False
    for d in sorted(_CAMPAIGNS_DIR.iterdir()):
        if not d.is_dir() or d.name.startswith("."):
            continue
        found_any = True
        config_path = d / "dmops.toml"
        if config_path.exists():
            try:
                from dmops.core.campaign import Campaign
                campaign = Campaign(d)
                display = campaign.display_name
                config_status = "dmops.toml"
                status = "[green]OK[/green]"
            except Exception as exc:
                display = "-"
                config_status = "dmops.toml"
                status = f"[red]Error: {exc}[/red]"
        else:
            display = "-"
            config_status = "[red]MISSING[/red]"
            status = "[yellow]No config[/yellow]"
        table.add_row(d.name, display, config_status, status)

    if not found_any:
        console.print("[yellow]No campaigns found. Run the migration script to add one.[/yellow]")
        return

    console.print(table)
