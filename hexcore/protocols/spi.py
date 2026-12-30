INFO = """SPI: synchronous full-duplex bus using SCLK, MOSI, MISO and CS.
The controller provides the clock and selects a device with its CS line.
Both sides must agree on the mode (clock polarity and phase)."""


def mode_settings(mode: int) -> tuple[int, int]:
    """Return (CPOL, CPHA) for SPI mode 0 to 3."""
    if mode not in range(4):
        raise ValueError("SPI mode must be 0, 1, 2 or 3")
    return mode >> 1, mode & 1
