"""Tests for the command-line interface."""

from typer.testing import CliRunner

from hexcore import __version__
from hexcore.main import app

runner = CliRunner()


def test_help_works():
    result = runner.invoke(app, ["--help"])
    assert result.exit_code == 0
    assert "Usage" in result.output


def test_version_matches_package():
    result = runner.invoke(app, ["--version"])
    assert result.exit_code == 0
    assert result.output.strip() == f"hexcore {__version__}"


def test_no_arguments_shows_welcome_screen():
    result = runner.invoke(app, [])
    assert result.exit_code == 0
    assert "hexcore" in result.output
    assert "Firmware Analyzer" in result.output


def test_unknown_command_fails():
    result = runner.invoke(app, ["does-not-exist"])
    assert result.exit_code != 0
