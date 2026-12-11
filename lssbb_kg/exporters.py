"""Export the knowledge graph to standard graph / knowledge formats.

json      - node-link JSON (programmatic use)
graphml   - yEd, Cytoscape Desktop, Gephi
gexf      - Gephi (with positions + colours)
ttl       - RDF/Turtle using SKOS + a small LSSBB vocabulary (GraphDB, Protege, ...)
cypher    - Neo4j import script (run with cypher-shell -f)
csv       - plain nodes.csv / edges.csv
obsidian  - an Obsidian vault: one note per node, [[wiki-links]] = edges
"""
from __future__ import annotations

import csv
import json
import re
import shutil
from collections import defaultdict
from datetime import date
from pathlib import Path

import networkx as nx

from .graph import WIKILINK, EXAMPLE_TOKEN, KnowledgeGraph
from .schema import COLOR_GROUPS, DOMAINS, NODE_TYPES, RELATIONS


def _camel(s: str) -> str:
    return "".join(w[:1].upper() + w[1:] for w in re.split(r"[\s_\-/&]+", s) if w)


def _lower_camel(s: str) -> str:
    c = _camel(s)
    return c[:1].lower() + c[1:]


# --------------------------------------------------------------------- JSON
def export_json(kg: KnowledgeGraph, path: Path, positions: dict | None = None) -> None:
    data = {
        "meta": {
            "title": "Lean Six Sigma Black Belt Knowledge Graph",
            "generated": date.today().isoformat(),
            "stats": kg.stats(),
            "relations": {k: {"forward": r.forward, "inverse": r.inverse, "symmetric": r.symmetric} for k, r in RELATIONS.items()},
            "domains": {d.id: {"name": d.name, "group": d.group, "order": d.order} for d in DOMAINS.values()},
        },
        "nodes": [
            {
                "id": n.id,
                "name": n.name,
                "type": n.type,
                "domain": n.domain,
                "parent": n.parent,
                "summary": n.summary,
                "aliases": n.aliases,
                "tags": n.tags,
                "bok": n.bok,
                "phases": n.phases,
                "markdown": n.body,
                **({"x": round(positions[n.id][0], 1), "y": round(positions[n.id][1], 1)} if positions and n.id in positions else {}),
            }
            for n in kg.outline()
        ],
        "edges": [{"source": e.source, "target": e.target, "relation": e.rel, "origin": e.origin} for e in kg.edges],
    }
    path.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")


# ------------------------------------------------------------- GraphML/GEXF
def export_graphml(kg: KnowledgeGraph, path: Path) -> None:
    g = kg.to_networkx()
    for n in kg.nodes.values():
        g.nodes[n.id]["content"] = n.body
    nx.write_graphml(g, path, encoding="utf-8")


def _hex_rgb(h: str) -> dict:
    h = h.lstrip("#")
    return {"r": int(h[0:2], 16), "g": int(h[2:4], 16), "b": int(h[4:6], 16), "a": 1.0}


def export_gexf(kg: KnowledgeGraph, path: Path, positions: dict) -> None:
    g = nx.DiGraph()
    for n in kg.nodes.values():
        x, y = positions.get(n.id, (0.0, 0.0))
        g.add_node(
            n.id,
            label=n.name,
            type=n.type,
            domain=n.domain,
            summary=n.summary,
            viz={
                "color": _hex_rgb(COLOR_GROUPS[n.group].light),
                "position": {"x": float(x), "y": float(-y), "z": 0.0},
                "size": float(NODE_TYPES[n.type].size) / 4,
            },
        )
    for e in kg.edges:
        if g.has_edge(e.source, e.target):
            g[e.source][e.target]["relation"] += "|" + e.rel
        else:
            g.add_edge(e.source, e.target, relation=e.rel)
    nx.write_gexf(g, path, encoding="utf-8")


# --------------------------------------------------------------- RDF/Turtle
def export_turtle(kg: KnowledgeGraph, path: Path) -> None:
    from rdflib import RDF, RDFS, Graph, Literal, Namespace, URIRef
    from rdflib.namespace import DCTERMS, OWL, SKOS

    KG = Namespace("https://example.org/lssbb/")
    g = Graph()
    g.bind("kg", KG)
    g.bind("skos", SKOS)
    g.bind("dcterms", DCTERMS)
    g.bind("owl", OWL)

    scheme = KG["scheme"]
    g.add((scheme, RDF.type, SKOS.ConceptScheme))
    g.add((scheme, SKOS.prefLabel, Literal("Lean Six Sigma Black Belt Knowledge Graph", lang="en")))
    g.add((scheme, DCTERMS.created, Literal(date.today().isoformat())))

    for t in NODE_TYPES.values():
        cls = KG[_camel(t.name)]
        g.add((cls, RDF.type, OWL.Class))
        g.add((cls, RDFS.subClassOf, SKOS.Concept))
        g.add((cls, RDFS.label, Literal(t.name, lang="en")))
        g.add((cls, RDFS.comment, Literal(t.description, lang="en")))
    for r in RELATIONS.values():
        prop = KG[_lower_camel(r.key)]
        g.add((prop, RDF.type, OWL.ObjectProperty))
        g.add((prop, RDFS.label, Literal(r.forward, lang="en")))
        g.add((prop, KG["inverseLabel"], Literal(r.inverse, lang="en")))
        if r.symmetric:
            g.add((prop, RDF.type, OWL.SymmetricProperty))
    g.add((KG["partOf"], RDFS.subPropertyOf, SKOS.broader))
    g.add((KG["isA"], RDFS.subPropertyOf, SKOS.broader))
    g.add((KG["related"], RDFS.subPropertyOf, SKOS.related))

    for n in kg.nodes.values():
        s = KG[n.id]
        g.add((s, RDF.type, SKOS.Concept))
        g.add((s, RDF.type, KG[_camel(n.type)]))
        g.add((s, SKOS.inScheme, scheme))
        g.add((s, SKOS.prefLabel, Literal(n.name, lang="en")))
        for a in n.aliases:
            g.add((s, SKOS.altLabel, Literal(a, lang="en")))
        if n.summary:
            g.add((s, SKOS.definition, Literal(n.summary, lang="en")))
        g.add((s, KG["domain"], KG[n.domain]))
        if n.bok:
            g.add((s, KG["bokReference"], Literal(n.bok)))
        for p in n.phases:
            g.add((s, KG["dmaicPhase"], KG[p]))
        for t in n.tags:
            g.add((s, KG["tag"], Literal(t)))
        if n.body:
            g.add((s, KG["markdown"], Literal(n.body)))
        if n.parent:
            g.add((s, SKOS.broader, KG[n.parent]))
    for e in kg.edges:
        g.add((KG[e.source], KG[_lower_camel(e.rel)], KG[e.target]))
    g.serialize(destination=str(path), format="turtle", encoding="utf-8")


# ------------------------------------------------------------------- Neo4j
def _cy(v) -> str:
    return json.dumps(v, ensure_ascii=False)


def export_cypher(kg: KnowledgeGraph, path: Path) -> None:
    lines = [
        "// Lean Six Sigma Black Belt knowledge graph - Neo4j import script",
        "// Run:  cypher-shell -u neo4j -p <password> -f lssbb_kg.cypher",
        "CREATE CONSTRAINT lssbb_id IF NOT EXISTS FOR (n:LSSBB) REQUIRE n.id IS UNIQUE;",
        "",
    ]
    by_type: dict[str, list] = defaultdict(list)
    for n in kg.outline():
        by_type[n.type].append(n)
    for t, nodes in by_type.items():
        label = _camel(t)
        for i in range(0, len(nodes), 50):
            rows = []
            for n in nodes[i:i + 50]:
                props = {
                    "id": n.id, "name": n.name, "type": n.type, "domain": n.domain,
                    "summary": n.summary, "aliases": n.aliases, "tags": n.tags,
                    "bok": n.bok, "phases": n.phases, "content": n.body,
                }
                rows.append("{" + ", ".join(f"{k}: {_cy(v)}" for k, v in props.items()) + "}")
            lines.append("UNWIND [\n  " + ",\n  ".join(rows) + f"\n] AS row\nMERGE (n:LSSBB {{id: row.id}}) SET n += row, n:{label};")
            lines.append("")
    by_rel: dict[str, list] = defaultdict(list)
    for e in kg.edges:
        by_rel[e.rel].append(e)
    for rel, edges in by_rel.items():
        rtype = rel.upper()
        for i in range(0, len(edges), 400):
            rows = ", ".join(f"{{s: {_cy(e.source)}, t: {_cy(e.target)}}}" for e in edges[i:i + 400])
            lines.append(f"UNWIND [{rows}] AS r\nMATCH (a:LSSBB {{id: r.s}}), (b:LSSBB {{id: r.t}})\nMERGE (a)-[:{rtype}]->(b);")
            lines.append("")
    path.write_text("\n".join(lines), encoding="utf-8")


# --------------------------------------------------------------------- CSV
def export_csv(kg: KnowledgeGraph, folder: Path) -> None:
    folder.mkdir(parents=True, exist_ok=True)
    with (folder / "nodes.csv").open("w", newline="", encoding="utf-8-sig") as fh:
        w = csv.writer(fh)
        w.writerow(["id", "name", "type", "domain", "parent", "summary", "aliases", "tags", "bok", "phases"])
        for n in kg.outline():
            w.writerow([n.id, n.name, n.type, n.domain, n.parent or "", n.summary, "; ".join(n.aliases), "; ".join(n.tags), n.bok, "; ".join(n.phases)])
    with (folder / "edges.csv").open("w", newline="", encoding="utf-8-sig") as fh:
        w = csv.writer(fh)
        w.writerow(["source", "target", "relation", "reads_as", "origin"])
        for e in kg.edges:
            w.writerow([e.source, e.target, e.rel, RELATIONS[e.rel].forward, e.origin])


# ---------------------------------------------------------------- Obsidian
_BAD_CHARS = re.compile(r'[\\/:*?"<>|#^\[\]]')


def _note_names(kg: KnowledgeGraph) -> dict[str, str]:
    names: dict[str, str] = {}
    used: set[str] = set()
    for n in kg.outline():
        base = re.sub(r"\s+", " ", _BAD_CHARS.sub("-", n.name)).strip(" .-") or n.id
        name = base if base.lower() not in used else f"{base} ({n.id})"
        used.add(name.lower())
        names[n.id] = name
    return names


def export_obsidian(kg: KnowledgeGraph, folder: Path, with_examples: bool = True) -> None:
    from . import examples

    if folder.exists():
        shutil.rmtree(folder)
    folder.mkdir(parents=True)
    names = _note_names(kg)
    fig_dir = folder / "_figures"
    fig_dir.mkdir()
    fig_count = 0

    def link(m: re.Match) -> str:
        target, label = m["id"], m["label"]
        if target not in names:
            return label or target
        return f"[[{names[target]}|{label}]]" if label else f"[[{names[target]}]]"

    def expand(m: re.Match) -> str:
        nonlocal fig_count
        key = m["key"]
        if not with_examples or key not in examples.REGISTRY:
            return "\n*(Computed worked example: see the full build.)*\n"
        res = examples.run(key)
        out = [f"\n> [!example] Computed worked example: {res.title}\n"]
        body = []
        for part in res.parts:
            if isinstance(part, examples.Figure):
                fig_count += 1
                fname = f"{key}_{fig_count}.svg"
                (fig_dir / fname).write_text(part.svg, encoding="utf-8")
                body.append(f"![[{fname}]]" + (f"\n*{part.caption}*" if part.caption else ""))
            else:
                body.append(part.strip("\n"))
        text = "\n\n".join(body)
        out.append("\n".join("> " + line if line else ">" for line in text.splitlines()))
        return "\n".join(out) + "\n"

    if with_examples:
        examples.load_all()
    outgoing: dict[str, list] = defaultdict(list)
    incoming: dict[str, list] = defaultdict(list)
    for e in kg.edges:
        if e.rel == "mentions":
            continue
        outgoing[e.source].append(e)
        incoming[e.target].append(e)

    for n in kg.nodes.values():
        dom = DOMAINS[n.domain]
        sub = folder / f"{dom.order:02d} {_BAD_CHARS.sub('-', dom.name)}"
        sub.mkdir(exist_ok=True)
        fm = ["---", f"id: {n.id}", f"type: {n.type}", f"domain: {_cy(dom.name)}"]
        if n.aliases:
            fm.append("aliases: [" + ", ".join(_cy(a) for a in n.aliases) + "]")
        tags = [f"lssbb/{_camel(n.type)}", f"domain/{n.domain}"] + [f"phase/{p}" for p in n.phases]
        fm.append("tags: [" + ", ".join(tags) + "]")
        if n.bok:
            fm.append(f"bok: {_cy(n.bok)}")
        fm.append("---")
        body = EXAMPLE_TOKEN.sub(expand, n.body)
        body = WIKILINK.sub(link, body)
        rel_lines = []
        groups: dict[str, list[str]] = defaultdict(list)
        for e in outgoing.get(n.id, []):
            groups[RELATIONS[e.rel].forward].append(f"[[{names[e.target]}]]")
        for e in incoming.get(n.id, []):
            groups[RELATIONS[e.rel].inverse].append(f"[[{names[e.source]}]]")
        for label, links in groups.items():
            rel_lines.append(f"- **{label}**: " + ", ".join(sorted(set(links))))
        text = "\n".join(fm) + f"\n# {n.name}\n\n"
        if n.summary:
            text += f"> {n.summary}\n\n"
        text += body + "\n\n## Relationships\n\n" + "\n".join(rel_lines) + "\n"
        (sub / f"{names[n.id]}.md").write_text(text, encoding="utf-8")
