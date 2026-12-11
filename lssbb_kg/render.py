"""Render node bodies (Markdown + wiki-links + computed examples) to HTML."""
from __future__ import annotations

import html
import re

import markdown

from . import examples
from .graph import EXAMPLE_TOKEN, WIKILINK, KnowledgeGraph

MD_EXTENSIONS = [
    "tables",
    "fenced_code",
    "sane_lists",
    "admonition",
    "md_in_html",
    "attr_list",
    "def_list",
]
FIG_TOKEN = "KGFIGTOKEN{:05d}"
FIG_PARAGRAPH = re.compile(r"<p>\s*KGFIGTOKEN(\d{5})\s*</p>")


def _link_html(kg: KnowledgeGraph, target: str, label: str | None) -> str:
    node = kg.nodes.get(target)
    if node is None:
        return f'<span class="kg-missing">{html.escape(label or target)}</span>'
    text = html.escape(label or node.name)
    title = html.escape(node.summary or node.name, quote=True)
    return f'<a class="kg-link" href="#{target}" data-node="{target}" title="{title}">{text}</a>'


_LIST_ITEM = re.compile(r"^\s*(?:[-*+]|\d+\.)\s+\S")


def normalize_markdown(text: str) -> str:
    """Insert the blank lines Python-Markdown needs around lists, tables and headings.

    Authors (and GitHub-flavoured Markdown) commonly write a paragraph line directly
    followed by a list or table; Python-Markdown would merge them into one paragraph.
    Fenced code blocks are left untouched.
    """
    out: list[str] = []
    in_fence = in_list = in_table = False
    for line in text.split("\n"):
        stripped = line.strip()
        prev_blank = not out or not out[-1].strip()
        if stripped.startswith("```"):
            if not in_fence and not prev_blank:
                out.append("")
            in_fence = not in_fence
            out.append(line)
            in_list = in_table = False
            continue
        if in_fence:
            out.append(line)
            continue
        if not stripped:
            out.append(line)
            in_table = False
            continue
        is_list = bool(_LIST_ITEM.match(line))
        is_table = stripped.startswith("|")
        is_heading = stripped.startswith("#")
        indented = line[:1] in (" ", "\t")
        if is_heading:
            if not prev_blank:
                out.append("")
            in_list = in_table = False
        elif is_table:
            if not in_table and not prev_blank:
                out.append("")
            in_table, in_list = True, False
        elif is_list:
            if not in_list and not prev_blank:
                out.append("")
            in_list, in_table = True, False
        elif indented and in_list:
            pass  # continuation of a list item
        else:
            if (in_list or in_table) and not prev_blank:
                out.append("")
            in_list = in_table = False
        out.append(line)
    return "\n".join(out)


def render_markdown(text: str, kg: KnowledgeGraph) -> str:
    text = normalize_markdown(text)
    text = WIKILINK.sub(lambda m: _link_html(kg, m["id"], m["label"]), text)
    return markdown.markdown(text, extensions=MD_EXTENSIONS, output_format="html")


def render_all(kg: KnowledgeGraph, with_examples: bool = True) -> dict:
    """Render every node's body into `node.html`. Returns build statistics."""
    figures: list = []
    used_examples: set[str] = set()
    if with_examples:
        examples.load_all()

    def expand_example(match: re.Match) -> str:
        key = match["key"]
        if key not in examples.REGISTRY:
            if with_examples:
                kg.errors.append(f"unknown computed example '{{{{example:{key}}}}}'")
            return f"\n\n*(Computed example `{key}` is not available.)*\n\n"
        if not with_examples:
            return "\n\n*(Computed worked example omitted in fast build - run `python build.py` for the full version.)*\n\n"
        used_examples.add(key)
        result = examples.run(key)
        chunks = [f'\n\n<div class="kg-example" markdown="1">\n\n#### Computed worked example: {result.title}\n']
        for part in result.parts:
            if isinstance(part, examples.Figure):
                figures.append(part)
                chunks.append("\n\n" + FIG_TOKEN.format(len(figures) - 1) + "\n\n")
            else:
                chunks.append("\n\n" + part.strip("\n") + "\n\n")
        chunks.append("\n</div>\n\n")
        return "".join(chunks)

    for node in kg.nodes.values():
        body = EXAMPLE_TOKEN.sub(expand_example, node.body)
        rendered = render_markdown(body, kg)

        def put_figure(m: re.Match) -> str:
            fig = figures[int(m.group(1))]
            cap = f"<figcaption>{html.escape(fig.caption)}</figcaption>" if fig.caption else ""
            return f'<figure class="kg-figure">{fig.svg}{cap}</figure>'

        node.html = FIG_PARAGRAPH.sub(put_figure, rendered)

    if with_examples:
        unused = sorted(set(examples.REGISTRY) - used_examples)
        for key in unused:
            kg.warnings.append(f"computed example '{key}' is defined but not used by any node")
    return {"figures": len(figures), "examples": len(used_examples)}
