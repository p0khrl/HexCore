import json
from datetime import datetime, timezone
from pathlib import Path


def write_json_report(data: dict, output: Path) -> None:
    report = {"created_at": datetime.now(timezone.utc).isoformat(), **data}
    # "x" mode refuses to overwrite an existing file, such as the firmware itself.
    with output.open("x", encoding="utf-8") as file:
        json.dump(report, file, indent=2)
