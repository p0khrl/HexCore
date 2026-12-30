"""Audit, protocol and notebook commands."""

from dataclasses import asdict
from pathlib import Path

import typer

from hexcore.auditor.checks import audit_file
from hexcore.notebook import research
from hexcore.protocols import i2c, spi, uart
from hexcore.reports.json_report import write_json_report
from hexcore.reports.text_report import format_audit, write_text_report

protocol_app = typer.Typer(help="Learn and decode UART, SPI and I2C.", no_args_is_help=True)
notebook_app = typer.Typer(help="Keep research notes.", no_args_is_help=True)


def fail(message: str) -> None:
    typer.echo(message, err=True)
    raise typer.Exit(code=1)


def parse_byte(text: str) -> int:
    try:
        value = int(text, 0)
    except ValueError:
        fail(f"Not a number: {text}")
    if not 0 <= value <= 255:
        fail("Value must be between 0 and 255.")
    return value


def audit(
    path: Path = typer.Argument(..., exists=True, dir_okay=False),
    json_file: Path = typer.Option(None, "--json", help="Save a JSON report."),
    text_file: Path = typer.Option(None, "--text", help="Save a text report."),
) -> None:
    """Check a file for possibly exposed secrets and weak settings."""
    try:
        findings = audit_file(path)
        report = format_audit(path.name, findings)
        if json_file:
            write_json_report({"file": path.name, "findings": [asdict(f) for f in findings]}, json_file)
        if text_file:
            write_text_report(report, text_file)
    except FileExistsError as error:
        fail(f"{error.filename} already exists. Choose another name.")
    except OSError as error:
        fail(f"File error: {error}")
    typer.echo(report)


@protocol_app.command("info")
def protocol_info(name: str) -> None:
    """Explain uart, spi or i2c."""
    modules = {"uart": uart, "spi": spi, "i2c": i2c}
    if name.lower() not in modules:
        fail("Choose uart, spi or i2c.")
    typer.echo(modules[name.lower()].INFO)


@protocol_app.command("uart-frame")
def uart_frame(byte: str) -> None:
    """Show the 8N1 bits for a byte, for example 0x41."""
    typer.echo(uart.frame_8n1(parse_byte(byte)))


@protocol_app.command("i2c-address")
def i2c_address(byte: str) -> None:
    """Decode the first byte of an I2C transfer, for example 0xA0."""
    address, direction = i2c.decode_address(parse_byte(byte))
    typer.echo(f"Address: 0x{address:02X}  Direction: {direction}")


@protocol_app.command("spi-mode")
def spi_mode(mode: int) -> None:
    """Show CPOL and CPHA for an SPI mode."""
    try:
        cpol, cpha = spi.mode_settings(mode)
    except ValueError as error:
        fail(str(error))
    typer.echo(f"CPOL={cpol} CPHA={cpha}")


@notebook_app.command("add")
def note_add(text: str) -> None:
    """Save a note."""
    try:
        research.add_note(text)
    except (OSError, ValueError) as error:
        fail(f"Could not save note: {error}")
    typer.echo("Saved.")


@notebook_app.command("list")
def note_list() -> None:
    """Show saved notes."""
    try:
        notes = research.load_notes()
    except (OSError, ValueError) as error:
        fail(f"Could not read notes: {error}")
    for note in notes:
        typer.echo(f"{note['time']}  {note['text']}")
    if not notes:
        typer.echo("No notes yet.")


@notebook_app.command("export")
def note_export(output: Path) -> None:
    """Export notes to a Markdown file."""
    try:
        research.export_notes(output)
    except (OSError, ValueError) as error:
        fail(f"Could not export notes: {error}")
    typer.echo(f"Exported to {output}")
