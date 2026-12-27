import hashlib
from pathlib import Path

from intelhex import IntelHex, IntelHexError


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as file:
        while chunk := file.read(65536):
            digest.update(chunk)
    return digest.hexdigest()


def detect_format(path: Path) -> str:
    with path.open("rb") as file:
        start = file.read(4)

    if start == b"\x7fELF":
        return "ELF"

    if start.startswith(b":"):
        try:
            IntelHex().loadhex(str(path))
            return "Intel HEX"
        except (IntelHexError, UnicodeDecodeError):
            pass

    return "Unknown (may be raw binary)"
