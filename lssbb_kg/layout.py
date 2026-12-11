"""Pre-computed node positions for the explorer.

* overview  - root in the centre, domain hubs on a ring, topics fanned out
              around their domain (a clean, readable map of the BoK).
* full      - every node; force-directed (Fruchterman-Reingold) with the
              domain hubs pinned on a ring so each domain forms its own
              neighbourhood and cross-domain links stretch between them.
"""
from __future__ import annotations

import math
import random
from collections import defaultdict

import networkx as nx

from .graph import KnowledgeGraph
from .schema import DOMAINS, RELATIONS, ROOT_ID

OVERVIEW_TYPES = {"Root", "Domain", "Topic"}


def _domain_angles(kg: KnowledgeGraph) -> dict[str, float]:
    present = [d for d in sorted(DOMAINS.values(), key=lambda d: d.order) if d.id in kg.nodes]
    n = max(len(present), 1)
    return {d.id: -math.pi / 2 + 2 * math.pi * i / n for i, d in enumerate(present)}


def overview_positions(kg: KnowledgeGraph) -> dict[str, tuple[float, float]]:
    """Radial tree: each domain owns an angular sector proportional to its
    number of topics; domains sit on an inner ring, their topics on two
    staggered outer rings inside the same sector (no overlaps by design)."""
    domains = [d for d in sorted(DOMAINS.values(), key=lambda d: d.order) if d.id in kg.nodes]
    topics = {d.id: [c for c in kg.children(d.id) if c.type == "Topic"] for d in domains}
    weights = {d.id: len(topics[d.id]) + 1.2 for d in domains}
    total = sum(weights.values()) or 1.0
    pos: dict[str, tuple[float, float]] = {ROOT_ID: (0.0, 0.0)}
    r_domain, r_topic, stagger = 430.0, 900.0, 150.0
    start = -math.pi / 2
    for k, d in enumerate(domains):
        sector = 2 * math.pi * weights[d.id] / total
        mid = start + sector / 2
        rd = r_domain + (150.0 if k % 2 else 0.0)
        pos[d.id] = (rd * math.cos(mid), rd * math.sin(mid))
        ts = topics[d.id]
        for i, t in enumerate(ts):
            a = start + sector * (i + 0.5 + 0.6) / (len(ts) + 1.2)
            r = r_topic + (stagger if i % 2 else 0.0)
            pos[t.id] = (r * math.cos(a), r * math.sin(a))
        start += sector
    return pos


def full_positions(kg: KnowledgeGraph, seed: int = 7) -> dict[str, tuple[float, float]]:
    rng = random.Random(seed)
    angles = _domain_angles(kg)
    g = nx.Graph()
    g.add_nodes_from(kg.nodes)
    for e in kg.edges:
        if e.rel == "mentions":
            continue
        w = RELATIONS[e.rel].weight
        if g.has_edge(e.source, e.target):
            g[e.source][e.target]["weight"] += w
        else:
            g.add_edge(e.source, e.target, weight=w)

    ring = 1.0
    init: dict[str, tuple[float, float]] = {ROOT_ID: (0.0, 0.0)}
    fixed = [ROOT_ID] if ROOT_ID in kg.nodes else []
    for did, ang in angles.items():
        init[did] = (ring * math.cos(ang), ring * math.sin(ang))
        fixed.append(did)
    by_domain: dict[str, list[str]] = defaultdict(list)
    for n in kg.nodes.values():
        by_domain[n.domain].append(n.id)
    for did, members in by_domain.items():
        ang = angles.get(did, 0.0)
        cx, cy = 1.35 * ring * math.cos(ang), 1.35 * ring * math.sin(ang)
        for nid in members:
            if nid in init:
                continue
            r = 0.25 * math.sqrt(rng.random())
            t = rng.random() * 2 * math.pi
            init[nid] = (cx + r * math.cos(t), cy + r * math.sin(t))
    for nid in kg.nodes:
        init.setdefault(nid, (rng.uniform(-1, 1), rng.uniform(-1, 1)))

    n = max(len(kg.nodes), 1)
    k = 1.6 / math.sqrt(n)
    pos = nx.spring_layout(g, pos=init, fixed=fixed, k=k, iterations=400, weight="weight", seed=seed)
    scale = 2600.0
    return {nid: (float(x) * scale, float(y) * scale) for nid, (x, y) in pos.items()}


def _weighted_graph(kg: KnowledgeGraph) -> nx.Graph:
    g = nx.Graph()
    g.add_nodes_from(kg.nodes)
    for e in kg.edges:
        if e.rel == "mentions":
            continue
        w = RELATIONS[e.rel].weight
        if g.has_edge(e.source, e.target):
            g[e.source][e.target]["weight"] += w
        else:
            g.add_edge(e.source, e.target, weight=w)
    return g


def full_positions_3d(kg: KnowledgeGraph, seed: int = 11) -> dict[str, tuple[float, float, float]]:
    """3-D force-directed layout for the explorer's 3D view.

    Domain hubs are pinned on a Fibonacci sphere (in BoK order, so DMAIC
    neighbours sit near each other), the root at the centre; every other node
    starts near its domain hub and settles under the spring forces."""
    rng = random.Random(seed)
    g = _weighted_graph(kg)
    domains = [d for d in sorted(DOMAINS.values(), key=lambda d: d.order) if d.id in kg.nodes]
    m = max(len(domains), 1)
    golden = math.pi * (3.0 - math.sqrt(5.0))
    hub: dict[str, tuple[float, float, float]] = {}
    for i, d in enumerate(domains):
        y = 1.0 - 2.0 * (i + 0.5) / m
        r = math.sqrt(max(0.0, 1.0 - y * y))
        t = golden * i
        hub[d.id] = (r * math.cos(t), y, r * math.sin(t))

    init: dict[str, tuple[float, float, float]] = {}
    fixed: list[str] = []
    if ROOT_ID in kg.nodes:
        init[ROOT_ID] = (0.0, 0.0, 0.0)
        fixed.append(ROOT_ID)
    for did, p in hub.items():
        init[did] = p
        fixed.append(did)
    for n in kg.nodes.values():
        if n.id in init:
            continue
        hx, hy, hz = hub.get(n.domain, (0.0, 0.0, 0.0))
        init[n.id] = tuple(1.3 * c + rng.uniform(-0.2, 0.2) for c in (hx, hy, hz))

    k = 1.5 / math.sqrt(max(len(kg.nodes), 1))
    pos = nx.spring_layout(g, pos=init, fixed=fixed, k=k, iterations=300, weight="weight", seed=seed, dim=3)
    scale = 520.0
    return {nid: tuple(round(float(c) * scale, 1) for c in xyz) for nid, xyz in pos.items()}
