"""Tests for the LSSBB knowledge graph: parsing, integrity, rendering, examples and exports."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from lssbb_kg import examples  # noqa: E402
from lssbb_kg.graph import EXAMPLE_TOKEN, build_graph  # noqa: E402
from lssbb_kg.parser import parse_file  # noqa: E402
from lssbb_kg.render import normalize_markdown  # noqa: E402
from lssbb_kg.schema import DOMAINS, NODE_TYPES, ROOT_ID  # noqa: E402


@pytest.fixture(scope="module")
def kg():
    return build_graph(ROOT / "content")


# ------------------------------------------------------------------ parser
def test_parser_reads_header_relations_and_body(tmp_path):
    f = tmp_path / "x.md"
    f.write_text(
        "<!-- domain: measure -->\n"
        "::: node demo_node\nname: Demo\ntype: Tool\nsummary: A demo.\naliases: D1, D2\n"
        "part_of: topic_a, topic_b\nphase: Measure\n:::\nBody line with [[other]].\n",
        encoding="utf-8",
    )
    specs, errors = parse_file(f)
    assert not errors
    (s,) = specs
    assert s.id == "demo_node" and s.default_domain == "measure"
    assert s.attrs["aliases"] == ["D1", "D2"]
    assert s.relations["part_of"] == ["topic_a", "topic_b"]
    assert "[[other]]" in s.body


def test_parser_flags_unknown_keys(tmp_path):
    f = tmp_path / "bad.md"
    f.write_text("::: node bad_node\nname: Bad\ncolour: red\n:::\n", encoding="utf-8")
    _, errors = parse_file(f)
    assert any("unknown header key 'colour'" in e for e in errors)


# --------------------------------------------------------------- integrity
def test_content_has_no_errors(kg):
    assert kg.errors == [], "\n".join(kg.errors[:20])


def test_every_node_reachable_from_root(kg):
    unreachable = [w for w in kg.warnings if "not reachable" in w]
    assert unreachable == []


def test_schema_coverage(kg):
    assert ROOT_ID in kg.nodes
    for d in DOMAINS:
        assert d in kg.nodes, f"domain node {d} missing"
    for n in kg.nodes.values():
        assert n.type in NODE_TYPES
        assert n.summary, f"{n.id} has no summary"


def test_graph_is_substantial(kg):
    s = kg.stats()
    assert s["nodes"] >= 800 and s["edges"] >= 5000 and s["words"] >= 100_000


def test_prerequisite_paths_are_acyclic(kg):
    order = kg.prerequisites("cpk")
    assert "cpk" not in order
    assert len(order) == len(set(order))


# --------------------------------------------------------------- rendering
def test_normalize_inserts_blank_lines_before_lists_and_tables():
    md = "Intro line\n- a\n- b\nAfter\n| x | y |\n|---|---|\n| 1 | 2 |\nText"
    out = normalize_markdown(md)
    assert "Intro line\n\n- a\n- b\n\nAfter" in out
    assert "After\n\n| x | y |" in out
    assert "| 1 | 2 |\n\nText" in out


def test_normalize_leaves_code_fences_alone():
    md = "Text\n```text\nline\n- not a list\n```\n"
    out = normalize_markdown(md)
    assert "line\n- not a list\n```" in out


# ---------------------------------------------------------------- examples
def test_every_example_placeholder_is_registered():
    examples.load_all()
    used = set()
    for path in (ROOT / "content").glob("*.md"):
        used |= set(EXAMPLE_TOKEN.findall(path.read_text(encoding="utf-8")))
    assert used, "no example placeholders found"
    assert used <= set(examples.REGISTRY), sorted(used - set(examples.REGISTRY))
    assert set(examples.REGISTRY) <= used, sorted(set(examples.REGISTRY) - used)


def _md(key: str) -> str:
    res = examples.run(key)
    return "\n".join(p for p in res.parts if isinstance(p, str))


def test_paired_t_reproduces_student_1908():
    text = _md("paired_t_sleep")
    assert "4.062" in text and "0.0028" in text


def test_anova_reproduces_plantgrowth():
    text = _md("one_way_anova_plants")
    assert "4.846" in text and "0.0159" in text


def test_logistic_reproduces_challenger_literature():
    text = _md("logistic_challenger")
    assert "15.043" in text and "−0.2322" in text


def test_chart_constants_match_tables():
    text = _md("chart_constants")
    for token in ("2.326", "0.577", "2.114", "0.9400", "1.427"):
        assert token in text


def test_sigma_table_classic_values():
    text = _md("sigma_table")
    for token in ("66,807", "6,210", "233", "3.4"):
        assert token in text


def test_no_example_fails():
    examples.load_all()
    for key in examples.REGISTRY:
        assert "failed to run" not in _md(key), key


# ------------------------------------------------------------------ exports
def test_fast_build_writes_all_outputs(tmp_path):
    import build

    code = build.main(["--fast", "--out", str(tmp_path), "--max-warnings", "0"])
    assert code == 0
    for rel in ("index.html", "handbook.html", "exports/lssbb_kg.json", "exports/lssbb_kg.graphml",
                "exports/lssbb_kg.gexf", "exports/lssbb_kg.ttl", "exports/lssbb_kg.cypher",
                "exports/csv/nodes.csv", "exports/csv/edges.csv"):
        assert (tmp_path / rel).exists(), rel
    data = json.loads((tmp_path / "exports/lssbb_kg.json").read_text(encoding="utf-8"))
    assert len(data["nodes"]) >= 800
    html = (tmp_path / "index.html").read_text(encoding="utf-8")
    payload = re.search(r'<script type="application/json" id="kg-data">(.*?)</script>', html, re.S).group(1)
    kgdata = json.loads(payload)
    assert kgdata["meta"]["stats"]["nodes"] == len(data["nodes"])
    # explorer: both graph libraries are inlined, every node has 2D and 3D positions
    assert "cytoscape" in html and "ForceGraph3D" in html
    for n in kgdata["nodes"]:
        assert all(k in n for k in ("fx", "fy", "x3", "y3", "z3")), n["id"]
    for marker in ('data-view="3d"', 'id="cy-full"', 'id="g3d-labels"'):
        assert marker in html, marker
    notes = list((tmp_path / "obsidian_vault").rglob("*.md"))
    assert len(notes) == len(data["nodes"])


def test_layout_3d_is_deterministic_and_spread(kg):
    from lssbb_kg import layout

    a = layout.full_positions_3d(kg)
    b = layout.full_positions_3d(kg)
    assert a == b
    assert set(a) == set(kg.nodes)
    assert a["lssbb"] == (0.0, 0.0, 0.0)
    radii = sorted((x * x + y * y + z * z) ** 0.5 for x, y, z in a.values())
    assert radii[len(radii) // 2] > 100  # not collapsed onto the origin


def test_explore_launcher_detects_staleness(tmp_path, monkeypatch):
    import explore

    monkeypatch.setattr(explore, "OUT", tmp_path / "index.html")
    assert explore.needs_build()  # nothing built yet
    (tmp_path / "index.html").write_text("x", encoding="utf-8")
    import os
    import time

    future = time.time() + 3600
    os.utime(tmp_path / "index.html", (future, future))
    assert not explore.needs_build()
