#!/usr/bin/env python
"""Download the browser libraries the explorer embeds.

* Cytoscape.js     - 2D graph views (map, focus, full graph)
* 3d-force-graph   - 3D view (bundles Three.js)

The built index.html contains a copy of each library, so the explorer works
offline. This script only needs to run once (or to update the libraries).
"""
from __future__ import annotations

import sys
import urllib.request
from pathlib import Path

VENDOR = Path(__file__).resolve().parent / "lssbb_kg" / "vendor"
ASSETS = [
    # (url, file name, marker that must appear near the start of the file)
    ("https://cdn.jsdelivr.net/npm/cytoscape@3/dist/cytoscape.min.js", "cytoscape.min.js", b"cytoscape"),
    ("https://cdn.jsdelivr.net/npm/3d-force-graph@1/dist/3d-force-graph.min.js", "3d-force-graph.min.js", b"3d-force-graph"),
]


def fetch(url: str, name: str, marker: bytes) -> bool:
    dest = VENDOR / name
    print(f"downloading {url}")
    with urllib.request.urlopen(url, timeout=120) as resp:
        data = resp.read()
    if marker not in data[:4000].lower():
        print(f"  unexpected content for {name}; not saving", file=sys.stderr)
        return False
    dest.write_bytes(data)
    print(f"  saved {dest} ({len(data) / 1024:.0f} KB)")
    return True


def main(argv: list[str] | None = None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    VENDOR.mkdir(parents=True, exist_ok=True)
    ok = True
    for url, name, marker in ASSETS:
        if (VENDOR / name).exists() and "--force" not in argv:
            print(f"{name} already present (use --force to re-download)")
            continue
        ok = fetch(url, name, marker) and ok
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
