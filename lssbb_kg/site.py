"""Generate the offline explorer (index.html) and the printable handbook."""
from __future__ import annotations

import html
import json
import re
from datetime import date
from pathlib import Path

from .graph import KnowledgeGraph
from .schema import COLOR_GROUPS, DOMAINS, NODE_TYPES, RELATIONS, ROOT_ID

PKG = Path(__file__).resolve().parent
WEB = PKG / "web"
VENDOR = PKG / "vendor"


def _script_safe_json(obj) -> str:
    text = json.dumps(obj, ensure_ascii=False, separators=(",", ":"))
    return text.replace("</", "<\\/").replace("<!--", "<\\u0021--")


def _vendor_js(name: str = "cytoscape.min.js") -> str:
    path = VENDOR / name
    if not path.exists():
        raise FileNotFoundError(
            f"{path} is missing. Run `python download_assets.py` (needs internet once) to fetch the browser libraries."
        )
    return path.read_text(encoding="utf-8").replace("</script", "<\\/script")


def explorer_payload(kg: KnowledgeGraph, overview: dict, full: dict, build_stats: dict, full3d: dict | None = None) -> dict:
    nodes = []
    for n in kg.outline():
        ox, oy = overview.get(n.id, (None, None))
        fx, fy = full.get(n.id, (0.0, 0.0))
        p3 = (full3d or {}).get(n.id)
        nodes.append(
            {
                "id": n.id,
                "name": n.name,
                "type": n.type,
                "domain": n.domain,
                "group": n.group,
                "parent": n.parent,
                "summary": n.summary,
                "aliases": n.aliases,
                "tags": n.tags,
                "bok": n.bok,
                "phases": n.phases,
                "html": n.html,
                "ox": None if ox is None else round(ox, 1),
                "oy": None if oy is None else round(oy, 1),
                "fx": round(fx, 1),
                "fy": round(fy, 1),
            }
        )
        if p3 is not None:
            nodes[-1].update({"x3": p3[0], "y3": p3[1], "z3": p3[2]})
    return {
        "meta": {
            "generated": date.today().isoformat(),
            "stats": kg.stats(),
            "examples": build_stats.get("examples", 0),
            "figures": build_stats.get("figures", 0),
        },
        "groups": {k: {"label": g.label, "light": g.light, "dark": g.dark} for k, g in COLOR_GROUPS.items()},
        "domains": {d.id: {"name": d.name, "group": d.group, "order": d.order} for d in DOMAINS.values()},
        "types": {t.name: {"shape": t.shape, "size": t.size, "description": t.description} for t in NODE_TYPES.values()},
        "relations": {
            r.key: {"forward": r.forward, "inverse": r.inverse, "symmetric": r.symmetric, "hierarchical": r.hierarchical}
            for r in RELATIONS.values()
        },
        "nodes": nodes,
        "edges": [[e.source, e.target, e.rel] for e in kg.edges],
    }


def build_explorer(kg: KnowledgeGraph, path: Path, overview: dict, full: dict, build_stats: dict, full3d: dict | None = None) -> None:
    template = (WEB / "template.html").read_text(encoding="utf-8")
    page = (
        template.replace("/*__CSS__*/", (WEB / "app.css").read_text(encoding="utf-8"))
        .replace("/*__VENDOR__*/", _vendor_js())
        .replace("/*__VENDOR3D__*/", _vendor_js("3d-force-graph.min.js"))
        .replace("/*__APP__*/", (WEB / "app.js").read_text(encoding="utf-8").replace("</script", "<\\/script"))
    )
    data = _script_safe_json(explorer_payload(kg, overview, full, build_stats, full3d))
    page = page.replace("__DATA__", data, 1)
    path.write_text(page, encoding="utf-8")


# --------------------------------------------------------------------------
# Handbook: every node in outline order, one long printable page.
# --------------------------------------------------------------------------
HANDBOOK_CSS = """
html, body { height: auto; overflow: visible; }
body { background: var(--surface-1); }
.hb { display: grid; grid-template-columns: 320px 1fr; min-height: 100vh; }
.hb-toc { position: sticky; top: 0; height: 100vh; overflow: auto; border-right: 1px solid var(--border);
  padding: 16px 10px 40px 14px; font-size: 13px; background: var(--page); }
.hb-toc a { color: var(--text-secondary); text-decoration: none; display: block; padding: 1px 0; }
.hb-toc a:hover { color: var(--accent); }
.hb-toc ul { list-style: none; padding-left: 12px; margin: 0; }
.hb-toc > ul { padding-left: 0; }
.hb-toc .t-domain { font-weight: 700; color: var(--text-primary); margin-top: 8px; }
.hb-toc .t-topic { font-weight: 600; }
.hb-main { padding: 28px 48px 80px; max-width: 980px; }
.hb-node { margin: 0 0 30px; scroll-margin-top: 12px; }
.hb-node.depth-1 { border-top: 3px solid var(--text-primary); padding-top: 14px; margin-top: 50px; }
.hb-node.depth-2 { border-top: 1px solid var(--axis); padding-top: 10px; margin-top: 36px; }
.hb-crumb { font-size: 12px; color: var(--text-muted); }
.hb-node h1, .hb-node h2.hb-h, .hb-node h3.hb-h, .hb-node h4.hb-h { margin: 4px 0 6px; }
.hb-node h4.hb-h { font-size: 19px; }
.hb-type { font-size: 12px; color: var(--text-muted); margin-bottom: 4px; }
.hb-rel { font-size: 12.5px; color: var(--text-secondary); margin-top: 10px; }
.hb-rel b { color: var(--text-muted); font-weight: 600; }
@media print {
  .hb { display: block; }
  .hb-toc { display: none; }
  .hb-main { padding: 0; max-width: none; }
  .hb-node.depth-1 { page-break-before: always; }
  .kg-figure, table, pre { page-break-inside: avoid; }
}
"""


def build_handbook(kg: KnowledgeGraph, path: Path, build_stats: dict) -> None:
    base_css = (WEB / "app.css").read_text(encoding="utf-8")
    outline = kg.outline()

    # table of contents (domains + topics + items)
    toc: list[str] = ["<ul>"]
    prev_depth = 1
    for n in outline:
        if n.id == ROOT_ID or n.depth == 0:
            continue
        d = min(n.depth, 3)
        while prev_depth < d:
            toc.append("<ul>")
            prev_depth += 1
        while prev_depth > d:
            toc.append("</ul>")
            prev_depth -= 1
        cls = "t-domain" if n.type == "Domain" else "t-topic" if n.type == "Topic" else ""
        toc.append(f'<li><a class="{cls}" href="#n-{n.id}">{html.escape(n.name)}</a></li>')
    while prev_depth > 1:
        toc.append("</ul>")
        prev_depth -= 1
    toc.append("</ul>")

    outgoing: dict[str, list] = {}
    incoming: dict[str, list] = {}
    for e in kg.edges:
        if e.rel == "mentions":
            continue
        outgoing.setdefault(e.source, []).append(e)
        incoming.setdefault(e.target, []).append(e)

    sections: list[str] = []
    for n in outline:
        depth = n.depth
        tag = "h1" if depth == 0 else "h2" if depth == 1 else "h3" if depth == 2 else "h4"
        crumbs = " › ".join(html.escape(c.name) for c in kg.breadcrumb(n.id)[:-1])
        content = re.sub(r'href="#([a-z0-9_]+)"', r'href="#n-\1"', n.html)
        groups: dict[str, list[str]] = {}
        for e in outgoing.get(n.id, []):
            groups.setdefault(RELATIONS[e.rel].forward, []).append(e.target)
        for e in incoming.get(n.id, []):
            groups.setdefault(RELATIONS[e.rel].inverse, []).append(e.source)
        rel_html = "".join(
            f"<div><b>{html.escape(label)}:</b> "
            + ", ".join(f'<a href="#n-{t}">{html.escape(kg.nodes[t].name)}</a>' for t in sorted(set(ids), key=lambda x: kg.nodes[x].name))
            + "</div>"
            for label, ids in groups.items()
        )
        meta = []
        if n.aliases:
            meta.append("Also: " + html.escape(", ".join(n.aliases)))
        if n.bok:
            meta.append("BoK: " + html.escape(n.bok))
        sections.append(
            f'<section class="hb-node depth-{min(depth, 3)}" id="n-{n.id}">'
            f'<div class="hb-crumb">{crumbs}</div>'
            f'<{tag} class="hb-h">{html.escape(n.name)}</{tag}>'
            f'<div class="hb-type">{html.escape(n.type)} · {html.escape(DOMAINS[n.domain].name)}{" · " + " · ".join(meta) if meta else ""}</div>'
            + (f'<div class="d-summary">{html.escape(n.summary)}</div>' if n.summary else "")
            + f'<div class="content">{content}</div>'
            + (f'<div class="hb-rel">{rel_html}</div>' if rel_html else "")
            + "</section>"
        )

    s = kg.stats()
    page = f"""<!DOCTYPE html>
<html lang="en" data-theme="light"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Lean Six Sigma Black Belt - Handbook</title>
<style>{base_css}{HANDBOOK_CSS}</style></head>
<body><div class="hb">
<nav class="hb-toc"><div style="font-weight:700;font-size:15px;margin-bottom:6px">LSSBB Handbook</div>
<div style="color:var(--text-muted);font-size:12px;margin-bottom:10px">{s['nodes']} items · {s['edges']} links · {build_stats.get('examples', 0)} computed examples</div>
{''.join(toc)}</nav>
<main class="hb-main">
<p style="color:var(--text-muted)">Generated {date.today().isoformat()} from the knowledge-graph content. Open <code>index.html</code> for the interactive explorer. Use your browser's Print (Ctrl+P) to make a PDF.</p>
{''.join(sections)}
</main></div></body></html>"""
    path.write_text(page, encoding="utf-8")
