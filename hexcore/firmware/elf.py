from pathlib import Path

from elftools.common.exceptions import ELFError
from elftools.elf.elffile import ELFFile


def read_elf_header(path: Path) -> dict[str, str] | None:
    """Return basic header fields, or None if the file cannot be parsed."""
    try:
        with path.open("rb") as file:
            elf = ELFFile(file)
            return {
                "architecture": str(elf["e_machine"]).removeprefix("EM_"),
                "bits": str(elf.elfclass),
                "endianness": "little" if elf.little_endian else "big",
                "entry_point": hex(elf["e_entry"]),
            }
    except (ELFError, ValueError, KeyError):
        return None
