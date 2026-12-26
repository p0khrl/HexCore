import typer

from hexcore import __version__
from hexcore.core.console import show_welcome

app = typer.Typer(name="hexcore", add_completion=False)


def print_version(value: bool) -> None:
    if value:
        typer.echo(f"hexcore {__version__}")
        raise typer.Exit()


@app.callback(invoke_without_command=True)
def main(
    ctx: typer.Context,
    version: bool = typer.Option(
        False,
        "--version",
        callback=print_version,
        is_eager=True,
        help="Show version and exit.",
    ),
) -> None:
    """Hardware and firmware security toolkit.

    Use only on devices and firmware you are allowed to test.
    """
    if ctx.invoked_subcommand is None:
        show_welcome()
