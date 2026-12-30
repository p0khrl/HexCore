import json
import os
from datetime import datetime, timezone
from pathlib import Path


def notes_path() -> Path:
    return Path(os.environ.get("HEXCORE_HOME", Path.home() / ".hexcore")) / "notes.json"


def load_notes() -> list[dict[str, str]]:
    path = notes_path()
    if not path.exists():
        return []
    return json.loads(path.read_text(encoding="utf-8"))


def add_note(text: str) -> None:
    notes = load_notes()
    notes.append({"time": datetime.now(timezone.utc).isoformat(timespec="seconds"), "text": text})
    path = notes_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(notes, indent=2), encoding="utf-8")


def export_notes(output: Path) -> None:
    lines = ["# HEXCORE research notes", ""]
    lines += [f"- {n['time']}: {n['text']}" for n in load_notes()]
    with output.open("x", encoding="utf-8") as file:
        file.write("\n".join(lines) + "\n")
