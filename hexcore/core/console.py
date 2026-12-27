from rich.console import Console
from rich.table import Table

from hexcore import __version__

ACCENT = "#00E5A0"

MODULES = {
    "Device Inspector": "in progress",
    "Firmware Analyzer": "in progress",
    "Protocol Explorer": "planned",
    "Security Auditor": "planned",
    "Report Generator": "planned",
    "Research Notebook": "planned",
}


def show_welcome() -> None:
    console = Console()
    console.print(f"[bold {ACCENT}]HEXCORE[/] v{__version__}")
    console.print("[grey62]Hardware and firmware security research[/]\n")

    table = Table(box=None, pad_edge=False)
    table.add_column("Module")
    table.add_column("Status", style="grey62")
    for name, status in MODULES.items():
        table.add_row(name, status)

    console.print(table)
    console.print("\nRun [bold]hexcore --help[/] for options.")
