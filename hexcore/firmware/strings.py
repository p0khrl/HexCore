import re
from pathlib import Path


def extract_strings(path: Path, min_length: int = 4) -> list[str]:
    pattern = rb"[\x20-\x7e]{%d,}" % min_length
    return [match.decode("ascii") for match in re.findall(pattern, path.read_bytes())]
