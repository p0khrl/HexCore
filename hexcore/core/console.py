import platform

from rich.console import Console
from rich.table import Table
from rich.text import Text

from hexcore import __version__

ACCENT = "#00E5A0"

BANNER = """
██  ██ █████ ██  ██  ████  ████  ████  █████
██  ██ ██     ████  ██    ██  ██ ██ ██ ██
██████ ████    ██   ██    ██  ██ ████  ████
██  ██ ██     ████  ██    ██  ██ ██ ██ ██
██  ██ █████ ██  ██  ████  ████  ██ ██ █████
"""

LOGO = """
      ▄▄████▄▄
   ▄██████████████▄
   █████▀▀▀▀▀▀█████
   ████  0101  ████
   ████  HEX   ████
   ████  1010  ████
   █████▄▄▄▄▄▄█████
   ▀██████████████▀
      ▀▀████▀▀
"""

MODULES = {
    "Device Inspector": "in progress",
    "Firmware Analyzer": "in progress",
    "Protocol Explorer": "planned",
    "Security Auditor": "planned",
    "Report Generator": "in progress",
    "Research Notebook": "planned",
}


def build_info() -> Text:
    info = Text()
    info.append(BANNER.lstrip("\n"), style=f"bold {ACCENT}")
    info.append("\nhexcore", style=f"bold {ACCENT}")
    info.append(f" v{__version__}\n")
    info.append("-" * 30 + "\n", style="grey62")

    system = {
        "OS": f"{platform.system()} {platform.release()}",
        "Python": platform.python_version(),
    }
    for label, value in system.items():
        info.append(f"{label}: ", style=ACCENT)
        info.append(f"{value}\n")

    info.append("\n")
    for name, status in MODULES.items():
        info.append(f"{name:<19}", style=ACCENT)
        color = "yellow" if status == "in progress" else "grey62"
        info.append(f"{status}\n", style=color)
    return info


def show_welcome() -> None:
    console = Console()
    screen = Table.grid(padding=(0, 3))
    screen.add_row(Text(LOGO.strip("\n"), style=ACCENT), build_info())
    console.print(screen)
    console.print("Run [bold]hexcore --help[/] for options.")
