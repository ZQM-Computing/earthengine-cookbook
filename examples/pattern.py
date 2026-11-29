#!/usr/bin/env python3
"""Compute NDVI from sample red and near-infrared values without Earth Engine auth.

Offline pattern from the ZQM Computing cookbook series. Uses bundled sample
data only: no credentials, network calls, or upstream tool binaries.
"""
from __future__ import annotations

import json
import math
import re
from typing import Any

SAMPLE: Any = {"red":0.12,"nir":0.35}


def pattern(data: Any) -> dict:
    """Return a flat, JSON-serializable record from the sample input."""
    red = float(data["red"])
    nir = float(data["nir"])
    denominator = nir + red
    value = 0.0 if denominator == 0 else (nir - red) / denominator
    return {"ndvi": round(value, 4)}


if __name__ == "__main__":
    print(json.dumps(pattern(SAMPLE), indent=2, sort_keys=True))
