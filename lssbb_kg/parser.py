"""Parser for the knowledge-graph content files (content/*.md).

File format
-----------
A content file is Markdown split into node blocks::

    <!-- domain: measure -->          (optional; default domain for following nodes)

    ::: node cpk
    name: Cpk - Process Capability Index
    type: Metric
    summary: One-sentence definition.
    aliases: Cpk, capability index
    phase: Measure, Control
    part_of: topic_process_capability
    uses: standard_deviation, specification_limits
    :::
    Markdown body ... may contain [[other_node_id]] / [[other_node_id|label]]
    links and {{example:key}} placeholders for computed worked examples.

Header keys are either attributes (see schema.ATTRIBUTE_KEYS) or relation
types (see schema.RELATIONS); relation values are comma-separated node ids.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path

from .schema import ATTRIBUTE_KEYS, LIST_ATTRIBUTES, RELATIONS

NODE_START = re.compile(r"^:::\s*node\s+(?P<id>[A-Za-z0-9_\-]+)\s*$")
HEADER_END = re.compile(r"^:::\s*$")
DOMAIN_DIRECTIVE = re.compile(r"^\s*<!--\s*domain:\s*(?P<domain>[a-z_]+)\s*-->\s*$")
HEADER_LINE = re.compile(r"^(?P<key>[a-z_]+)\s*:\s*(?P<value>.*)$")
VALID_ID = re.compile(r"^[a-z][a-z0-9_]*$")


@dataclass
class NodeSpec:
    """A node exactly as written in a content file (before graph assembly)."""

    id: str
    source: str  # "file.md:line"
    seq: int  # global appearance order (used for outline sorting)
    default_domain: str | None = None
    attrs: dict = field(default_factory=dict)
    relations: dict[str, list[str]] = field(default_factory=dict)
    body: str = ""


def parse_file(path: Path, seq_start: int = 0) -> tuple[list[NodeSpec], list[str]]:
    """Parse one content file. Returns (node specs, error messages)."""
    errors: list[str] = []
    specs: list[NodeSpec] = []
    default_domain: str | None = None
    current: NodeSpec | None = None
    in_header = False
    body: list[str] = []
    seq = seq_start

    def flush() -> None:
        if current is not None:
            if in_header:
                errors.append(f"{current.source}: header of node '{current.id}' is never closed with ':::'")
            current.body = "\n".join(body).strip("\n")
            specs.append(current)

    text = path.read_text(encoding="utf-8")
    for lineno, line in enumerate(text.splitlines(), 1):
        start = NODE_START.match(line)
        if start:
            flush()
            node_id = start["id"]
            if not VALID_ID.match(node_id):
                errors.append(f"{path.name}:{lineno}: invalid node id '{node_id}' (use lower_snake_case)")
            current = NodeSpec(id=node_id, source=f"{path.name}:{lineno}", seq=seq, default_domain=default_domain)
            seq += 1
            in_header = True
            body = []
            continue

        if not in_header:
            directive = DOMAIN_DIRECTIVE.match(line)
            if directive:
                default_domain = directive["domain"]
                continue
        if current is None:
            continue  # free text before the first node is ignored (file preamble)

        if in_header:
            if HEADER_END.match(line):
                in_header = False
                continue
            if not line.strip():
                continue
            header = HEADER_LINE.match(line.strip())
            if not header:
                errors.append(f"{path.name}:{lineno}: malformed header line in '{current.id}': {line.strip()!r}")
                continue
            key, value = header["key"], header["value"].strip()
            if key in RELATIONS:
                if RELATIONS[key].auto:
                    errors.append(f"{path.name}:{lineno}: relation '{key}' is generated automatically; do not write it")
                    continue
                targets = [t.strip() for t in value.split(",") if t.strip()]
                current.relations.setdefault(key, []).extend(targets)
            elif key in ATTRIBUTE_KEYS:
                if key in LIST_ATTRIBUTES:
                    current.attrs[key] = [v.strip() for v in value.split(",") if v.strip()]
                else:
                    current.attrs[key] = value
            else:
                errors.append(f"{path.name}:{lineno}: unknown header key '{key}' in '{current.id}'")
        else:
            body.append(line)

    flush()
    return specs, errors


def parse_directory(content_dir: Path) -> tuple[list[NodeSpec], list[str]]:
    """Parse every *.md file in `content_dir` (sorted by file name)."""
    all_specs: list[NodeSpec] = []
    all_errors: list[str] = []
    files = sorted(p for p in content_dir.glob("*.md") if not p.name.startswith("_"))
    if not files:
        all_errors.append(f"no content files found in {content_dir}")
    for path in files:
        specs, errors = parse_file(path, seq_start=len(all_specs))
        all_specs.extend(specs)
        all_errors.extend(errors)
    return all_specs, all_errors
