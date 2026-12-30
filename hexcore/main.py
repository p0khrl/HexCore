from pathlib import Path

import typer
from rich.console import Console
from rich.markup import escape
from rich.table import Table

from hexcore import __version__, commands
from hexcore.core.console import show_welcome
from hexcore.device.serial_info import get_serial_ports
from hexcore.firmware.analyzer import detect_format, sha256_file
from hexcore.firmware.elf import read_elf_header
from hexcore.firmware.strings import extract_strings
from hexcore.reports.json_report import write_json_report

app = typer.Typer(name="hexcore", add_completion=False)
device_app = typer.Typer(help="Inspect connected serial devices.", no_args_is_help=True)
app.add_typer(device_app, name="device")
firmware_app = typer.Typer(help="Analyze firmware files.", no_args_is_help=True)
app.add_typer(firmware_app, name="firmware")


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


@device_app.command("list")
def list_devices() -> None:
    """List available serial ports."""
    try:
        ports = get_serial_ports()
    except OSError as error:
        typer.echo(f"Could not read serial ports: {error}", err=True)
        raise typer.Exit(code=1)

    console = Console()
    if not ports:
        console.print("No serial ports found.")
        return

    table = Table("Port", "Description", "USB VID:PID")
    for port in ports:
        table.add_row(escape(port.device), escape(port.description), port.usb_id or "-")
    console.print(table)


FirmwareFile = typer.Argument(..., exists=True, dir_okay=False, help="Firmware file.")


@firmware_app.command("hash")
def hash_firmware(path: Path = FirmwareFile) -> None:
    """Print the SHA-256 hash of a file."""
    try:
        typer.echo(sha256_file(path))
    except OSError as error:
        typer.echo(f"Could not read file: {error}", err=True)
        raise typer.Exit(code=1)


@firmware_app.command("info")
def firmware_info(
    path: Path = FirmwareFile,
    json_file: Path = typer.Option(None, "--json", help="Save a JSON report."),
) -> None:
    """Show file size, format, SHA-256 and ELF details."""
    try:
        data = {
            "file": path.name,
            "size": path.stat().st_size,
            "format": detect_format(path),
            "sha256": sha256_file(path),
        }
        if data["format"] == "ELF":
            data.update(read_elf_header(path) or {"elf_header": "could not parse"})
        if json_file:
            write_json_report(data, json_file)
    except FileExistsError:
        typer.echo(f"{json_file} already exists. Choose another name.", err=True)
        raise typer.Exit(code=1)
    except OSError as error:
        typer.echo(f"File error: {error}", err=True)
        raise typer.Exit(code=1)

    for key, value in data.items():
        typer.echo(f"{key}: {value}")


@firmware_app.command("strings")
def firmware_strings(
    path: Path = FirmwareFile,
    min_length: int = typer.Option(4, "--min", min=1, help="Shortest string."),
    limit: int = typer.Option(50, "--limit", min=1, help="Most lines to show."),
) -> None:
    """Show readable ASCII text found in a file."""
    try:
        found = extract_strings(path, min_length)
    except OSError as error:
        typer.echo(f"Could not read file: {error}", err=True)
        raise typer.Exit(code=1)

    for text in found[:limit]:
        typer.echo(text)
    typer.echo(f"Showing {min(limit, len(found))} of {len(found)} strings.")


app.command("audit")(commands.audit)
app.add_typer(commands.protocol_app, name="protocol")
app.add_typer(commands.notebook_app, name="notebook")
