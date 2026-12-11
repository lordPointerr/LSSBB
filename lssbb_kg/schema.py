"""Controlled vocabulary of the LSSBB knowledge graph.

Everything that is allowed to appear in the content files is declared here:
domains (and the colour group each one belongs to), node types (and how they
are drawn), and relation types (with their forward/inverse reading).
"""
from __future__ import annotations

from dataclasses import dataclass


# --------------------------------------------------------------------------
# Colour groups. Eight categorical slots, fixed order, taken from the
# validated reference palette (light / dark steps). Domains share a group;
# identity is never carried by colour alone (labels, shapes and the outline
# tree all carry it too).
# --------------------------------------------------------------------------
@dataclass(frozen=True)
class ColorGroup:
    key: str
    label: str
    light: str
    dark: str


COLOR_GROUPS: dict[str, ColorGroup] = {
    g.key: g
    for g in [
        ColorGroup("g1", "Foundations & History", "#2a78d6", "#3987e5"),
        ColorGroup("g2", "Leadership, Teams & Business Measures", "#eb6834", "#d95926"),
        ColorGroup("g3", "Define", "#1baf7a", "#199e70"),
        ColorGroup("g4", "Measure & Statistics", "#eda100", "#c98500"),
        ColorGroup("g5", "Analyze", "#e87ba4", "#d55181"),
        ColorGroup("g6", "Improve, Lean & DFSS", "#008300", "#008300"),
        ColorGroup("g7", "Control", "#6250d6", "#9085e9"),
        ColorGroup("g8", "Real-World Cases", "#e34948", "#e66767"),
    ]
}


@dataclass(frozen=True)
class Domain:
    id: str
    name: str
    group: str
    order: int


DOMAINS: dict[str, Domain] = {
    d.id: d
    for d in [
        Domain("foundations", "Foundations & Philosophy", "g1", 1),
        Domain("history", "History, Pioneers & Organizations", "g1", 2),
        Domain("deployment", "Enterprise-Wide Deployment & Leadership", "g2", 3),
        Domain("business_measures", "Organizational Process Management & Measures", "g2", 4),
        Domain("team_management", "Team Management", "g2", 5),
        Domain("define", "Define Phase", "g3", 6),
        Domain("measure", "Measure Phase", "g4", 7),
        Domain("statistics", "Statistics & Probability", "g4", 8),
        Domain("analyze", "Analyze Phase", "g5", 9),
        Domain("improve", "Improve Phase", "g6", 10),
        Domain("lean_enterprise", "Lean Enterprise & Lean Tools", "g6", 11),
        Domain("dfss", "Design for Six Sigma (DFSS)", "g6", 12),
        Domain("control", "Control Phase", "g7", 13),
        Domain("case_studies", "Real-World Case Studies", "g8", 14),
    ]
}

# `phase:` header values -> the DMAIC phase node they link to (used_in edges).
PHASES: dict[str, str] = {
    "define": "define",
    "measure": "measure",
    "analyze": "analyze",
    "improve": "improve",
    "control": "control",
}

ROOT_ID = "lssbb"


# --------------------------------------------------------------------------
# Node types: Cytoscape shape + base size used by the explorer.
# --------------------------------------------------------------------------
@dataclass(frozen=True)
class NodeType:
    name: str
    shape: str
    size: int
    description: str


NODE_TYPES: dict[str, NodeType] = {
    t.name: t
    for t in [
        NodeType("Root", "star", 110, "The whole Lean Six Sigma Black Belt body of knowledge"),
        NodeType("Domain", "round-hexagon", 78, "A major knowledge area (DMAIC phase or BoK domain)"),
        NodeType("Topic", "round-rectangle", 48, "A body-of-knowledge topic grouping related items"),
        NodeType("Methodology", "round-octagon", 36, "A structured improvement or design roadmap"),
        NodeType("Concept", "ellipse", 26, "An idea, definition or principle you must understand"),
        NodeType("Tool", "round-diamond", 32, "A practical tool or technique you apply"),
        NodeType("Chart", "rectangle", 28, "A chart or graph type"),
        NodeType("Metric", "round-triangle", 30, "A measure, index or formula"),
        NodeType("Statistical Test", "round-pentagon", 30, "An inferential statistical test"),
        NodeType("Distribution", "barrel", 28, "A probability distribution"),
        NodeType("Principle", "round-heptagon", 30, "A guiding principle or philosophy"),
        NodeType("Waste", "cut-rectangle", 28, "A form of waste (muda)"),
        NodeType("Role", "round-tag", 28, "A role in a Lean Six Sigma deployment"),
        NodeType("Person", "ellipse", 28, "A pioneer or thought leader"),
        NodeType("Organization", "bottom-round-rectangle", 30, "A company, institute or standards body"),
        NodeType("Event", "vee", 24, "A milestone on the history timeline"),
        NodeType("Case Study", "concave-hexagon", 34, "A documented real-world example"),
        NodeType("Standard", "tag", 26, "A published standard, handbook or certification"),
        NodeType("Term", "ellipse", 18, "A glossary term"),
        NodeType("Example Project", "rhomboid", 36, "An end-to-end worked project example"),
    ]
}


# --------------------------------------------------------------------------
# Relation types. `forward` reads source -> target, `inverse` reads
# target -> source. Symmetric relations read the same both ways.
# `hierarchical` relations build the outline tree. `auto` relations are
# generated by the build (never written by hand).
# --------------------------------------------------------------------------
@dataclass(frozen=True)
class Relation:
    key: str
    forward: str
    inverse: str
    symmetric: bool = False
    hierarchical: bool = False
    auto: bool = False
    weight: float = 1.0  # layout spring strength


RELATIONS: dict[str, Relation] = {
    r.key: r
    for r in [
        Relation("part_of", "is part of", "includes", hierarchical=True, weight=4.0),
        Relation("is_a", "is a type of", "has subtype", hierarchical=True, weight=2.0),
        Relation("uses", "uses", "is used by", weight=0.6),
        Relation("requires", "requires (prerequisite)", "is a prerequisite for", weight=0.6),
        Relation("produces", "produces", "is produced by", weight=0.6),
        Relation("feeds", "feeds into", "receives input from", weight=0.6),
        Relation("used_in", "is used in", "uses", weight=0.25),
        Relation("measures", "measures", "is measured by", weight=0.6),
        Relation("detects", "detects", "is detected by", weight=0.6),
        Relation("reduces", "reduces / eliminates", "is reduced by", weight=0.6),
        Relation("assumes", "assumes", "is an assumption of", weight=0.5),
        Relation("extends", "extends / generalizes", "is extended by", weight=0.8),
        Relation("alternative_to", "is an alternative to", "is an alternative to", symmetric=True, weight=0.8),
        Relation("contrasts_with", "contrasts with", "contrasts with", symmetric=True, weight=0.8),
        Relation("developed_by", "was developed / popularized by", "developed / popularized", weight=0.5),
        Relation("illustrates", "illustrates", "is illustrated by", weight=0.5),
        Relation("precedes", "is followed by", "follows", weight=0.8),
        Relation("influenced", "influenced", "was influenced by", weight=0.5),
        Relation("associated_with", "is associated with", "is associated with", symmetric=True, weight=0.5),
        Relation("related", "is related to", "is related to", symmetric=True, weight=0.5),
        Relation("mentions", "mentions", "is mentioned in", auto=True, weight=0.05),
    ]
}

# Header keys that are attributes (not relations).
ATTRIBUTE_KEYS = {
    "name",      # display name (required)
    "type",      # one of NODE_TYPES (default: Concept)
    "domain",    # one of DOMAINS (default: the file's domain directive)
    "summary",   # one-sentence definition (strongly recommended)
    "aliases",   # comma-separated alternative names / abbreviations
    "tags",      # comma-separated free tags
    "bok",       # body-of-knowledge references (ASQ CSSBB / IASSC)
    "phase",     # comma-separated DMAIC phases where the item is used
    "order",     # optional integer for sorting siblings in the outline
}
LIST_ATTRIBUTES = {"aliases", "tags", "phase"}
