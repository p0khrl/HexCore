from typer.testing import CliRunner

from hexcore.auditor.checks import audit_file
from hexcore.main import app

runner = CliRunner()


def test_audit_finds_and_masks_secret(tmp_path):
    path = tmp_path / "a.bin"
    path.write_bytes(b"\x00password=SuperSecret99\x00")

    result = runner.invoke(app, ["audit", str(path)])

    assert result.exit_code == 0
    assert "MEDIUM" in result.output
    assert "SuperSecret99" not in result.output


def test_audit_clean_file(tmp_path):
    path = tmp_path / "a.bin"
    path.write_bytes(b"hello world")
    assert audit_file(path) == []


def test_protocol_decoding():
    frame = runner.invoke(app, ["protocol", "uart-frame", "0x41"])
    address = runner.invoke(app, ["protocol", "i2c-address", "0xA1"])
    mode = runner.invoke(app, ["protocol", "spi-mode", "3"])

    assert "0 10000010 1" in frame.output
    assert "0x50" in address.output and "read" in address.output
    assert "CPOL=1 CPHA=1" in mode.output


def test_bad_protocol_input():
    assert runner.invoke(app, ["protocol", "uart-frame", "999"]).exit_code == 1
    assert runner.invoke(app, ["protocol", "spi-mode", "7"]).exit_code == 1


def test_notebook(tmp_path, monkeypatch):
    monkeypatch.setenv("HEXCORE_HOME", str(tmp_path))
    out = tmp_path / "notes.md"

    runner.invoke(app, ["notebook", "add", "UART pins found"])
    listed = runner.invoke(app, ["notebook", "list"])
    runner.invoke(app, ["notebook", "export", str(out)])

    assert "UART pins found" in listed.output
    assert "UART pins found" in out.read_text(encoding="utf-8")
