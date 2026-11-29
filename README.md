# Earth Engine Cookbook

<!-- ZQM-START -->
<!-- markdownlint-disable MD033 -->
<p align="center">
  <strong>ZQM Computing — Geospatial Engineering & Scientific Computing</strong><br>
  <a href="https://github.com/ZQM-Computing">ZQM Computing</a>
</p>
<!-- markdownlint-enable MD033 -->
<!-- ZQM-END -->

![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)

A **Earth Engine cookbook** — planetary-scale geospatial analysis from Python. Queued in wave-11 (per-node adds). Live use needs the owner's free Google Earth Engine account, which stays out of repos. Patterns are planned, not run live here. It is intended for Developers who analyze satellite imagery at planetary scale without downloading it. Validate each pattern against your own data, software versions, and operating environment before adopting it.

## Repository role and status

**Status:** Active, public — first pattern pass landed. The offline pattern below is runnable; live-tool passes remain planned.

**What this repository is:** Earth Engine patterns — see the table below.

**What it contributes:** Part of the ZQM Computing geospatial portfolio. The umbrella index for the series is [geospatial-cookbooks](https://github.com/ZQM-Computing/geospatial-cookbooks).

**Standing:** This repository is maintained independently. Automated checks cover only the paths and environments configured in its workflows; they do not establish production readiness or operational certification.

## Who this is for

Developers who analyze satellite imagery at planetary scale without downloading it.

## Prerequisites

None of the items below are required for the offline pattern; they apply to live-tool passes.

- Earth Engine Python API in the fleet Python environment
- A free Earth Engine account, kept out of repos
- Python 3.11+

## Patterns

One offline pattern is runnable now. It uses bundled fixture data; no credentials, network calls, or upstream binaries are required.

| # | Example | What it demonstrates | Status |
|---|---------|----------------------|--------|
| 01 | `examples/pattern.py` | Compute NDVI from sample red and near-infrared values without Earth Engine auth. | Runnable offline with bundled fixture |
| 02+ | planned live-tool passes | Documented in the original roadmap notes | Not written |

## Repository layout

```text
earthengine-cookbook/
├── examples/          # runnable offline pattern
├── tests/             # stdlib unittest checks
├── README.md
└── LICENSE
```

## Verification

Run from the repository root:

```bash
python examples/pattern.py
python -m unittest discover -s tests
```

The pattern contains original MIT code only; the upstream tool keeps its own license and is not bundled here.

## Contributing

A contributing guide lands with the first pattern pass. Report security issues to <zqmcomputing@gmail.com> — please do not open a public issue for those.

## More from this series

- [cog-cookbook](https://github.com/ZQM-Computing/cog-cookbook) — Cloud Optimized GeoTIFF creation, validation, TiTiler serving
- [geopandas-cookbook](https://github.com/ZQM-Computing/geopandas-cookbook) — GeoDataFrame patterns: joins, overlays, and spatial analysis
- [titiler-cookbook](https://github.com/ZQM-Computing/titiler-cookbook) — Dynamic map tiles, STAC endpoints, cloud-native raster serving
