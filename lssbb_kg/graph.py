"""Assemble parsed node specs into a validated knowledge graph."""
from __future__ import annotations

import re
from collections import defaultdict, deque
from dataclasses import dataclass, field
from pathlib import Path

import networkx as nx

from .parser import NodeSpec, parse_directory
from .schema import DOMAINS, NODE_TYPES, PHASES, RELATIONS, ROOT_ID

WIKILINK = re.compile(r"\[\[(?P<id>[a-z0-9_]+)(?:\|(?P<label>[^\]]+))?\]\]")
EXAMPLE_TOKEN = re.compile(r"\{\{example:(?P<key>[a-z0-9_]+)\}\}")


@dataclass
class Node:
    id: str
    name: str
    type: str
    domain: str
    summary: str
    aliases: list[str]
    tags: list[str]
    bok: str
    phases: list[str]
    body: str
    source: str
    seq: int
    order: float
    parent: str | None = None  # primary hierarchical parent
    depth: int = 0
    html: str = ""  # filled by the renderer

    @property
    def group(self) -> str:
        return DOMAINS[self.domain].group if self.domain in DOMAINS else "g1"


@dataclass(frozen=True)
class Edge:
    source: str
    target: str
    rel: str
    origin: str = "explicit"  # explicit | phase | mention


@dataclass
class KnowledgeGraph:
    nodes: dict[str, Node] = field(default_factory=dict)
    edges: list[Edge] = field(default_factory=list)
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)

    # ---------------------------------------------------------------- queries
    def children(self, node_id: str) -> list[Node]:
        kids = [n for n in self.nodes.values() if n.parent == node_id]
        return sorted(kids, key=lambda n: (n.order, n.seq))

    def out_edges(self, node_id: str) -> list[Edge]:
        return [e for e in self.edges if e.source == node_id]

    def in_edges(self, node_id: str) -> list[Edge]:
        return [e for e in self.edges if e.target == node_id]

    def outline(self) -> list[Node]:
        """All nodes in depth-first outline order starting at the root."""
        ordered: list[Node] = []
        seen: set[str] = set()

        def visit(nid: str) -> None:
            if nid in seen or nid not in self.nodes:
                return
            seen.add(nid)
            ordered.append(self.nodes[nid])
            for child in self.children(nid):
                visit(child.id)

        visit(ROOT_ID)
        # anything not reachable from the root goes last (validation warns about it)
        for n in sorted(self.nodes.values(), key=lambda n: n.seq):
            if n.id not in seen:
                ordered.append(n)
        return ordered

    def breadcrumb(self, node_id: str) -> list[Node]:
        chain: list[Node] = []
        cur = self.nodes.get(node_id)
        guard = 0
        while cur is not None and guard < 50:
            chain.append(cur)
            cur = self.nodes.get(cur.parent) if cur.parent else None
            guard += 1
        return list(reversed(chain))

    def to_networkx(self, include_mentions: bool = True) -> nx.MultiDiGraph:
        g = nx.MultiDiGraph()
        for n in self.nodes.values():
            g.add_node(
                n.id,
                name=n.name,
                type=n.type,
                domain=n.domain,
                summary=n.summary,
                aliases=", ".join(n.aliases),
                tags=", ".join(n.tags),
                bok=n.bok,
                phases=", ".join(n.phases),
                parent=n.parent or "",
            )
        for e in self.edges:
            if e.rel == "mentions" and not include_mentions:
                continue
            g.add_edge(e.source, e.target, key=e.rel, relation=e.rel, origin=e.origin)
        return g

    def prerequisites(self, node_id: str) -> list[str]:
        """All transitive prerequisites ('requires' edges) in a valid study order."""
        reqs: dict[str, list[str]] = defaultdict(list)
        for e in self.edges:
            if e.rel == "requires":
                reqs[e.source].append(e.target)
        order: list[str] = []
        state: dict[str, int] = {}

        def visit(nid: str) -> None:
            if state.get(nid) == 2:
                return
            if state.get(nid) == 1:  # cycle guard
                return
            state[nid] = 1
            for r in reqs.get(nid, []):
                visit(r)
            state[nid] = 2
            order.append(nid)

        visit(node_id)
        return [n for n in order if n != node_id]

    def stats(self) -> dict:
        by_type: dict[str, int] = defaultdict(int)
        by_domain: dict[str, int] = defaultdict(int)
        by_rel: dict[str, int] = defaultdict(int)
        for n in self.nodes.values():
            by_type[n.type] += 1
            by_domain[n.domain] += 1
        for e in self.edges:
            by_rel[e.rel] += 1
        words = sum(len(n.body.split()) + len(n.summary.split()) for n in self.nodes.values())
        return {
            "nodes": len(self.nodes),
            "edges": len(self.edges),
            "words": words,
            "by_type": dict(sorted(by_type.items(), key=lambda kv: -kv[1])),
            "by_domain": dict(sorted(by_domain.items(), key=lambda kv: DOMAINS[kv[0]].order if kv[0] in DOMAINS else 99)),
            "by_relation": dict(sorted(by_rel.items(), key=lambda kv: -kv[1])),
        }


# ---------------------------------------------------------------------------
# Assembly
# ---------------------------------------------------------------------------
def _resolve_domain(spec: NodeSpec, specs_by_id: dict[str, NodeSpec], cache: dict[str, str | None]) -> str | None:
    if spec.id in cache:
        return cache[spec.id]
    cache[spec.id] = None  # cycle guard
    domain = spec.attrs.get("domain") or spec.default_domain
    if not domain and spec.id in DOMAINS:
        domain = spec.id
    if not domain:
        for parent_id in spec.relations.get("part_of", []):
            parent = specs_by_id.get(parent_id)
            if parent is not None:
                domain = _resolve_domain(parent, specs_by_id, cache)
                if domain:
                    break
    cache[spec.id] = domain
    return domain


def build_graph(content_dir: Path) -> KnowledgeGraph:
    specs, parse_errors = parse_directory(content_dir)
    kg = KnowledgeGraph()
    kg.errors.extend(parse_errors)

    specs_by_id: dict[str, NodeSpec] = {}
    for spec in specs:
        if spec.id in specs_by_id:
            kg.errors.append(f"{spec.source}: duplicate node id '{spec.id}' (first defined at {specs_by_id[spec.id].source})")
            continue
        specs_by_id[spec.id] = spec

    domain_cache: dict[str, str | None] = {}
    for spec in specs_by_id.values():
        name = spec.attrs.get("name", "").strip()
        if not name:
            kg.errors.append(f"{spec.source}: node '{spec.id}' has no name")
            name = spec.id
        node_type = spec.attrs.get("type", "Concept").strip()
        if node_type not in NODE_TYPES:
            kg.errors.append(f"{spec.source}: node '{spec.id}' has unknown type '{node_type}'")
            node_type = "Concept"
        domain = _resolve_domain(spec, specs_by_id, domain_cache)
        if spec.id == ROOT_ID:
            domain = domain or "foundations"
        if domain not in DOMAINS:
            kg.errors.append(f"{spec.source}: node '{spec.id}' has unknown/missing domain '{domain}'")
            domain = "foundations"
        phases = []
        for p in spec.attrs.get("phase", []):
            key = p.strip().lower()
            if key not in PHASES:
                kg.errors.append(f"{spec.source}: node '{spec.id}' has unknown phase '{p}'")
            else:
                phases.append(key)
        summary = spec.attrs.get("summary", "").strip()
        if not summary:
            kg.warnings.append(f"{spec.source}: node '{spec.id}' has no summary")
        try:
            order = float(spec.attrs.get("order", "1e9"))
        except ValueError:
            kg.errors.append(f"{spec.source}: node '{spec.id}' has non-numeric order")
            order = 1e9
        kg.nodes[spec.id] = Node(
            id=spec.id,
            name=name,
            type=node_type,
            domain=domain,
            summary=summary,
            aliases=spec.attrs.get("aliases", []),
            tags=spec.attrs.get("tags", []),
            bok=spec.attrs.get("bok", ""),
            phases=phases,
            body=spec.body,
            source=spec.source,
            seq=spec.seq,
            order=order,
        )

    # ------------------------------------------------------------ edges
    seen_edges: set[tuple[str, str, str]] = set()

    def add_edge(src: str, dst: str, rel: str, origin: str, where: str) -> None:
        if dst not in kg.nodes:
            kg.errors.append(f"{where}: '{src}' --{rel}--> unknown node '{dst}'")
            return
        if src == dst:
            if origin == "explicit":
                kg.errors.append(f"{where}: '{src}' has a '{rel}' relation to itself")
            return
        key = (src, dst, rel)
        if RELATIONS[rel].symmetric and (dst, src, rel) in seen_edges:
            return
        if key in seen_edges:
            return
        seen_edges.add(key)
        kg.edges.append(Edge(src, dst, rel, origin))

    for spec in specs_by_id.values():
        for rel, targets in spec.relations.items():
            for target in targets:
                add_edge(spec.id, target, rel, "explicit", spec.source)
        for phase in kg.nodes[spec.id].phases:
            target = PHASES[phase]
            if target in kg.nodes and target != spec.id:
                add_edge(spec.id, target, "used_in", "phase", spec.source)

    # wiki-links in bodies become 'mentions' edges
    for node in kg.nodes.values():
        for m in WIKILINK.finditer(node.body):
            target = m["id"]
            if target not in kg.nodes:
                kg.errors.append(f"{node.source}: body of '{node.id}' links to unknown node [[{target}]]")
                continue
            if target != node.id:
                add_edge(node.id, target, "mentions", "mention", node.source)

    _assign_hierarchy(kg)
    _validate_structure(kg)
    return kg


def _assign_hierarchy(kg: KnowledgeGraph) -> None:
    first_parent: dict[str, str] = {}
    for rel in ("part_of", "is_a"):
        for e in kg.edges:
            if e.rel == rel and e.source not in first_parent:
                first_parent[e.source] = e.target
    for nid, node in kg.nodes.items():
        node.parent = first_parent.get(nid)

    # cycle detection on the primary-parent chain + depth assignment
    for node in kg.nodes.values():
        seen = {node.id}
        cur = node.parent
        depth = 0
        while cur is not None:
            depth += 1
            if cur in seen:
                kg.errors.append(f"{node.source}: hierarchy cycle through '{node.id}' -> ... -> '{cur}'")
                node.parent = None
                depth = 0
                break
            seen.add(cur)
            cur = kg.nodes[cur].parent if cur in kg.nodes else None
        node.depth = depth


def _validate_structure(kg: KnowledgeGraph) -> None:
    if ROOT_ID not in kg.nodes:
        kg.errors.append(f"root node '{ROOT_ID}' is missing")
        return
    # reachability through the primary hierarchy
    children: dict[str, list[str]] = defaultdict(list)
    for n in kg.nodes.values():
        if n.parent:
            children[n.parent].append(n.id)
    reached = set()
    queue = deque([ROOT_ID])
    while queue:
        cur = queue.popleft()
        if cur in reached:
            continue
        reached.add(cur)
        queue.extend(children.get(cur, []))
    for n in kg.nodes.values():
        if n.id not in reached:
            kg.warnings.append(f"{n.source}: node '{n.id}' is not reachable from the root via part_of/is_a")
    # every domain declared in the schema should exist as a node
    for d in DOMAINS:
        if d not in kg.nodes:
            kg.warnings.append(f"domain node '{d}' is declared in schema.py but not defined in content")
    # example placeholders are checked by the renderer (needs the registry)
