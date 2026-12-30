from rich import box
from rich.console import Console, Group
from rich.panel import Panel
from rich.table import Table
from rich.text import Text

from hexcore import __version__
from hexcore.core import sysinfo

PURPLE = "#C6A0F6"
BLUE = "#8AADF4"
PINK = "#F5BDE6"
GREEN = "#A6DA95"
GREY = "#6E738D"

# Each letter is one coloured "pixel"; a dot is empty space.
PIXELS = (
    "...b..b..b...",
    "...b..b..b...",
    ".ppppppppppp.",
    "bp.........pb",
    ".p.kk...kk.p.",
    "bp.kk...kk.pb",
    ".p.........p.",
    "bp...bbb...pb",
    ".ppppppppppp.",
    "...b..b..b...",
    "...b..b..b...",
)
COLORS = {"p": PURPLE, "b": BLUE, "k": PINK}

MODULES = {
    "Device Inspector": "experimental",
    "Firmware Analyzer": "ready",
    "Protocol Explorer": "ready",
    "Security Auditor": "ready",
    "Report Generator": "ready",
    "Research Notebook": "ready",
}



def mascot() -> Text:
    art = Text()
    for row in PIXELS:
        for pixel in row:
            art.append("██" if pixel in COLORS else "  ", style=COLORS.get(pixel, ""))
        art.append("\n")
    return art


def panel(title: str, content: Table, color: str) -> Panel:
    return Panel(
        content, title=f"[{color}]{title}[/]", title_align="left",
        border_style=GREY, box=box.ROUNDED,
    )


def system_panel() -> Panel:
    table = Table.grid(padding=(0, 2))
    for label, value in sysinfo.system_rows():
        table.add_row(Text(label, style=f"bold {BLUE}"), Text(value))
    return panel("System", table, BLUE)


def usage_panel() -> Panel:
    table = Table.grid(padding=(0, 1))
    for label, used, total, percent in sysinfo.usage_rows():
        filled = round(percent / 10)
        bar = Text("■" * filled, style=GREEN)
        bar.append("■" * (10 - filled), style=GREY)
        size = f"{used / 1024**3:.1f} / {total / 1024**3:.1f} GiB"
        table.add_row(Text(label, style=f"bold {PURPLE}"), size, bar, f"{percent:.0f}%")
    return panel("Hardware", table, PURPLE)


def module_panel() -> Panel:
    table = Table.grid(padding=(0, 2))
    for name, status in MODULES.items():
        color = "yellow" if status == "experimental" else GREEN
        table.add_row(name, Text(status, style=color))
    return panel("Modules", table, PINK)


def show_welcome() -> None:
    console = Console()
    title = Text("hexcore", style=f"bold {PURPLE}")
    title.append(f" v{__version__}", style=GREY)
    panels = Group(title, system_panel(), usage_panel(), module_panel())

    # Put the mascot beside the boxes only when the window is wide enough.
    if console.width >= 90:
        screen = Table.grid(padding=(0, 3))
        screen.add_column(width=26, no_wrap=True)
        screen.add_column()
        screen.add_row(mascot(), panels)
        console.print(screen)
    else:
        console.print(mascot())
        console.print(panels)

    dots = Text()
    for color in (GREY, BLUE, PINK, PURPLE, GREEN):
        dots.append("● ", style=color)
    console.print(dots)
    console.print("Run [bold]hexcore --help[/] for options.")
