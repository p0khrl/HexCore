from dataclasses import dataclass

from serial.tools import list_ports


@dataclass
class SerialPort:
    device: str
    description: str
    usb_id: str | None


def get_serial_ports() -> list[SerialPort]:
    ports = []
    for info in sorted(list_ports.comports(), key=lambda p: p.device):
        usb_id = None
        if info.vid is not None and info.pid is not None:
            usb_id = f"{info.vid:04X}:{info.pid:04X}"
        ports.append(SerialPort(info.device, info.description, usb_id))
    return ports
