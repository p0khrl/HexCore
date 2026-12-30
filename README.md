# HEXCORE

A toolkit for hardware and firmware security research.

Serial device listing has not been tested with a real ESP32 or Arduino board.

## Install

```bash
git clone https://github.com/p0khrl/HexCore.git
cd HexCore
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"
```

## Commands

```bash
hexcore device list
hexcore firmware info firmware.bin --json info.json
hexcore firmware strings firmware.bin
hexcore audit firmware.bin --text report.txt
hexcore protocol info uart
hexcore protocol uart-frame 0x41
hexcore protocol i2c-address 0xA0
hexcore protocol spi-mode 0
hexcore notebook add "Found a UART header"
hexcore notebook list
hexcore notebook export notes.md
```

## Limitations

- Audit results are pattern matches, not confirmed vulnerabilities.
- Compressed or encrypted firmware is not unpacked.
- Only ASCII strings are searched.

## Testing

```bash
python -m pytest
```

Only analyze devices and firmware you own or are authorized to examine.

## License

MIT
