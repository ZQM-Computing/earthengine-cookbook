# Installation

## Current offline pattern

The current NDVI fixture computes a value from bundled numeric samples using the Python standard library. The Earth Engine API, an Earth Engine account, authentication, cloud access, and network calls are **not required**.

Requirements:
- Python 3.11 or newer.
- Git, to clone the repository.
- No third-party Python packages for the current offline example.

Linux/macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
python --version
python examples/pattern.py
python -m unittest discover -s tests -v
```

Windows PowerShell:

```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python --version
python examples/pattern.py
python -m unittest discover -s tests -v
```

Expected: JSON output with an NDVI value calculated from the synthetic red and near-infrared samples. This does not connect to Earth Engine or establish access to any dataset.

## Optional Earth Engine API

For future patterns that actually call Earth Engine, install the official Python client in a separate environment:

```bash
python -m pip install earthengine-api
python -c "import ee; print(ee.__version__)"
```

Live access requires a Google account/project and Earth Engine authorization appropriate to the intended use. Follow Google's current Earth Engine authentication and project-registration instructions; do not commit credentials, service-account keys, OAuth tokens, or local credential files. Never authenticate during the offline fixture workflow. Dataset-specific terms, attribution, commercial-use limits, and export permissions must be checked independently.

This optional install is not a pinned or tested runtime contract for the current repository. Add a dependency manifest and validate the exact API/auth flow before publishing a live pattern. Current repository status: **offline stdlib pattern; live Earth Engine integration not implemented or verified**.

## Cleanup

Deactivate with `deactivate`; remove only the local `.venv`. Do not delete Google credential stores or shared user configuration as part of cookbook cleanup.
