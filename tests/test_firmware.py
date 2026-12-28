import hashlib
import json
import struct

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
    assert "size: 5" in result.output


def test_missing_file():
    result = runner.invoke(app, ["firmware", "hash", "missing.bin"])
    assert result.exit_code != 0


def test_strings_command(tmp_path):
    path = tmp_path / "a.bin"
    path.write_bytes(b"\x00\x01password=1234\x00ab\x00")
    result = runner.invoke(app, ["firmware", "strings", str(path)])
    assert "password=1234" in result.output
    assert "1 of 1" in result.output


def test_elf_header(tmp_path):
    ident = b"\x7fELF\x01\x01\x01" + bytes(9)
    header = struct.pack("<HHIIIIIHHHHHH", 2, 40, 1, 0x8000, 0, 0, 0, 52, 0, 0, 0, 0, 0)
    path = tmp_path / "a.elf"
    path.write_bytes(ident + header)
    result = runner.invoke(app, ["firmware", "info", str(path)])
    assert "architecture: ARM" in result.output
    assert "entry_point: 0x8000" in result.output


def test_broken_elf(tmp_path):
    path = tmp_path / "bad.elf"
    path.write_bytes(b"\x7fELF")
    result = runner.invoke(app, ["firmware", "info", str(path)])
    assert result.exit_code == 0
    assert "could not parse" in result.output


def test_json_report_does_not_overwrite(tmp_path):
    path = tmp_path / "a.bin"
    path.write_bytes(b"hello")
    report = tmp_path / "report.json"
    args = ["firmware", "info", str(path), "--json", str(report)]

    assert runner.invoke(app, args).exit_code == 0
    assert json.loads(report.read_text())["size"] == 5
    assert runner.invoke(app, args).exit_code == 1
