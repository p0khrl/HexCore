# HEXCORE

A toolkit for hardware and firmware security research.

> **Status: early development (v0.5.0).** Serial port listing, firmware info,
> strings and JSON reports work. Not tested with real boards.

## Requirements

- Python 3.10 or newer
- Windows or Linux

## Installation

```bash
git clone https://github.com/p0khrl/HEXCORE.git
cd HEXCORE
```

Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
```

Windows (PowerShell):

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"
```

## Usage

```bash
hexcore              # welcome screen
hexcore --help
hexcore --version
hexcore device list  # serial ports
hexcore firmware hash firmware.bin
hexcore firmware info firmware.bin --json report.json
hexcore firmware strings firmware.bin
```

## Testing

```bash
python -m pytest
```

## Responsible use

Only analyze devices and firmware that you own or have explicit permission
to examine.
