# HEXCORE

A toolkit for hardware and firmware security research.

> **Status: early development (v0.1.0).** Only the command-line foundation
> works. No device or firmware analysis is implemented yet.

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
```

## Testing

```bash
python -m pytest
```

## Responsible use

Only analyze devices and firmware that you own or have explicit permission
to examine.

## License

MIT. See [LICENSE](LICENSE).
