import hashlib

from typer.testing import CliRunner

from hexcore.firmware.analyzer import detect_format, sha256_file
from hexcore.main import app

runner = CliRunner()


def test_sha256(tmp_path):
    path = tmp_path / "a.bin"
    path.write_bytes(b"abc" * 100_000)
    assert sha256_file(path) == hashlib.sha256(b"abc" * 100_000).hexdigest()


def test_detects_formats(tmp_path):
    samples = {
        "ELF": b"\x7fELF\x00\x00",
        "Intel HEX": b":0300000002000FEC\n:00000001FF\n",
        "Unknown (may be raw binary)": b":not really hex",
    }
    for expected, data in samples.items():
        path = tmp_path / "sample"
        path.write_bytes(data)
        assert detect_format(path) == expected


def test_info_command(tmp_path):
    path = tmp_path / "a.bin"
    path.write_bytes(b"hello")
    result = runner.invoke(app, ["firmware", "info", str(path)])
    assert result.exit_code == 0
    assert "5 bytes" in result.output


def test_missing_file():
    result = runner.invoke(app, ["firmware", "hash", "missing.bin"])
    assert result.exit_code != 0
