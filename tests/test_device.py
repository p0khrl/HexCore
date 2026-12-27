from types import SimpleNamespace

from typer.testing import CliRunner

from hexcore.main import app

runner = CliRunner()
COMPORTS = "hexcore.device.serial_info.list_ports.comports"


def test_lists_usb_port(monkeypatch):
    fake = SimpleNamespace(device="COM3", description="USB Serial", vid=0x1A86, pid=0x7523)
    monkeypatch.setattr(COMPORTS, lambda: [fake])

    result = runner.invoke(app, ["device", "list"])

    assert result.exit_code == 0
    assert "COM3" in result.output
    assert "1A86:7523" in result.output


def test_no_ports(monkeypatch):
    monkeypatch.setattr(COMPORTS, lambda: [])

    result = runner.invoke(app, ["device", "list"])

    assert result.exit_code == 0
    assert "No serial ports found" in result.output


def test_read_error(monkeypatch):
    def fail():
        raise OSError("permission denied")

    monkeypatch.setattr(COMPORTS, fail)

    result = runner.invoke(app, ["device", "list"])

    assert result.exit_code == 1
    assert "Could not read serial ports" in result.output
