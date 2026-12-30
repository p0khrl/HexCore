import re
from dataclasses import dataclass
from pathlib import Path

from hexcore.firmware.strings import extract_strings


@dataclass
class Finding:
    severity: str
    title: str
    evidence: str
    advice: str


RULES = (
    ("high", "Possible private key", r"-----BEGIN [A-Z ]*PRIVATE KEY-----",
     "Do not ship private keys in firmware. Replace any exposed key."),
    ("high", "Possible AWS access key ID", r"\bAKIA[0-9A-Z]{16}\b",
     "Revoke the key and use short-lived, per-device credentials."),
    ("high", "Possible credentials in URL", r"\b[a-z]+://[^/\s:@]+:[^/\s:@]+@",
     "Remove credentials from URLs."),
    ("medium", "Possible hardcoded password or secret",
     r"(?i)(password|passwd|secret|api_?key|token)\s*[=:]\s*[^\s%]{4,}",
     "Store secrets in protected storage, unique to each device."),
    ("low", "Unencrypted HTTP URL", r"\bhttp://[^\s\"']+",
     "Use HTTPS if this address is used to send or receive data."),
    ("info", "Debug-related text", r"(?i)\b(jtag|telnetd|debug mode)\b",
     "Check that debug interfaces are disabled in release builds."),
)


def mask(text: str) -> str:
    """Hide most of a match so reports do not spread secrets."""
    return text[:8] + "..." if len(text) > 8 else text[:4] + "..."


def audit_file(path: Path) -> list[Finding]:
    findings = []
    seen = set()
    for line in extract_strings(path):
        for severity, title, pattern, advice in RULES:
            match = re.search(pattern, line)
            if match and (title, match.group()) not in seen:
                seen.add((title, match.group()))
                findings.append(Finding(severity, title, mask(match.group()), advice))
    order = ["high", "medium", "low", "info"]
    return sorted(findings, key=lambda f: order.index(f.severity))
