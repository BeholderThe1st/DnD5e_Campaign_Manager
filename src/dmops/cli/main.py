import typer

from .campaign import campaign_app
from .generate import generate_app

app = typer.Typer(
    name="dmops",
    help="DM-OPS: Dungeon Master Operations Platform.",
    no_args_is_help=True,
)

app.add_typer(generate_app, name="generate")
app.add_typer(campaign_app, name="campaign")


if __name__ == "__main__":
    app()
