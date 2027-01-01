# Installation

## From source

Requires Python 3.10 or newer.

```powershell
py -m pip install -e .
py main.py --version
py main.py --device generic
```

## Developer setup

```powershell
py -m pip install -e ".[dev]"
py -m pytest
```

The MSI and automatic updater are roadmap items, not available installers in this early scaffold. Do not run an installer from an unofficial source.
