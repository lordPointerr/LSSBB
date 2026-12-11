#!/usr/bin/env python
"""Build the Lean Six Sigma Black Belt knowledge graph.

    python build.py            full build (runs every computed example, draws figures)
    python build.py --fast     skip computed examples (quick content check)
    python build.py --check    validate content only, write nothing
    python build.py --no-open  build without opening the explorer afterwards

After a successful build run from the command line, the explorer opens in its
own window (see explore.py). To just open it later: python explore.py

Outputs (in ./output):
    index.html                  interactive offline explorer (open in any browser)
    handbook.html               the whole body of knowledge as one printable page
    exports/lssbb_kg.json       node-link JSON
    exports/lssbb_kg.graphml    yEd / Cytoscape Desktop / Gephi
    exports/lssbb_kg.gexf       Gephi (with layout + colours)
    exports/lssbb_kg.ttl        RDF / Turtle (SKOS)
    exports/lssbb_kg.cypher     Neo4j import script
    exports/csv/                nodes.csv + edges.csv
    obsidian_vault/             one Markdown note per node (open as an Obsidian vault)
"""
from __future__ import annotations

import argparse
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from lssbb_kg import exporters, layout, site  # noqa: E402
from lssbb_kg.graph import build_graph  # noqa: E402
from lssbb_kg.render import render_all  # noqa: E402


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--fast", action="store_true", help="skip computed examples and figures")
    ap.add_argument("--check", action="store_true", help="validate only; do not write outputs")
    ap.add_argument("--strict", action="store_true", help="treat warnings as errors")
    ap.add_argument("--out", default="output", help="output folder (default: output)")
    ap.add_argument("--max-warnings", type=int, default=25, help="how many warnings to print")
    ap.add_argument("--no-open", action="store_true", help="do not open the explorer after building")
    args = ap.parse_args(argv)

    t0 = time.time()
    kg = build_graph(ROOT / "content")
    print(f"parsed   {len(kg.nodes)} nodes, {len(kg.edges)} edges  ({time.time() - t0:.1f}s)")

    build_stats = {"figures": 0, "examples": 0}
    if not args.check:
        t1 = time.time()
        build_stats = render_all(kg, with_examples=not args.fast)
        print(f"rendered {build_stats['examples']} computed examples, {build_stats['figures']} figures  ({time.time() - t1:.1f}s)")

    if not args.check:
        t2 = time.time()
        overview = layout.overview_positions(kg)
        full = layout.full_positions(kg)
        full3d = layout.full_positions_3d(kg)
        print(f"layout   done  ({time.time() - t2:.1f}s)")

        out = ROOT / args.out
        exp = out / "exports"
        exp.mkdir(parents=True, exist_ok=True)
        site.build_explorer(kg, out / "index.html", overview, full, build_stats, full3d)
        site.build_handbook(kg, out / "handbook.html", build_stats)
        exporters.export_json(kg, exp / "lssbb_kg.json", full)
        exporters.export_graphml(kg, exp / "lssbb_kg.graphml")
        exporters.export_gexf(kg, exp / "lssbb_kg.gexf", full)
        exporters.export_turtle(kg, exp / "lssbb_kg.ttl")
        exporters.export_cypher(kg, exp / "lssbb_kg.cypher")
        exporters.export_csv(kg, exp / "csv")
        exporters.export_obsidian(kg, out / "obsidian_vault", with_examples=not args.fast)
        size = (out / "index.html").stat().st_size / 1e6
        print(f"wrote    {out / 'index.html'} ({size:.1f} MB), handbook, exports, Obsidian vault")

    s = kg.stats()
    print(f"\n{s['nodes']} nodes | {s['edges']} edges | ~{s['words']:,} words")
    print("by type:   " + ", ".join(f"{k} {v}" for k, v in s["by_type"].items()))
    print("by domain: " + ", ".join(f"{k} {v}" for k, v in s["by_domain"].items()))

    if kg.warnings:
        print(f"\n{len(kg.warnings)} warning(s):")
        for w in kg.warnings[: args.max_warnings]:
            print("  - " + w)
        if len(kg.warnings) > args.max_warnings:
            print(f"  ... and {len(kg.warnings) - args.max_warnings} more")
    if kg.errors:
        print(f"\n{len(kg.errors)} ERROR(S):")
        for e in kg.errors:
            print("  * " + e)
    print(f"\ndone in {time.time() - t0:.1f}s")
    if kg.errors or (args.strict and kg.warnings):
        return 1
    # opened only for a real command-line run (argv None), never from tests or explore.py
    if argv is None and not args.no_open and not args.check and args.out == "output":
        import explore

        explore.open_explorer()
    return 0


if __name__ == "__main__":
    sys.exit(main())
