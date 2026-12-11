#!/usr/bin/env python
"""Query the LSSBB knowledge graph from the command line.

Examples
    python kg.py stats
    python kg.py search "capability"
    python kg.py show cpk
    python kg.py neighbors fmea
    python kg.py path voice_of_customer control_plan
    python kg.py prereqs cpk
    python kg.py phase measure --type Tool
    python kg.py tree measure --depth 2
    python kg.py ids
"""
from __future__ import annotations

import argparse
import sys
import textwrap
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from lssbb_kg.graph import KnowledgeGraph, build_graph  # noqa: E402
from lssbb_kg.schema import DOMAINS, RELATIONS  # noqa: E402

for stream in (sys.stdout, sys.stderr):
    try:
        stream.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass


def load() -> KnowledgeGraph:
    return build_graph(ROOT / "content")


def find(kg: KnowledgeGraph, text: str) -> str | None:
    if text in kg.nodes:
        return text
    t = text.lower().strip()
    for n in kg.nodes.values():
        if n.name.lower() == t or t in (a.lower() for a in n.aliases):
            return n.id
    hits = search(kg, text, 1)
    return hits[0].id if hits else None


def search(kg: KnowledgeGraph, query: str, limit: int = 15):
    q = query.lower().strip()
    terms = q.split()
    scored = []
    for n in kg.nodes.values():
        name, alias, summ, body = n.name.lower(), " | ".join(n.aliases).lower(), n.summary.lower(), n.body.lower()
        if not all(t in name or t in alias or t in summ or t in body for t in terms):
            continue
        s = 0.0
        s += 100 if name == q else 50 if name.startswith(q) else 30 if q in name else 0
        s += 60 if q in [a.lower() for a in n.aliases] else 0
        for t in terms:
            s += 8 * (t in name) + 6 * (t in alias) + 3 * (t in summ) + min(body.count(t), 10) * 0.5
        scored.append((s, n))
    scored.sort(key=lambda x: -x[0])
    return [n for _, n in scored[:limit]]


def wrap(text: str, indent: str = "    ") -> str:
    return textwrap.fill(text, width=100, initial_indent=indent, subsequent_indent=indent)


def cmd_stats(kg, args):
    s = kg.stats()
    print(f"{s['nodes']} nodes, {s['edges']} edges, ~{s['words']:,} words of content\n")
    print("By domain:")
    for k, v in s["by_domain"].items():
        print(f"  {DOMAINS[k].name:<48} {v:>4}")
    print("\nBy type:")
    for k, v in s["by_type"].items():
        print(f"  {k:<20} {v:>4}")
    print("\nBy relation:")
    for k, v in s["by_relation"].items():
        print(f"  {RELATIONS[k].forward:<32} {v:>5}")


def cmd_search(kg, args):
    for n in search(kg, " ".join(args.query), args.limit):
        print(f"{n.id:<38} {n.name}  [{n.type}]")
        if n.summary:
            print(wrap(n.summary[:220]))


def cmd_show(kg, args):
    nid = find(kg, " ".join(args.node))
    if not nid:
        print("not found")
        return 1
    n = kg.nodes[nid]
    print(f"{n.name}  [{n.type} · {DOMAINS[n.domain].name}]  id={n.id}")
    print("path: " + " › ".join(c.name for c in kg.breadcrumb(nid)))
    if n.aliases:
        print("aka:  " + ", ".join(n.aliases))
    if n.bok:
        print("BoK:  " + n.bok)
    if n.summary:
        print("\n" + wrap(n.summary, ""))
    if args.full and n.body:
        print("\n" + n.body)
    print()
    cmd_neighbors(kg, argparse.Namespace(node=[nid], mentions=False))


def cmd_neighbors(kg, args):
    nid = find(kg, " ".join(args.node))
    if not nid:
        print("not found")
        return 1
    groups = defaultdict(list)
    for e in kg.edges:
        if e.rel == "mentions" and not args.mentions:
            continue
        if e.source == nid:
            groups[RELATIONS[e.rel].forward].append(e.target)
        elif e.target == nid:
            groups[RELATIONS[e.rel].inverse].append(e.source)
    for label, ids in groups.items():
        print(f"{label}:")
        for i in sorted(set(ids), key=lambda x: kg.nodes[x].name):
            print(f"    {kg.nodes[i].name}  ({i})")


def cmd_path(kg, args):
    a, b = find(kg, args.source), find(kg, args.target)
    if not a or not b:
        print("could not resolve one of the nodes")
        return 1
    adj = defaultdict(list)
    for e in kg.edges:
        if e.rel == "mentions" and not args.mentions:
            continue
        adj[e.source].append((e.target, RELATIONS[e.rel].forward))
        adj[e.target].append((e.source, RELATIONS[e.rel].inverse))
    prev = {a: None}
    q = deque([a])
    while q and b not in prev:
        cur = q.popleft()
        for nxt, label in adj[cur]:
            if nxt not in prev:
                prev[nxt] = (cur, label)
                q.append(nxt)
    if b not in prev:
        print("no path")
        return 1
    steps = []
    x = b
    while prev[x] is not None:
        p, label = prev[x]
        steps.append((p, label, x))
        x = p
    steps.reverse()
    print(kg.nodes[a].name)
    for _, label, x in steps:
        print(f"   --{label}-->  {kg.nodes[x].name}")


def cmd_prereqs(kg, args):
    nid = find(kg, " ".join(args.node))
    if not nid:
        print("not found")
        return 1
    order = kg.prerequisites(nid)
    if not order:
        print(f"{kg.nodes[nid].name}: no prerequisites recorded.")
        return 0
    print(f"Study order for {kg.nodes[nid].name}:")
    for i, p in enumerate(order, 1):
        print(f"  {i:>2}. {kg.nodes[p].name}")
    print(f"  {len(order) + 1:>2}. {kg.nodes[nid].name}")


def cmd_phase(kg, args):
    phase = args.phase.lower()
    items = [kg.nodes[e.source] for e in kg.edges if e.rel == "used_in" and e.target == phase]
    if args.type:
        items = [n for n in items if n.type.lower() == args.type.lower()]
    for n in sorted(items, key=lambda n: (n.type, n.name)):
        print(f"{n.type:<18} {n.name}")
    print(f"\n{len(items)} item(s) used in {phase}")


def cmd_tree(kg, args):
    start = find(kg, args.node) if args.node else "lssbb"

    def walk(nid, depth):
        n = kg.nodes[nid]
        print("  " * depth + f"- {n.name}  [{n.type}]")
        if depth < args.depth:
            for c in kg.children(nid):
                walk(c.id, depth + 1)

    walk(start, 0)


def cmd_ids(kg, args):
    for n in kg.outline():
        print(f"{n.id}\t{n.type}\t{n.domain}\t{n.name}")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("stats")
    p = sub.add_parser("search"); p.add_argument("query", nargs="+"); p.add_argument("--limit", type=int, default=15)
    p = sub.add_parser("show"); p.add_argument("node", nargs="+"); p.add_argument("--full", action="store_true", help="print the full Markdown body")
    p = sub.add_parser("neighbors"); p.add_argument("node", nargs="+"); p.add_argument("--mentions", action="store_true")
    p = sub.add_parser("path"); p.add_argument("source"); p.add_argument("target"); p.add_argument("--mentions", action="store_true")
    p = sub.add_parser("prereqs"); p.add_argument("node", nargs="+")
    p = sub.add_parser("phase"); p.add_argument("phase", choices=["define", "measure", "analyze", "improve", "control"]); p.add_argument("--type")
    p = sub.add_parser("tree"); p.add_argument("node", nargs="?"); p.add_argument("--depth", type=int, default=2)
    sub.add_parser("ids")
    args = ap.parse_args(argv)
    kg = load()
    fn = globals()["cmd_" + args.cmd]
    return fn(kg, args) or 0


if __name__ == "__main__":
    sys.exit(main())
