INFO = """I2C: synchronous bus with two lines, SDA (data) and SCL (clock).
Both lines need pull-up resistors. A controller selects a target by address.
The first byte holds a 7-bit address followed by a read/write bit."""


def decode_address(value: int) -> tuple[int, str]:
    return value >> 1, "read" if value & 1 else "write"
