from datetime import datetime, timezone
from pathlib import Path

from hexcore.auditor.checks import Finding

NOTICE = "Pattern matches only, not confirmed vulnerabilities. No findings does not mean safe."


def format_audit(name: str, findings: list[Finding]) -> str:
    lines = [
        f"HEXCORE audit: {name}",
        f"Created: {datetime.now(timezone.utc).isoformat()}",
        NOTICE,
        "",
    ]
    if not findings:
        lines.append("No findings.")
    for f in findings:
        lines += [f"[{f.severity.upper()}] {f.title}", f"  Match: {f.evidence}", f"  Advice: {f.advice}"]
    return "\n".join(lines)


def write_text_report(text: str, output: Path) -> None:
    with output.open("x", encoding="utf-8") as file:
        file.write(text + "\n")
