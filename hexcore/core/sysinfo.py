import os
import platform
import socket
import time
from pathlib import Path

import psutil


def os_name() -> str:
    release = platform.release()
    # Windows 11 still reports release "10"; the build number tells them apart.
    if platform.system() == "Windows" and release == "10":
        if int(platform.version().split(".")[-1]) >= 22000:
            release = "11"
    return f"{platform.system()} {release} {platform.machine()}"


def cpu_name() -> str:
    try:
        if platform.system() == "Windows":
            import winreg

            key_path = r"HARDWARE\DESCRIPTION\System\CentralProcessor\0"
            with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, key_path) as key:
                return winreg.QueryValueEx(key, "ProcessorNameString")[0].strip()
        for line in Path("/proc/cpuinfo").read_text().splitlines():
            if line.startswith("model name"):
                return line.split(":", 1)[1].strip()
    except OSError:
        pass
    return platform.processor() or "unknown"


def uptime() -> str:
    minutes = int(time.time() - psutil.boot_time()) // 60
    days, minutes = divmod(minutes, 1440)
    hours, minutes = divmod(minutes, 60)
    return f"{days}d {hours}h {minutes}m"


def system_rows() -> list[tuple[str, str]]:
    return [
        ("OS", os_name()),
        ("HOST", socket.gethostname()),
        ("PYTHON", platform.python_version()),
        ("CPU", cpu_name()),
        ("UPTIME", uptime()),
    ]


def usage_rows() -> list[tuple[str, int, int, float]]:
    """Return (label, used bytes, total bytes, percent) for RAM and disk."""
    ram = psutil.virtual_memory()
    rows = [("RAM", ram.total - ram.available, ram.total, ram.percent)]
    try:
        root = os.path.abspath(os.sep)
        disk = psutil.disk_usage(root)
        rows.append(("DISK", disk.used, disk.total, disk.percent))
    except OSError:
        pass
    return rows
