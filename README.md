# Lean Six Sigma Black Belt — Knowledge Graph

A knowledge graph of the whole Lean Six Sigma Black Belt body of knowledge. It has:

- **815 nodes and about 5,600 typed relationships.**
- **About 110,000 words** of explanation.
- **61 computed worked examples** that produce real numbers and charts.
- **35 documented real-world cases.**

It covers the ASQ CSSBB and IASSC ICBB bodies of knowledge, plus Lean, DFSS, history and deployment. Every node links back to the BoK section it belongs to.

## Quick start

**Windows:** double-click **`Open LSSBB Explorer.bat`**.

**Any system:**

```bash
python explore.py
```

The explorer opens in its own window (Edge or Chrome app mode, with no tabs or address bar). If anything in `content/` or the code has changed since the last build, it rebuilds first, which takes about 30 s.

```bash
python explore.py cpk            # open straight at a node
python explore.py --view 3d      # start in the 3D view (map, focus, full or 3d)
python explore.py --tab          # use a normal browser tab instead
```

**First-time setup** (the libraries are already in `lssbb_kg/vendor`):

```bash
pip install -r requirements.txt
python download_assets.py      # fetches Cytoscape.js and 3d-force-graph if missing
```

`output/index.html` is one self-contained file that works offline. You can also open it directly in any modern browser.

| Output | What it is |
|---|---|
| `output/index.html` | Interactive explorer: animated map, focus, full-graph and 3D views, search, filters, learning paths, flashcards |
| `output/handbook.html` | The whole body of knowledge as one printable page (print to PDF from the browser) |
| `output/obsidian_vault/` | One Markdown note per node, with wiki-links and SVG figures. Open the folder as an Obsidian vault. |
| `output/exports/lssbb_kg.json` | Node-link JSON (networkx format) |
| `output/exports/lssbb_kg.graphml` | yEd, Cytoscape Desktop, Gephi |
| `output/exports/lssbb_kg.gexf` | Gephi, with layout positions and colours |
| `output/exports/lssbb_kg.ttl` | RDF/Turtle using SKOS (`https://example.org/lssbb/`) |
| `output/exports/lssbb_kg.cypher` | Neo4j import script (`cypher-shell -f lssbb_kg.cypher`) |
| `output/exports/csv/` | `nodes.csv` and `edges.csv` for spreadsheets or pandas |

Build options:

```bash
python build.py             # full build, then opens the explorer
python build.py --no-open   # full build only
python build.py --fast      # skip computed examples (seconds; good for checking content edits)
python build.py --check     # validate content only, write nothing
python build.py --strict    # treat warnings as errors
python -m pytest -q tests   # 19 tests: content integrity, known-answer statistics, explorer build
```

## Using the explorer

The four views (keys **1**–**4**) are all animated:

1. **Map** shows the 14 domains and 85 topics. Hover a node to light up its links; click it to focus on it.
2. **Focus** shows the selected node and its neighbours (depth 1 or 2), in rings grouped by type. Edge labels show the relationship.
   - Moving between nodes animates: the graph morphs instead of redrawing. Kept nodes glide to their new places, new neighbours fly out of the node you clicked, and old ones fade away.
3. **Full graph** shows all 815 nodes in a force layout. Clicking a node highlights its neighbourhood and zooms smoothly to it.
4. **3D** shows the whole graph in 3D (WebGL), with the domains spread over a sphere.
   - Drag to orbit, scroll to zoom, right-drag to pan.
   - Clicking a node flies the camera to it, dims everything unrelated, and sends particles along its links.
   - The ⟳ button toggles auto-rotation.
   - Labels follow the nodes and hide themselves rather than overlap.

Other controls:

- **Esc** clears a highlight.
- **/** jumps to search.
- The zoom buttons and **Fit** animate.
- **⤓** saves the current view as a PNG, including the 3D view.
- The motion is turned off automatically if your system asks for reduced motion.
- **Left panel:**
  - Search covers names, aliases and summaries.
  - The outline tree lets you browse the hierarchy.
  - Filters work by type and domain.
  - The path finder answers "how is A connected to B?".
- **Detail panel:** the full article for the node, its computed example and figures, its relationships grouped by type, and **Learning path**, which lists the prerequisites in study order.
- **Study mode:** flashcards drawn from node summaries. You can filter them by domain and type, and mark cards as known (progress is saved in the browser).
- **URL options:**
  - `index.html#cpk` opens a node directly.
  - `?view=full` or `?view=3d` starts in that view.
  - `?theme=light` or `?theme=dark` sets the theme.

## Command-line queries

```bash
python kg.py stats                              # counts by type and domain
python kg.py search "gage r&r"                  # search names, aliases and summaries
python kg.py show cpk                           # full node: summary, attributes, relations
python kg.py neighbors fmea                     # grouped relationships
python kg.py path voice_of_customer control_plan
python kg.py prereqs cpk                        # study order of everything Cpk depends on
python kg.py phase control --type Chart         # every chart used in the Control phase
python kg.py tree measure --depth 2             # outline of a domain
```

## What is covered

| Domain | Highlights |
|---|---|
| Foundations | Variation, Deming's funnel and red beads, sigma levels, DPMO, RTY, Kano, Y = f(x) |
| History | Shewhart, Deming, Juran, Ishikawa, Ohno, Motorola, GE, Toyota and 90+ people and events |
| Deployment | Belts and roles, project selection, Hoshin Kanri, X-matrix, change management |
| Business measures | COPQ, NPV, IRR, ROI, balanced scorecard, NPS |
| Team management | Tuckman stages, facilitation, conflict, decision tools |
| Define | Charter, SIPOC, VOC, CTQ trees, Kano, QFD, scoping |
| Measure | Data types, sampling, MSA (Gage R&R, attribute agreement, linearity and bias), capability (Cp, Cpk, Pp, Ppk, non-normal) |
| Statistics | Descriptive statistics, probability, 14 distributions, the central limit theorem, estimation |
| Analyze | Root cause analysis, about 30 hypothesis tests, ANOVA, regression (simple, multiple, logistic), multivariate methods |
| Improve | DOE (full and fractional factorial, RSM, Taguchi), solution selection, piloting, simulation |
| Lean enterprise | Eight wastes, VSM, flow, pull and kanban, takt and line balancing, SMED, TPM and OEE, TOC |
| DFSS | DMADV, IDOV, QFD, axiomatic design, tolerance design, reliability and Weibull |
| Control | About 20 SPC charts, Western Electric and Nelson rules, EWMA and CUSUM, control plans, mistake-proofing, acceptance sampling |
| Case studies | 35 real cases (Motorola, GE, Toyota, Virginia Mason, Challenger, Semmelweis and others) plus three end-to-end example projects |

### Real data vs illustrative data

Some computed examples use **published real datasets**, and the tests reproduce their known answers:

- Student's sleep data (paired t-test).
- R's PlantGrowth data (ANOVA and Tukey).
- The 23 pre-Challenger O-ring flights (logistic regression).
- Semmelweis's 1841–1846 Vienna clinic data (two-proportion test).

Most other examples use **seeded, simulated data**, clearly labelled, that is designed to behave like the scenario described. Every number in the narrative text comes from that computation, not from hand-typed values. The real-world case studies summarise widely reported public accounts. They do not yet cite references. Check figures against the original publications before quoting them.

## Project layout

```
content/              the knowledge itself — 19 Markdown files, one per area
lssbb_kg/
  schema.py           node types, relation types, domains, colours
  parser.py           reads ::: node blocks from content/*.md
  graph.py            builds and validates the graph (networkx)
  render.py           Markdown → HTML, [[wiki-links]], {{example:…}} expansion
  layout.py           radial map layout + force-directed 2D and 3D layouts
  exporters.py        JSON, GraphML, GEXF, Turtle, Cypher, CSV, Obsidian
  site.py             assembles index.html and handbook.html
  examples/           the 61 computed worked examples (numpy, scipy, statsmodels, matplotlib)
  web/                explorer UI (template.html, app.css, app.js)
  vendor/             cytoscape.min.js (2D views), 3d-force-graph.min.js (3D view, bundles Three.js)
build.py              build entry point
explore.py            launcher: rebuild if needed, open the explorer in an app window
Open LSSBB Explorer.bat   double-click launcher for Windows
kg.py                 command-line query tool
tests/test_build.py   integrity and known-answer tests
```

## Adding or editing knowledge

Each node is a block in a `content/*.md` file:

```markdown
<!-- domain: measure -->              (sets the default domain for nodes below)

::: node cpk
name: Cpk (Process Capability Index)
type: Metric
summary: One or two sentences — shown in tooltips, search results and flashcards.
aliases: Cpk, process capability index
part_of: topic_process_capability
requires: cp
uses: specification_limits, within_vs_overall_sigma
phase: Measure, Control
bok: ASQ CSSBB V.F.1 · IASSC 2.4
:::
Markdown body. Link to other nodes with [[standard_deviation]] or [[control_chart|control charts]].
Insert a computed example with {{example:capability_shaft}}.
```

**Header keys:**

- `name`, `type`, `domain`, `summary`, `aliases`, `tags`, `bok`, `phase`, `order`.
- Any relation name followed by a comma-separated list of node ids.

**Relation types:**

- `part_of`, `is_a`, `uses`, `requires`, `produces`, `feeds`, `measures`, `detects`, `reduces`, `assumes`, `extends`, `alternative_to`, `contrasts_with`, `developed_by`, `illustrates`, `precedes`, `influenced`, `associated_with`, `related`.
- Two are generated automatically and must not be written by hand:
  - `used_in` comes from `phase:`.
  - `mentions` comes from `[[wiki-links]]`.
- `requires` drives the learning paths. `part_of` (or `is_a`) places a node in the outline tree.

**Validation:**

- `python build.py --check` reports unknown ids, unknown keys, duplicate ids, unreachable nodes and `requires` cycles.
- The build fails on errors.

**Adding a computed example:**

1. Write a function in a module under `lssbb_kg/examples/`, decorated with `@example("my_key", "Title")`.
2. Have it return an `ExampleResult`:
   - add Markdown with `.md(...)`;
   - add matplotlib figures with `.fig(...)`;
   - helpers are in `_common.py`.
3. Place `{{example:my_key}}` in any node body.

The tests check that every registered example is used and every placeholder has an example.
