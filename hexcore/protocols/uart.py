INFO = """UART: asynchronous serial link using TX, RX and GND.
Both sides must use the same baud rate and frame format.
A common format is 8N1: 1 start bit, 8 data bits, no parity, 1 stop bit."""


def frame_8n1(value: int) -> str:
    """Bits in the order they appear on the wire (data is sent LSB first)."""
    data = format(value, "08b")[::-1]
    return f"0 {data} 1"
