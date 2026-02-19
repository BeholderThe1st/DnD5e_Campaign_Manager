from __future__ import annotations

import typer
from rich.console import Console

generate_app = typer.Typer(help="Generate campaign content using AI.")
console = Console()


@generate_app.command("npc")
def generate_npc_command(
    campaign: str = typer.Option(..., "--campaign", "-c", help="Campaign folder name"),
    arc: str = typer.Option(..., "--arc", "-a", help='Arc name, e.g. "Arc I"'),
    location: str = typer.Option(..., "--location", "-l", help="Location key, e.g. greywatch"),
    name: str = typer.Option(..., "--name", "-n", help="NPC name to generate"),
) -> None:
    """[Phase 2] Generate an NPC profile from campaign context."""
    console.print(
        "[yellow]NPC generation is not yet implemented.[/yellow]\n"
        "This command will be available in Phase 2 once the AI integration is complete.\n\n"
        f"[dim]Requested: {name} in {location}, {arc} ({campaign})[/dim]"
    )
    raise typer.Exit(0)


@generate_app.command("faction")
def generate_faction_command(
    campaign: str = typer.Option(..., "--campaign", "-c", help="Campaign folder name"),
    arc: str = typer.Option(..., "--arc", "-a", help='Arc name, e.g. "Arc I"'),
    name: str = typer.Option(..., "--name", "-n", help="Faction name to generate"),
) -> None:
    """[Phase 2] Generate a faction profile from campaign context."""
    console.print("[yellow]Faction generation is not yet implemented (Phase 2).[/yellow]")
    raise typer.Exit(0)


@generate_app.command("session")
def generate_session_command(
    campaign: str = typer.Option(..., "--campaign", "-c", help="Campaign folder name"),
    arc: str = typer.Option(..., "--arc", "-a", help='Arc name, e.g. "Arc I"'),
    location: str = typer.Option(..., "--location", "-l", help="Location key"),
    title: str = typer.Option(..., "--title", "-t", help="Session title"),
) -> None:
    """[Phase 2] Generate a session/adventure document from campaign context."""
    console.print("[yellow]Session generation is not yet implemented (Phase 2).[/yellow]")
    raise typer.Exit(0)
