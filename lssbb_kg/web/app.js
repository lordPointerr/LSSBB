/* LSSBB Knowledge Graph explorer - vanilla JS + Cytoscape.js (no network access needed) */
(function () {
  "use strict";
  const $ = (id) => document.getElementById(id);
  const KG = JSON.parse($("kg-data").textContent);
  const NODES = KG.nodes;
  const byId = new Map(NODES.map((n) => [n.id, n]));
  const EDGES = KG.edges.map((e, i) => ({ i: i, s: e[0], t: e[1], r: e[2] }));
  const REL = KG.relations;
  const REL_KEYS = Object.keys(REL);
  const TYPES = KG.types;
  const GROUPS = KG.groups;
  const DOMAINS = KG.domains;

  const outE = new Map(), inE = new Map(), kids = new Map();
  const push = (m, k, v) => { let a = m.get(k); if (!a) m.set(k, (a = [])); a.push(v); };
  EDGES.forEach((e) => { push(outE, e.s, e); push(inE, e.t, e); });
  NODES.forEach((n) => { if (n.parent) push(kids, n.parent, n); });
  const incident = (id) => (outE.get(id) || []).concat(inE.get(id) || []);

  const descCount = new Map();
  function countDesc(id) {
    if (descCount.has(id)) return descCount.get(id);
    let c = 0;
    (kids.get(id) || []).forEach((k) => { c += 1 + countDesc(k.id); });
    descCount.set(id, c);
    return c;
  }

  const esc = (s) => String(s == null ? "" : s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));

  // ------------------------------------------------------------------ state
  const state = {
    view: "map",
    selected: null,
    depth: 1,
    mentions: false,
    focusLayout: "rings",
    types: new Set(Object.keys(TYPES)),
    rels: new Set(REL_KEYS.filter((k) => k !== "mentions")),
  };

  const theme = () => document.documentElement.getAttribute("data-theme") === "dark" ? "dark" : "light";
  const css = (name) => getComputedStyle(document.documentElement).getPropertyValue(name).trim();
  const colorOf = (n) => GROUPS[n.group][theme()];

  // ------------------------------------------------------------ shape icons
  function poly(n, r, rot) {
    const pts = [];
    for (let i = 0; i < n; i++) {
      const a = rot + (2 * Math.PI * i) / n;
      pts.push((7 + r * Math.cos(a)).toFixed(2) + "," + (7 + r * Math.sin(a)).toFixed(2));
    }
    return pts.join(" ");
  }
  function star() {
    const pts = [];
    for (let i = 0; i < 10; i++) {
      const r = i % 2 ? 2.8 : 6.5, a = -Math.PI / 2 + (Math.PI * i) / 5;
      pts.push((7 + r * Math.cos(a)).toFixed(2) + "," + (7 + r * Math.sin(a)).toFixed(2));
    }
    return pts.join(" ");
  }
  const SHAPES = {
    "star": (c) => `<polygon points="${star()}" fill="${c}"/>`,
    "round-hexagon": (c) => `<polygon points="${poly(6, 6, 0)}" fill="${c}" stroke="${c}" stroke-linejoin="round" stroke-width="1.5"/>`,
    "round-rectangle": (c) => `<rect x="1" y="3" width="12" height="8" rx="2.5" fill="${c}"/>`,
    "round-octagon": (c) => `<polygon points="${poly(8, 6, Math.PI / 8)}" fill="${c}" stroke="${c}" stroke-linejoin="round"/>`,
    "ellipse": (c) => `<circle cx="7" cy="7" r="5.6" fill="${c}"/>`,
    "round-diamond": (c) => `<polygon points="7,1 13,7 7,13 1,7" fill="${c}" stroke="${c}" stroke-linejoin="round"/>`,
    "rectangle": (c) => `<rect x="2" y="2" width="10" height="10" fill="${c}"/>`,
    "round-triangle": (c) => `<polygon points="7,1.5 12.8,12 1.2,12" fill="${c}" stroke="${c}" stroke-linejoin="round"/>`,
    "round-pentagon": (c) => `<polygon points="${poly(5, 6, -Math.PI / 2)}" fill="${c}" stroke="${c}" stroke-linejoin="round"/>`,
    "barrel": (c) => `<path d="M3 2 Q1 7 3 12 L11 12 Q13 7 11 2 Z" fill="${c}"/>`,
    "round-heptagon": (c) => `<polygon points="${poly(7, 6, -Math.PI / 2)}" fill="${c}" stroke="${c}" stroke-linejoin="round"/>`,
    "cut-rectangle": (c) => `<polygon points="4,2 10,2 12,4 12,10 10,12 4,12 2,10 2,4" fill="${c}"/>`,
    "round-tag": (c) => `<polygon points="1,3 9,3 13,7 9,11 1,11" fill="${c}" stroke="${c}" stroke-linejoin="round"/>`,
    "bottom-round-rectangle": (c) => `<path d="M1 2 H13 V9 Q13 12 10 12 H4 Q1 12 1 9 Z" fill="${c}"/>`,
    "vee": (c) => `<polygon points="1,2 7,6 13,2 7,13" fill="${c}"/>`,
    "concave-hexagon": (c) => `<polygon points="1,2 13,2 11,7 13,12 1,12 3,7" fill="${c}"/>`,
    "tag": (c) => `<polygon points="1,3 9,3 13,7 9,11 1,11" fill="${c}"/>`,
    "rhomboid": (c) => `<polygon points="4,2 13,2 10,12 1,12" fill="${c}"/>`,
  };
  function shapeIcon(type, color, size) {
    const t = TYPES[type] || TYPES.Concept;
    const draw = SHAPES[t.shape] || SHAPES.ellipse;
    const ring = type === "Person" ? `<circle cx="7" cy="7" r="6.4" fill="none" stroke="${color}" stroke-width="0.9"/>` : "";
    const inner = type === "Person" ? `<circle cx="7" cy="7" r="4.4" fill="${color}"/>` : draw(color);
    return `<svg width="${size || 13}" height="${size || 13}" viewBox="0 0 14 14" aria-hidden="true">${ring}${inner}</svg>`;
  }

  // --------------------------------------------------------------- search
  let textReady = false;
  function prepText() {
    if (textReady) return;
    NODES.forEach((n) => {
      const plain = (n.html || "")
        .replace(/<svg[\s\S]*?<\/svg>/g, " ")
        .replace(/<[^>]+>/g, " ")
        .replace(/&amp;/g, "&").replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&quot;/g, '"').replace(/&#39;/g, "'")
        .replace(/\s+/g, " ");
      n._plain = plain;
      n._text = plain.toLowerCase();
      n._name = n.name.toLowerCase();
      n._alias = (n.aliases || []).join(" | ").toLowerCase();
      n._sum = (n.summary || "").toLowerCase();
      n._tags = (n.tags || []).join(" ").toLowerCase();
    });
    textReady = true;
  }
  const norm = (s) => s.toLowerCase().replace(/[‐-―]/g, "-").trim();
  function search(q, limit) {
    prepText();
    q = norm(q);
    if (!q) return [];
    const terms = q.split(/\s+/).filter(Boolean);
    const out = [];
    for (const n of NODES) {
      let s = 0;
      if (n._name === q) s += 120;
      else if (n._name.startsWith(q)) s += 70;
      else if (n._name.includes(q)) s += 45;
      if (n._alias) {
        const al = n._alias.split(" | ");
        if (al.includes(q)) s += 90;
        else if (al.some((a) => a.startsWith(q))) s += 45;
        else if (n._alias.includes(q)) s += 25;
      }
      let ok = true;
      for (const t of terms) {
        const inName = n._name.includes(t), inAl = n._alias.includes(t), inSum = n._sum.includes(t), inTag = n._tags.includes(t);
        const inText = inName || inAl || inSum || inTag || n._text.includes(t);
        if (!inText) { ok = false; break; }
        s += (inName ? 10 : 0) + (inAl ? 7 : 0) + (inSum ? 4 : 0) + (inTag ? 3 : 0);
        let c = 0, idx = n._text.indexOf(t);
        while (idx !== -1 && c < 8) { c++; idx = n._text.indexOf(t, idx + t.length); }
        s += c * 0.6;
      }
      if (!ok) continue;
      if (n.type === "Domain" || n.type === "Topic") s += 2;
      out.push([s, n]);
    }
    out.sort((a, b) => b[0] - a[0]);
    return out.slice(0, limit || 14).map((x) => x[1]);
  }
  function snippet(n, q) {
    const terms = norm(q).split(/\s+/).filter(Boolean);
    let src = n.summary || "";
    const low = src.toLowerCase();
    if (!terms.some((t) => low.includes(t))) {
      const text = n._plain || "";
      const pos = n._text.indexOf(terms[0] || "");
      if (pos >= 0) src = (pos > 60 ? "…" : "") + text.slice(Math.max(0, pos - 60), pos + 140) + "…";
    }
    let h = esc(src);
    terms.forEach((t) => {
      if (t.length < 2) return;
      const re = new RegExp("(" + t.replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + ")", "ig");
      h = h.replace(re, "<mark>$1</mark>");
    });
    return h;
  }

  const input = $("search"), results = $("results");
  let active = -1, current = [];
  function renderResults() {
    const q = input.value;
    current = search(q, 14);
    active = current.length ? 0 : -1;
    if (!q.trim()) { results.classList.remove("open"); return; }
    if (!current.length) {
      results.innerHTML = '<div class="result"><span></span><span class="r-meta">No matches. Try a synonym or abbreviation (e.g. "GR&R", "Cpk", "VSM").</span></div>';
    } else {
      results.innerHTML = current.map((n, i) =>
        `<div class="result${i === active ? " active" : ""}" data-id="${n.id}" role="option">
          <span>${shapeIcon(n.type, colorOf(n))}</span><span class="r-name">${esc(n.name)}</span>
          <span class="r-meta">${esc(n.type)} · ${esc(DOMAINS[n.domain].name)}</span>
          <span class="r-snip">${snippet(n, q)}</span></div>`).join("");
    }
    results.classList.add("open");
  }
  input.addEventListener("input", renderResults);
  input.addEventListener("focus", () => { if (input.value.trim()) renderResults(); });
  input.addEventListener("keydown", (ev) => {
    if (ev.key === "ArrowDown" || ev.key === "ArrowUp") {
      if (!current.length) return;
      active = (active + (ev.key === "ArrowDown" ? 1 : current.length - 1)) % current.length;
      [...results.children].forEach((c, i) => c.classList.toggle("active", i === active));
      results.children[active].scrollIntoView({ block: "nearest" });
      ev.preventDefault();
    } else if (ev.key === "Enter") {
      if (active >= 0 && current[active]) go(current[active].id);
    } else if (ev.key === "Escape") {
      results.classList.remove("open");
      input.blur();
    }
  });
  results.addEventListener("mousedown", (ev) => {
    const r = ev.target.closest(".result[data-id]");
    if (r) { ev.preventDefault(); go(r.dataset.id); }
  });
  document.addEventListener("click", (ev) => { if (!ev.target.closest(".search-wrap")) results.classList.remove("open"); });

  // ---------------------------------------------------------------- graph
  // Three stacked layers that crossfade:
  //   main - map / focus / path: ONE persistent Cytoscape instance that morphs
  //          between states (nodes glide to new places, newcomers fly out of
  //          the clicked node, leavers fade away, the camera eases along)
  //   full - every node (its own Cytoscape instance, built once per filter set)
  //   3d   - 3d-force-graph (Three.js / WebGL): orbit, fly-to, flowing links
  const MOTION = !(window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches);
  const DUR = MOTION ? 750 : 0;
  const EASE = "ease-in-out-cubic";
  let cy = null, cyFull = null, fullKey = "", curLayout = null, morphToken = 0;
  let layer = "main";
  const activeCy = () => (layer === "full" ? cyFull : layer === "main" ? cy : null);
  const filterKey = () => [...state.types].sort().join(",") + "|" + [...state.rels].sort().join(",") + "|" + state.mentions;

  function cyStyle(big) {
    const ink = css("--text-primary"), ink2 = css("--text-secondary"), muted = css("--text-muted");
    const page = css("--page"), surface = css("--surface-1"), axis = css("--axis"), accent = css("--accent");
    const sans = css("--sans") || "system-ui, sans-serif";
    const tr = big ? {} : {
      "transition-property": "opacity, text-opacity, width, height, border-width, underlay-opacity, line-color, target-arrow-color, background-color",
      "transition-duration": "0.4s", "transition-timing-function": "ease-in-out-sine",
    };
    return [
      { selector: "node", style: Object.assign({
        "background-color": "data(color)", "shape": "data(shape)", "width": "data(size)", "height": "data(size)",
        "label": "data(label)", "font-family": sans, "font-size": "data(fs)", "font-weight": "data(fw)", "color": ink,
        "text-valign": "bottom", "text-halign": "center", "text-margin-y": 4, "text-wrap": "wrap", "text-max-width": "data(tw)",
        "text-background-color": page, "text-background-opacity": 0.78, "text-background-padding": 2, "text-background-shape": "roundrectangle",
        "border-width": 1.5, "border-color": surface, "min-zoomed-font-size": 7, "overlay-opacity": 0,
        "underlay-color": accent, "underlay-opacity": 0, "underlay-padding": 10, "underlay-shape": "ellipse",
      }, tr) },
      { selector: 'node[type = "Person"]', style: { "border-style": "double", "border-width": 5, "border-color": surface } },
      { selector: "node.hl", style: { "border-width": 3, "border-color": accent, "z-index": 90 } },
      { selector: "node.sel", style: { "border-width": 3.5, "border-color": ink, "underlay-opacity": 0.3, "z-index": 99 } },
      { selector: "node.hov", style: { "underlay-opacity": 0.22, "z-index": 98 } },
      { selector: "node.faded", style: { "opacity": 0.13, "text-opacity": 0 } },
      { selector: "node.dim", style: { "opacity": 0.2, "text-opacity": 0.25 } },
      { selector: "edge", style: Object.assign({
        "width": 1, "line-color": axis, "opacity": 0.75, "curve-style": "bezier",
        "target-arrow-shape": "triangle", "target-arrow-color": axis, "arrow-scale": 0.7,
        "font-family": sans, "font-size": 9, "color": muted, "text-rotation": "autorotate",
        "text-background-color": page, "text-background-opacity": 0.85, "text-background-padding": 1,
      }, tr) },
      { selector: "edge.hier", style: { "width": 1.6, "line-color": muted, "target-arrow-color": muted } },
      { selector: "edge.sym", style: { "target-arrow-shape": "none" } },
      { selector: "edge.mention", style: { "line-style": "dotted", "opacity": 0.5 } },
      { selector: "edge.lbl", style: { "label": "data(label)" } },
      { selector: "edge.faint", style: { "opacity": 0.28, "width": 0.8 } },
      { selector: "edge.hl", style: { "line-color": ink2, "target-arrow-color": ink2, "width": 2, "opacity": 1, "z-index": 80 } },
      { selector: "edge.faded", style: { "opacity": 0.04 } },
      { selector: "edge.thin", style: { "curve-style": "haystack", "haystack-radius": 0, "target-arrow-shape": "none", "width": 0.6, "opacity": 0.35 } },
      { selector: "edge.thin.hl", style: { "width": 1.6, "opacity": 0.95 } },
      { selector: "edge.dim", style: { "opacity": 0.06 } },
      { selector: "edge.hov", style: { "line-color": accent, "target-arrow-color": accent, "width": 2.2, "opacity": 1, "z-index": 85 } },
      { selector: "edge.pathedge", style: { "line-color": accent, "target-arrow-color": accent, "width": 3, "opacity": 1, "label": "data(label)", "color": ink2 } },
      { selector: ".entering", style: { "opacity": 0, "text-opacity": 0 } },
      { selector: ".leaving", style: { "opacity": 0, "text-opacity": 0, "events": "no" } },
    ];
  }
  function fontFor(n, view) {
    if (n.type === "Root") return [view === "map" ? 34 : 22, 700, 240];
    if (n.type === "Domain") return [view === "full" ? 30 : view === "map" ? 28 : 16, 700, view === "map" ? 230 : 170];
    if (n.type === "Topic") return [view === "full" ? 15 : view === "map" ? 17 : 12.5, 600, 150];
    return [view === "focus" ? 10.5 : 11, 400, 120];
  }
  function nodeEl(n, view, extra) {
    const t = TYPES[n.type] || TYPES.Concept;
    const [fs, fw, tw] = fontFor(n, view);
    let size = t.size;
    if (view === "full" && n.type === "Domain") size = 120;
    if (view === "map") size = n.type === "Root" ? 130 : n.type === "Domain" ? 96 : 40;
    let label = n.name;
    const maxLen = (n.type === "Domain" || n.type === "Root") ? 60 : 34;
    if (label.length > maxLen) label = label.slice(0, maxLen - 1).replace(/[\s,(:·-]+$/, "") + "…";
    return Object.assign({
      group: "nodes",
      data: { id: n.id, label: label, color: colorOf(n), shape: t.shape, size: size, fs: fs, fw: fw, tw: tw, type: n.type },
    }, extra || {});
  }
  function edgeEl(e, extraClass) {
    const r = REL[e.r];
    const cls = [r.hierarchical ? "hier" : "", r.symmetric ? "sym" : "", e.r === "mentions" ? "mention" : "", extraClass || ""].join(" ").trim();
    return { group: "edges", data: { id: "e" + e.i, source: e.s, target: e.t, rel: e.r, label: r.forward }, classes: cls };
  }
  const edgeOk = (e) => state.rels.has(e.r) || (state.mentions && e.r === "mentions");
  const typeOk = (id) => { const n = byId.get(id); return n && state.types.has(n.type); };

  // -- hover: light up a node's links, dim the rest (main view) -----------
  let hoverTimer = 0;
  function hoverOn(c, node, big) {
    clearTimeout(hoverTimer);
    hoverTimer = setTimeout(() => {
      if (node.removed() || node.hasClass("leaving")) return;
      c.batch(() => {
        c.elements(".hov").removeClass("hov");
        c.elements(".dim").removeClass("dim");
        node.addClass("hov");
        node.connectedEdges().addClass("hov");
        if (!big) c.elements().not(node.closedNeighborhood()).addClass("dim");
      });
    }, big ? 50 : 25);
  }
  function hoverOff(c) {
    clearTimeout(hoverTimer);
    hoverTimer = setTimeout(() => c.batch(() => { c.elements(".hov").removeClass("hov"); c.elements(".dim").removeClass("dim"); }), 30);
  }
  function bindCy(c, big) {
    const box = c.container();
    c.on("tap", "node", (ev) => onNodeTap(ev.target.id()));
    c.on("tap", (ev) => { if (ev.target === c) onBackgroundTap(); });
    c.on("mouseover", "node", (ev) => { box.style.cursor = "pointer"; showTip(ev, byId.get(ev.target.id())); hoverOn(c, ev.target, big); });
    c.on("mouseout", "node", () => { box.style.cursor = ""; hideTip(); hoverOff(c); });
    c.on("mouseover", "edge", (ev) => showEdgeTip(ev));
    c.on("mouseout", "edge", hideTip);
    c.on("viewport", hideTip);
  }
  function getMain() {
    if (cy) return cy;
    cy = cytoscape({
      container: $("cy"), elements: [], style: cyStyle(false),
      minZoom: 0.03, maxZoom: 3.5, wheelSensitivity: 0.3, boxSelectionEnabled: false,
    });
    bindCy(cy, false);
    return cy;
  }

  // -- morph: animate the main graph from its current state to `els` -------
  function morph(els, layoutOpts, opt) {
    opt = opt || {};
    const c = getMain();
    const token = ++morphToken;
    if (curLayout) { try { curLayout.stop(); } catch (e) { /* already stopped */ } curLayout = null; }
    c.$(".leaving").remove();
    c.elements(".entering").removeClass("entering");
    const want = new Map(els.map((el) => [el.data.id, el]));
    const first = c.nodes().length === 0;
    const o = opt.origin ? c.$id(opt.origin) : null;
    const vpCentre = { x: (c.width() / 2 - c.pan().x) / c.zoom(), y: (c.height() / 2 - c.pan().y) / c.zoom() };
    const start = o && o.nonempty() ? Object.assign({}, o.position()) : (first ? { x: 0, y: 0 } : vpCentre);
    const targets = new Map();
    const added = [];
    c.batch(() => {
      const gone = c.elements().filter((x) => !want.has(x.id()));
      gone.removeClass("hov dim sel hl").addClass("leaving");
      setTimeout(() => gone.remove(), MOTION ? 420 : 0);
      want.forEach((el, id) => {
        const ex = c.$id(id);
        if (el.position) targets.set(id, el.position);
        if (ex.nonempty()) {
          ex.data(el.data);
          ex.classes(el.classes || "");
        } else {
          const copy = Object.assign({}, el, { classes: ((el.classes || "") + " entering").trim() });
          if (el.group === "nodes") copy.position = Object.assign({}, start);
          added.push(copy);
        }
      });
      c.add(added);
    });
    // first paint: frame the destination straight away so the opening
    // animation unfolds in place instead of flying in from a corner
    if (first && targets.size) {
      const xs = [...targets.values()].map((p) => p.x), ys = [...targets.values()].map((p) => p.y);
      const x1 = Math.min(...xs), x2 = Math.max(...xs), y1 = Math.min(...ys), y2 = Math.max(...ys);
      const pad = 90, z = Math.min((c.width() - 2 * pad) / Math.max(x2 - x1, 1), (c.height() - 2 * pad) / Math.max(y2 - y1, 1), 1.5);
      c.viewport({ zoom: z, pan: { x: c.width() / 2 - z * (x1 + x2) / 2, y: c.height() / 2 - z * (y1 + y2) / 2 } });
    } else if (first) {
      c.viewport({ zoom: 1, pan: { x: c.width() / 2, y: c.height() / 2 } });
    }
    const newNodes = c.nodes(".entering"), newEdges = c.edges(".entering");
    requestAnimationFrame(() => newNodes.removeClass("entering"));
    const lay = Object.assign({ animate: MOTION, animationDuration: first ? DUR * 1.5 : DUR, animationEasing: EASE, fit: true, padding: 40 }, layoutOpts);
    if (lay.name === "preset") lay.positions = (n) => targets.get(n.id()) || n.position();
    if (lay.name === "cose") { lay.animate = MOTION ? "end" : false; lay.randomize = false; }
    curLayout = c.elements().not(".leaving").layout(lay);
    // links fade in once the nodes have arrived; the timer covers layouts
    // that were interrupted by a newer click and never report "layoutstop"
    let finished = false;
    const finish = () => {
      if (finished) return;
      finished = true;
      newEdges.removeClass("entering");
      if (token === morphToken && opt.done) opt.done();
    };
    curLayout.one("layoutstop", finish);
    setTimeout(finish, (lay.animate ? lay.animationDuration : 0) + 150);
    curLayout.run();
  }

  function renderMap() {
    const keep = NODES.filter((n) => n.ox !== null && n.ox !== undefined);
    const ids = new Set(keep.map((n) => n.id));
    const els = keep.map((n) => nodeEl(n, "map", { position: { x: n.ox, y: n.oy } }));
    EDGES.forEach((e) => { if (e.r === "part_of" && ids.has(e.s) && ids.has(e.t)) els.push(edgeEl(e)); });
    morph(els, { name: "preset", padding: 30 }, { origin: state.selected });
    if (state.selected && ids.has(state.selected)) cy.$id(state.selected).addClass("sel");
    $("view-title").textContent = "Overview map · click a domain or topic to explore it · hover to light up its links";
  }

  function neighbourhood(center, depth) {
    const ring = new Map([[center, 0]]);
    let frontier = [center];
    const cap = 260;
    for (let d = 1; d <= depth && ring.size < cap; d++) {
      const next = [];
      for (const id of frontier) {
        for (const e of incident(id)) {
          if (!edgeOk(e)) continue;
          const other = e.s === id ? e.t : e.s;
          if (ring.has(other) || !typeOk(other)) continue;
          if (ring.size >= cap) break;
          ring.set(other, d);
          next.push(other);
        }
      }
      frontier = next;
    }
    return ring;
  }
  function renderFocus(center) {
    const n = byId.get(center);
    if (!n) return renderMap();
    const ring = neighbourhood(center, state.depth);
    const parentish = new Set();
    incident(center).forEach((e) => { if (REL[e.r].hierarchical) parentish.add(e.s === center ? e.t : e.s); });
    // rings: centre, then hierarchy neighbours, then other direct links, then
    // depth-2 items. Big groups are split over several rings whose capacity
    // grows with the radius, so a 120-item neighbourhood becomes a compact
    // dartboard instead of one huge circle. Items are grouped by type.
    const groups = [[], [], []];
    ring.forEach((d, id) => { if (d > 0) groups[d === 1 ? (parentish.has(id) ? 0 : 1) : 2].push(id); });
    const byType = (a, b) => { const x = byId.get(a), y = byId.get(b); return x.type === y.type ? x.name.localeCompare(y.name) : x.type < y.type ? -1 : 1; };
    const ringVal = new Map([[center, 1000]]);
    let k = 1;
    groups.forEach((g) => {
      if (!g.length) return;
      g.sort(byType);
      let m = 0, room = 0;
      while (room < g.length) { room += 10 + 9 * (k + m); m++; }
      const caps = Array.from({ length: m }, (_, i) => 10 + 9 * (k + i));
      const total = caps.reduce((a, b) => a + b, 0);
      let i = 0;
      caps.forEach((cap, j) => {
        const take = j === m - 1 ? g.length - i : Math.round((g.length * cap) / total);
        g.slice(i, i + take).forEach((id) => ringVal.set(id, 1000 - 10 * (k + j)));
        i += take;
      });
      k += m;
    });
    const els = [];
    ring.forEach((d, id) => {
      const el = nodeEl(byId.get(id), "focus");
      el.data.ring = ringVal.get(id) || 0;
      els.push(el);
    });
    const edges = EDGES.filter((e) => edgeOk(e) && ring.has(e.s) && ring.has(e.t));
    const direct = edges.filter((e) => e.s === center || e.t === center).length;
    edges.forEach((e) => {
      const own = e.s === center || e.t === center;
      els.push(edgeEl(e, own && direct <= 40 ? "lbl" : (own ? "" : "faint")));
    });
    const layout = state.focusLayout === "rings"
      ? { name: "concentric", concentric: (x) => x.data("ring"), levelWidth: () => 1, minNodeSpacing: 46, spacingFactor: 1.05, avoidOverlap: true, padding: 40, startAngle: (3 / 2) * Math.PI }
      : { name: "cose", nodeRepulsion: () => 12000, idealEdgeLength: () => 110, nodeOverlap: 20, gravity: 0.5, numIter: 1500, padding: 40 };
    morph(els, layout, { origin: center });
    cy.$id(center).addClass("sel");
    $("view-title").textContent = `Focus: ${n.name} · ${ring.size - 1} connected item${ring.size === 2 ? "" : "s"} (depth ${state.depth})`;
  }

  function renderPath(path, edgesOnPath) {
    state.view = "path";
    showLayer("main");
    const els = path.map((id, i) => nodeEl(byId.get(id), "focus", { position: { x: i * 230, y: (i % 2) * 90 } }));
    edgesOnPath.forEach((e) => els.push(edgeEl(e, "pathedge")));
    morph(els, { name: "preset", padding: 60 }, { origin: path[0] });
    $("view-title").textContent = `Path: ${byId.get(path[0]).name} → ${byId.get(path[path.length - 1]).name} (${path.length - 1} steps)`;
    setViewButtons(null);
  }

  // -- full graph (own instance, rebuilt only when filters change) ---------
  function ensureFull() {
    const key = filterKey();
    if (cyFull && key === fullKey) return;
    fullKey = key;
    const keep = NODES.filter((n) => state.types.has(n.type));
    const ids = new Set(keep.map((n) => n.id));
    const els = keep.map((n) => nodeEl(n, "full", { position: { x: n.fx, y: n.fy } }));
    EDGES.forEach((e) => { if (edgeOk(e) && ids.has(e.s) && ids.has(e.t)) els.push(edgeEl(e, "thin")); });
    if (!cyFull) {
      cyFull = cytoscape({
        container: $("cy-full"), elements: els, style: cyStyle(true), layout: { name: "preset", fit: true, padding: 20 },
        minZoom: 0.02, maxZoom: 3.5, wheelSensitivity: 0.3, boxSelectionEnabled: false,
      });
      bindCy(cyFull, true);
    } else {
      cyFull.batch(() => { cyFull.elements().remove(); cyFull.add(els); });
      cyFull.fit(undefined, 20);
    }
  }
  function renderFull() {
    showLayer("full");
    ensureFull();
    cyFull.resize();
    const n = cyFull.nodes().length;
    $("view-title").textContent = `Full graph · ${n} nodes · scroll to zoom, drag to pan, click a node to highlight its links`;
    if (state.selected && cyFull.$id(state.selected).nonempty()) {
      cyFull.fit(undefined, 20);
      highlight(state.selected, true);
    } else {
      clearHighlight();
      cyFull.fit(undefined, 20);
      if (MOTION) {
        const z = cyFull.zoom(), w = cyFull.width() / 2, h = cyFull.height() / 2;
        cyFull.zoom({ level: z * 1.8, renderedPosition: { x: w, y: h } });
        cyFull.animate({ fit: { eles: cyFull.elements(), padding: 20 }, duration: DUR * 1.4, easing: "ease-out-cubic" });
      }
    }
  }

  function render() {
    hideTip();
    if (state.view === "full") renderFull();
    else if (state.view === "3d") render3d();
    else {
      showLayer("main");
      if (state.view === "map") renderMap();
      else { state.view = "focus"; renderFocus(state.selected || "lssbb"); }
    }
    setViewButtons(state.view);
  }
  function setViewButtons(v) {
    document.querySelectorAll(".views button").forEach((b) => b.classList.toggle("on", b.dataset.view === v));
    $("depth-seg").style.visibility = v === "focus" ? "visible" : "hidden";
    $("spin").hidden = v !== "3d";
  }
  function showLayer(name) {
    layer = name;
    [["main", "cy"], ["full", "cy-full"], ["3d", "g3d"]].forEach(([k, id]) => $(id).classList.toggle("on", k === name));
    if (G3) { if (name === "3d") { G3.resumeAnimation(); start3dLabels(); } else { G3.pauseAnimation(); stop3dLabels(); } }
    $("legend").classList.toggle("over3d", name === "3d");
  }
  function resizeAll() {
    if (cy) cy.resize();
    if (cyFull) cyFull.resize();
    if (G3) { const b = $("g3d"); G3.width(b.clientWidth).height(b.clientHeight); }
  }

  function highlight(id, fit) {
    const c = cyFull;
    if (!c) return;
    const node = c.$id(id);
    if (!node.length) return;
    c.batch(() => {
      c.elements().removeClass("hl sel").addClass("faded");
      const hood = node.closedNeighborhood();
      hood.removeClass("faded");
      hood.edges().addClass("hl");
      hood.nodes().addClass("hl");
      node.removeClass("hl").addClass("sel");
    });
    if (fit) c.animate({ fit: { eles: node.closedNeighborhood(), padding: 80 }, duration: MOTION ? 900 : 0, easing: EASE });
  }
  function clearHighlight() {
    if (cyFull) cyFull.batch(() => cyFull.elements().removeClass("faded hl sel"));
  }

  function onNodeTap(id) {
    if (state.view === "full") {
      state.selected = id;
      highlight(id, false);
      showDetail(id);
      syncTree(id);
      history.replaceState(null, "", "#" + id);
      return;
    }
    go(id);
  }
  function onBackgroundTap() {
    if (state.view === "full") clearHighlight();
  }

  // ------------------------------------------------------------------- 3D
  let G3 = null, g3Key = "", g3Sel = null, g3Labels = [], g3Raf = 0, g3Intro = true;
  let g3HlNodes = new Set(), g3HlLinks = new Set(), g3Rotate = true;
  const g3Mouse = { clientX: 0, clientY: 0 };
  const VAL3 = { Root: 90, Domain: 40, Topic: 9, "Case Study": 3.2, Person: 3, "Example Project": 6 };
  function webglOk() {
    try {
      const c = document.createElement("canvas");
      return !!(window.WebGLRenderingContext && (c.getContext("webgl2") || c.getContext("webgl")));
    } catch (e) { return false; }
  }
  function rgba(hex, a) {
    const h = hex.replace("#", "");
    const v = h.length === 3 ? h.split("").map((x) => x + x).join("") : h;
    const n = parseInt(v, 16);
    return `rgba(${(n >> 16) & 255},${(n >> 8) & 255},${n & 255},${a})`;
  }
  const linkEnd = (x) => (typeof x === "object" ? x.id : x);
  function data3d() {
    const nodes = NODES.filter((n) => state.types.has(n.type) && n.x3 !== undefined)
      .map((n) => ({ id: n.id, n: n, x: n.x3, y: n.y3, z: n.z3, fx: n.x3, fy: n.y3, fz: n.z3 }));
    const ids = new Set(nodes.map((x) => x.id));
    const links = EDGES.filter((e) => edgeOk(e) && ids.has(e.s) && ids.has(e.t)).map((e) => ({ source: e.s, target: e.t, e: e }));
    return { nodes: nodes, links: links };
  }
  function g3NodeColor(d) {
    const c = colorOf(d.n);
    if (!g3Sel) return c;
    return g3HlNodes.has(d.id) ? c : rgba(c, 0.08);
  }
  function g3LinkColor(l) {
    const dark = theme() === "dark";
    const base = dark ? "#c8d0e0" : "#3c4250";
    if (g3Sel) return g3HlLinks.has(l) ? rgba(css("--accent"), 0.9) : rgba(base, dark ? 0.025 : 0.035);
    return rgba(base, REL[l.e.r].hierarchical ? (dark ? 0.34 : 0.4) : (dark ? 0.15 : 0.17));
  }
  function ensure3d() {
    if (typeof ForceGraph3D !== "function" || !webglOk()) {
      $("g3d-canvas").innerHTML = `<div class="g3d-msg">The 3D view needs WebGL, which this browser has turned off.<br>Try another browser, or use Map / Focus / Full graph.</div>`;
      return false;
    }
    const box = $("g3d");
    if (!G3) {
      G3 = ForceGraph3D({ controlType: "orbit", rendererConfig: { antialias: true, alpha: true, preserveDrawingBuffer: true } })($("g3d-canvas"))
        .width(box.clientWidth).height(box.clientHeight)
        .backgroundColor(css("--page"))
        .showNavInfo(false)
        .nodeId("id")
        .nodeLabel(() => "")
        .nodeVal((d) => VAL3[d.n.type] || 2.2)
        .nodeRelSize(4)
        .nodeResolution(14)
        .nodeOpacity(0.95)
        .nodeColor(g3NodeColor)
        .linkColor(g3LinkColor)
        .linkOpacity(1)
        .linkWidth((l) => (g3HlLinks.has(l) ? 0.6 : 0))
        .linkDirectionalParticles((l) => (g3HlLinks.has(l) ? 3 : 0))
        .linkDirectionalParticleWidth(2.2)
        .linkDirectionalParticleSpeed(0.0045)
        .linkDirectionalParticleColor(() => css("--accent"))
        .enableNodeDrag(false)
        .warmupTicks(0)
        .cooldownTicks(1)
        .onNodeHover((d) => {
          box.style.cursor = d ? "pointer" : "";
          if (d) showTip({ originalEvent: g3Mouse }, d.n); else hideTip();
        })
        .onNodeClick((d) => {
          state.selected = d.id;
          showDetail(d.id);
          syncTree(d.id);
          history.replaceState(null, "", "#" + d.id);
          select3d(d.id, true);
        })
        .onBackgroundClick(() => clear3d());
      const ctl = G3.controls();
      ctl.autoRotate = g3Rotate && MOTION;
      ctl.autoRotateSpeed = 0.55;
      ctl.enableDamping = true;
      ctl.dampingFactor = 0.08;
      ctl.addEventListener("start", () => setSpin(false));
      box.addEventListener("mousemove", (ev) => {
        g3Mouse.clientX = ev.clientX;
        g3Mouse.clientY = ev.clientY;
        if (tip.style.display === "block") placeTip({ originalEvent: g3Mouse });
      });
    }
    const key = filterKey();
    if (key !== g3Key) {
      g3Key = key;
      g3Sel = null;
      g3HlNodes = new Set();
      g3HlLinks = new Set();
      G3.graphData(data3d());
      build3dLabels();
    }
    return true;
  }
  function g3Refresh() {
    G3.nodeColor(G3.nodeColor()).linkColor(G3.linkColor()).linkWidth(G3.linkWidth())
      .linkDirectionalParticles(G3.linkDirectionalParticles());
  }
  function node3d(id) { return G3 ? G3.graphData().nodes.find((x) => x.id === id) : null; }
  // fly so the selected node AND most of its neighbourhood fill the view:
  // aim between the node and the centroid of its neighbours, and back off
  // far enough to contain 85% of them
  function fly3d(id, ms) {
    const d = node3d(id);
    if (!d) return;
    const hood = G3.graphData().nodes.filter((o) => o !== d && g3HlNodes.has(o.id));
    const tg = { x: d.x, y: d.y, z: d.z };
    if (hood.length > 3) {
      const m = hood.reduce((s, o) => ({ x: s.x + o.x, y: s.y + o.y, z: s.z + o.z }), { x: 0, y: 0, z: 0 });
      tg.x = 0.45 * d.x + 0.55 * m.x / hood.length;
      tg.y = 0.45 * d.y + 0.55 * m.y / hood.length;
      tg.z = 0.45 * d.z + 0.55 * m.z / hood.length;
    }
    const ds = hood.map((o) => Math.hypot(o.x - tg.x, o.y - tg.y, o.z - tg.z)).concat([Math.hypot(d.x - tg.x, d.y - tg.y, d.z - tg.z)]).sort((a, b) => a - b);
    const dist = Math.min(1900, Math.max(240, 2.3 * ds[Math.floor(0.85 * (ds.length - 1))]));
    const cp = G3.camera().position;
    const vx = cp.x - tg.x, vy = cp.y - tg.y, vz = cp.z - tg.z;
    const len = Math.hypot(vx, vy, vz) || 1;
    G3.cameraPosition({ x: tg.x + (vx / len) * dist, y: tg.y + (vy / len) * dist, z: tg.z + (vz / len) * dist }, tg, MOTION ? ms : 0);
  }
  function select3d(id, fly) {
    if (!G3 || !node3d(id)) return;
    g3Sel = id;
    g3HlNodes = new Set([id]);
    g3HlLinks = new Set();
    G3.graphData().links.forEach((l) => {
      const s = linkEnd(l.source), t = linkEnd(l.target);
      if (s === id || t === id) { g3HlLinks.add(l); g3HlNodes.add(s); g3HlNodes.add(t); }
    });
    g3Refresh();
    build3dLabels();
    if (fly) fly3d(id, g3Intro ? 2600 : 1500);
    g3Intro = false;
    $("view-title").textContent = `3D · ${byId.get(id).name} · ${g3HlNodes.size - 1} linked item(s) · click empty space to clear`;
  }
  function clear3d() {
    if (!G3) return;
    g3Sel = null;
    g3HlNodes = new Set();
    g3HlLinks = new Set();
    g3Refresh();
    build3dLabels();
    $("view-title").textContent = "3D graph · drag to orbit · scroll to zoom · right-drag to pan · click a node";
  }
  function render3d() {
    showLayer("3d");
    if (!ensure3d()) { $("view-title").textContent = "3D view unavailable (WebGL is off)"; return; }
    G3.resumeAnimation();
    start3dLabels();
    resizeAll();
    if (g3Intro) {
      G3.cameraPosition({ x: 0, y: 900, z: 4600 }, { x: 0, y: 0, z: 0 }, 0);
      if (!(state.selected && node3d(state.selected))) {
        setTimeout(() => G3.cameraPosition({ x: 0, y: 260, z: 1650 }, { x: 0, y: 0, z: 0 }, MOTION ? 2600 : 0), 60);
        g3Intro = false;
      }
    }
    if (state.selected && node3d(state.selected)) setTimeout(() => select3d(state.selected, true), 60);
    else clear3d();
  }
  function setSpin(on) {
    g3Rotate = on;
    if (G3) G3.controls().autoRotate = on && MOTION;
    $("spin").classList.toggle("on", on);
  }
  function zoom3d(f) {
    const cam = G3.camera(), t = G3.controls().target;
    G3.cameraPosition({ x: t.x + (cam.position.x - t.x) * f, y: t.y + (cam.position.y - t.y) * f, z: t.z + (cam.position.z - t.z) * f },
      { x: t.x, y: t.y, z: t.z }, MOTION ? 350 : 0);
  }

  // floating HTML labels that track their 3D nodes every frame
  function build3dLabels() {
    const lay = $("g3d-labels");
    lay.textContent = "";
    g3Labels = [];
    if (!G3) return;
    G3.graphData().nodes.forEach((d) => {
      const t = d.n.type;
      const kind = t === "Root" || t === "Domain" ? "dom" : t === "Topic" ? "topic" : (g3Sel && g3HlNodes.has(d.id)) ? "hl" : null;
      if (!kind) return;
      const el = document.createElement("div");
      el.className = "l3 l3-" + kind + (d.id === g3Sel ? " l3-sel" : "");
      el.textContent = d.n.name.length > 44 ? d.n.name.slice(0, 43) + "…" : d.n.name;
      lay.appendChild(el);
      g3Labels.push({ d: d, el: el, kind: kind, mt: d.id === g3Sel ? 14 : kind === "dom" ? 16 : 10, w: 0, h: 0 });
    });
  }
  // every frame: project labels to the screen, fade them by distance, then
  // place them in priority order (selected > linked > domains > topics)
  // and hide any label that would overlap one already placed
  function frame3d() {
    g3Raf = requestAnimationFrame(frame3d);
    if (!G3) return;
    const cam = G3.camera(), cp = cam.position;
    const dir = cp.clone();
    cam.getWorldDirection(dir);
    const cand = [];
    for (const L of g3Labels) {
      const d = L.d;
      const dx = d.x - cp.x, dy = d.y - cp.y, dz = d.z - cp.z;
      const depth = dx * dir.x + dy * dir.y + dz * dir.z;
      let o = 0;
      const hl = !!g3Sel && g3HlNodes.has(d.id);
      if (depth > 20) {
        const dist = Math.sqrt(dx * dx + dy * dy + dz * dz);
        if (L.kind === "dom") o = Math.min(1, Math.max(0.35, (3600 - dist) / 1800));
        else if (L.kind === "topic") o = Math.min(1, Math.max(0, (1500 - dist) / 700));
        else o = Math.min(1, Math.max(0.55, (2600 - dist) / 1000));
        if (hl) o = Math.max(o, 0.85);
        else if (g3Sel) o *= 0.18;
      }
      if (o < 0.04) { if (L.el.style.opacity !== "0") L.el.style.opacity = "0"; continue; }
      const s = G3.graph2ScreenCoords(d.x, d.y, d.z);
      L.o = o; L.sx = s.x; L.sy = s.y; L.depth = depth;
      L.pri = d.id === g3Sel ? 0 : hl ? (L.kind === "dom" ? 1 : 2) : L.kind === "dom" ? 3 : 4;
      cand.push(L);
    }
    cand.sort((a, b) => a.pri - b.pri || a.depth - b.depth);
    const placed = [];
    for (const L of cand) {
      if (!L.w) { L.w = L.el.offsetWidth; L.h = L.el.offsetHeight; }
      const x1 = L.sx - L.w / 2 - 3, y1 = L.sy + L.mt - 1, x2 = x1 + L.w + 6, y2 = y1 + L.h + 2;
      let hit = false;
      for (let i = 0; i < placed.length; i++) {
        const r = placed[i];
        if (x1 < r[2] && x2 > r[0] && y1 < r[3] && y2 > r[1]) { hit = true; break; }
      }
      if (hit) { if (L.el.style.opacity !== "0") L.el.style.opacity = "0"; continue; }
      placed.push([x1, y1, x2, y2]);
      L.el.style.opacity = L.o.toFixed(2);
      L.el.style.transform = `translate(${L.sx.toFixed(1)}px, ${L.sy.toFixed(1)}px)`;
    }
  }
  function start3dLabels() { if (!g3Raf) g3Raf = requestAnimationFrame(frame3d); }
  function stop3dLabels() { if (g3Raf) cancelAnimationFrame(g3Raf); g3Raf = 0; }

  // --------------------------------------------------------------- tooltip
  const tip = $("tooltip");
  function placeTip(ev) {
    const oe = ev.originalEvent;
    if (!oe) return;
    const x = oe.clientX + 14, y = oe.clientY + 14;
    tip.style.left = Math.min(x, window.innerWidth - 360) + "px";
    tip.style.top = Math.min(y, window.innerHeight - 140) + "px";
  }
  function showTip(ev, n) {
    if (!n) return;
    const sum = n.summary && n.summary.length > 240 ? n.summary.slice(0, 237) + "…" : n.summary || "";
    tip.innerHTML = `<div class="tt-name">${esc(n.name)}</div><div class="tt-type">${esc(n.type)} · ${esc(DOMAINS[n.domain].name)}</div>${sum ? `<div class="tt-sum">${esc(sum)}</div>` : ""}`;
    tip.style.display = "block";
    placeTip(ev);
  }
  function showEdgeTip(ev) {
    const d = ev.target.data();
    const a = byId.get(d.source), b = byId.get(d.target);
    tip.innerHTML = `<div class="tt-name">${esc(a.name)}</div><div class="tt-type">${esc(REL[d.rel].forward)}</div><div class="tt-name">${esc(b.name)}</div>`;
    tip.style.display = "block";
    placeTip(ev);
  }
  function hideTip() { tip.style.display = "none"; }

  // -------------------------------------------------------------- details
  const detail = $("detail");
  function chain(id) {
    const out = [];
    let cur = byId.get(id), guard = 0;
    while (cur && guard++ < 40) { out.unshift(cur); cur = cur.parent ? byId.get(cur.parent) : null; }
    return out;
  }
  function chip(n, extra) {
    return `<span class="chip link" data-go="${n.id}" title="${esc(n.summary || n.type)}">${shapeIcon(n.type, colorOf(n), 12)}${esc(n.name)}${extra || ""}</span>`;
  }
  function prerequisites(id) {
    const order = [], state2 = new Map();
    (function visit(x) {
      if (state2.get(x)) return;
      state2.set(x, 1);
      (outE.get(x) || []).forEach((e) => { if (e.r === "requires") visit(e.t); });
      order.push(x);
    })(id);
    return order.filter((x) => x !== id);
  }

  function showDetail(id) {
    const n = byId.get(id);
    if (!n) return showWelcome();
    const crumbs = chain(id).slice(0, -1).map((c) => `<a data-go="${c.id}">${esc(c.name)}</a>`).join(" › ");
    const dom = DOMAINS[n.domain];
    const phaseChips = (n.phases || []).filter((p) => p !== n.domain && byId.has(p)).map((p) => chip(byId.get(p))).join("");
    const groups = new Map();
    const add = (label, key, nodeId) => {
      if (!groups.has(label)) groups.set(label, { key: key, ids: new Set() });
      groups.get(label).ids.add(nodeId);
    };
    (outE.get(id) || []).forEach((e) => { if (e.r !== "mentions") add(REL[e.r].forward, REL_KEYS.indexOf(e.r) * 2, e.t); });
    (inE.get(id) || []).forEach((e) => { if (e.r !== "mentions") add(REL[e.r].inverse, REL_KEYS.indexOf(e.r) * 2 + 1, e.s); });
    const relHtml = [...groups.entries()].sort((a, b) => a[1].key - b[1].key).map(([label, g]) => {
      const items = [...g.ids].map((x) => byId.get(x)).sort((a, b) => a.name.localeCompare(b.name));
      return `<div class="rel-group"><div class="rel-label">${esc(label)} (${items.length})</div><div class="chips">${items.map((x) => chip(x)).join("")}</div></div>`;
    }).join("");
    const mentionsIn = (inE.get(id) || []).filter((e) => e.r === "mentions").map((e) => byId.get(e.s));
    const mentionsOut = (outE.get(id) || []).filter((e) => e.r === "mentions").map((e) => byId.get(e.t));
    const mentionHtml = (mentionsIn.length || mentionsOut.length) ? `
      <details class="mentions"><summary>In-text links: mentioned in ${mentionsIn.length} item(s), mentions ${mentionsOut.length}</summary>
        ${mentionsIn.length ? `<div class="rel-group"><div class="rel-label">Mentioned in</div><div class="chips">${mentionsIn.sort((a, b) => a.name.localeCompare(b.name)).map((x) => chip(x)).join("")}</div></div>` : ""}
        ${mentionsOut.length ? `<div class="rel-group"><div class="rel-label">Mentions</div><div class="chips">${mentionsOut.sort((a, b) => a.name.localeCompare(b.name)).map((x) => chip(x)).join("")}</div></div>` : ""}
      </details>` : "";
    const kidsList = kids.get(id) || [];
    detail.innerHTML = `
      <div class="crumbs">${crumbs || "&nbsp;"}</div>
      <h1 class="d-title">${esc(n.name)}</h1>
      <div class="chips">
        <span class="chip">${shapeIcon(n.type, colorOf(n), 12)}${esc(n.type)}</span>
        <span class="chip link" data-go="${n.domain}"><span class="dot" style="background:${colorOf(n)}"></span>${esc(dom.name)}</span>
        ${phaseChips}
      </div>
      ${n.aliases && n.aliases.length ? `<div class="d-meta"><b>Also known as:</b> ${esc(n.aliases.join(" · "))}</div>` : ""}
      ${n.bok ? `<div class="d-meta"><b>Body of Knowledge:</b> ${esc(n.bok)}</div>` : ""}
      ${n.tags && n.tags.length ? `<div class="d-meta"><b>Tags:</b> ${esc(n.tags.join(", "))}</div>` : ""}
      ${n.summary ? `<div class="d-summary">${esc(n.summary)}</div>` : ""}
      <div class="d-actions">
        <button class="btn" data-act="focus">Show neighbourhood</button>
        <button class="btn" data-act="prereq">Learning path</button>
        <button class="btn" data-act="wide">Wide reading view</button>
        ${kidsList.length ? `<span class="chip">${kidsList.length} sub-item${kidsList.length > 1 ? "s" : ""}</span>` : ""}
      </div>
      <div id="lp-slot"></div>
      <div class="content">${n.html || ""}</div>
      ${kidsList.length ? `<div class="rels"><h3>Contents</h3><div class="chips">${kidsList.map((k) => chip(k)).join("")}</div></div>` : ""}
      <div class="rels"><h3>Relationships</h3>${relHtml || '<p class="d-meta">No typed relationships.</p>'}${mentionHtml}</div>`;
    detail.scrollTop = 0;
    replayFade();
  }
  function replayFade() {
    detail.classList.remove("fade-in");
    void detail.offsetWidth;
    detail.classList.add("fade-in");
  }

  function showWelcome() {
    const s = KG.meta.stats;
    const dlist = Object.entries(DOMAINS).sort((a, b) => a[1].order - b[1].order)
      .filter(([id]) => byId.has(id)).map(([id]) => chip(byId.get(id), ` <span style="color:var(--text-muted)">${countDesc(id)}</span>`)).join("");
    detail.innerHTML = `<div class="detail-empty">
      <h2>Lean Six Sigma Black Belt Knowledge Graph</h2>
      <p>${s.nodes} knowledge items · ${s.edges} relationships · about ${Math.round(s.words / 1000)}k words · ${KG.meta.examples} computed worked examples with ${KG.meta.figures} figures.</p>
      <div class="d-actions"><button class="btn primary" data-go="lssbb">Start with the big picture</button><button class="btn" data-go="dmaic">DMAIC roadmap</button></div>
      <h3>Domains</h3><div class="chips">${dlist}</div>
      <h3>How to use</h3>
      <ul>
        <li><b>Search</b> (press <kbd>/</kbd>) for any tool, test, metric, person or case. Abbreviations work (Cpk, GR&amp;R, VSM, SMED, FMEA…).</li>
        <li><b>Map</b> shows the body of knowledge. Click a domain or topic to see its neighbourhood.</li>
        <li><b>Focus</b> shows everything directly linked to the selected item; switch to depth 2 for a wider view.</li>
        <li><b>Full graph</b> shows all items; click any node to highlight its links.</li>
        <li><b>3D</b> lets you fly through the whole graph: drag to orbit, scroll to zoom, right-drag to pan, click a node to fly to it.</li>
        <li><b>Hover</b> any node to light up its links. Keys <kbd>1</kbd>–<kbd>4</kbd> switch views.</li>
        <li><b>Learning path</b> lists the prerequisites of an item in study order.</li>
        <li><b>Path finder</b> (left panel) explains how two ideas connect.</li>
        <li><b>Study</b> opens flashcards built from every definition.</li>
      </ul></div>`;
  }

  detail.addEventListener("click", (ev) => {
    const g = ev.target.closest("[data-go]");
    if (g) { go(g.dataset.go); return; }
    const a = ev.target.closest("[data-act]");
    if (!a || !state.selected) return;
    if (a.dataset.act === "focus") { state.view = "focus"; render(); }
    if (a.dataset.act === "wide") { $("app").classList.toggle("wide-detail"); afterGrid(); }
    if (a.dataset.act === "prereq") {
      const list = prerequisites(state.selected);
      $("lp-slot").innerHTML = `<div class="lp"><b>Learning path for ${esc(byId.get(state.selected).name)}</b>
        ${list.length ? `<ol>${list.map((x) => `<li>${chip(byId.get(x))}</li>`).join("")}<li><b>${esc(byId.get(state.selected).name)}</b></li></ol>` : "<p>No prerequisites recorded - this is a good starting point.</p>"}</div>`;
    }
  });

  // --------------------------------------------------------------- outline
  function buildTree() {
    const root = byId.get("lssbb");
    function li(n, depth) {
      const ch = kids.get(n.id) || [];
      const count = countDesc(n.id);
      const open = depth < 1;
      return `<li class="${ch.length ? (open ? "" : "closed") : ""}" data-li="${n.id}">
        <div class="row" data-id="${n.id}" title="${esc(n.summary || "")}">
          <span class="tw">${ch.length ? (open ? "▾" : "▸") : ""}</span>
          <span class="dot" style="background:${colorOf(n)}"></span><span class="lbl">${esc(n.name)}</span>
          ${count ? `<span class="count">${count}</span>` : ""}</div>
        ${ch.length ? `<ul>${ch.map((c) => li(c, depth + 1)).join("")}</ul>` : ""}</li>`;
    }
    $("tab-outline").innerHTML = root ? `<ul>${li(root, 0)}</ul>` : "";
  }
  $("tab-outline").addEventListener("click", (ev) => {
    const row = ev.target.closest(".row");
    if (!row) return;
    const li = row.parentElement;
    if (ev.target.classList.contains("tw") && li.querySelector("ul")) {
      li.classList.toggle("closed");
      ev.target.textContent = li.classList.contains("closed") ? "▸" : "▾";
      return;
    }
    if (li.querySelector("ul") && li.classList.contains("closed")) {
      li.classList.remove("closed");
      row.querySelector(".tw").textContent = "▾";
    }
    go(row.dataset.id);
  });
  function syncTree(id) {
    document.querySelectorAll(".tree .row.sel").forEach((r) => r.classList.remove("sel"));
    chain(id).forEach((c) => {
      const li = document.querySelector(`.tree li[data-li="${c.id}"]`);
      if (li && c.id !== id && li.classList.contains("closed")) {
        li.classList.remove("closed");
        const tw = li.querySelector(".tw");
        if (tw) tw.textContent = "▾";
      }
    });
    const row = document.querySelector(`.tree .row[data-id="${id}"]`);
    if (row) { row.classList.add("sel"); row.scrollIntoView({ block: "nearest" }); }
  }

  // --------------------------------------------------------------- filters
  function buildFilters() {
    const tCount = {}, rCount = {};
    NODES.forEach((n) => { tCount[n.type] = (tCount[n.type] || 0) + 1; });
    EDGES.forEach((e) => { rCount[e.r] = (rCount[e.r] || 0) + 1; });
    const types = Object.keys(TYPES).filter((t) => tCount[t]);
    const rels = REL_KEYS.filter((r) => rCount[r] && r !== "mentions");
    $("tab-filters").innerHTML = `
      <div class="fgroup"><h4>Node types</h4>
        ${types.map((t) => `<label><input type="checkbox" data-type="${esc(t)}" checked>${shapeIcon(t, css("--text-muted"), 12)} ${esc(t)} <span style="margin-left:auto;color:var(--text-muted)">${tCount[t]}</span></label>`).join("")}
        <div class="small-btns"><button class="btn" data-all="type">All</button><button class="btn" data-none="type">None</button></div></div>
      <div class="fgroup"><h4>Relationship types</h4>
        ${rels.map((r) => `<label><input type="checkbox" data-rel="${r}" checked> ${esc(REL[r].forward)} <span style="margin-left:auto;color:var(--text-muted)">${rCount[r]}</span></label>`).join("")}
        <div class="small-btns"><button class="btn" data-all="rel">All</button><button class="btn" data-none="rel">None</button></div></div>
      <div class="fgroup"><h4>Focus layout</h4>
        <label><input type="radio" name="fl" value="rings" checked> Rings (selected item in the centre)</label>
        <label><input type="radio" name="fl" value="organic"> Organic (force-directed)</label></div>`;
  }
  $("tab-filters").addEventListener("change", (ev) => {
    const t = ev.target;
    if (t.dataset.type) { t.checked ? state.types.add(t.dataset.type) : state.types.delete(t.dataset.type); }
    if (t.dataset.rel) { t.checked ? state.rels.add(t.dataset.rel) : state.rels.delete(t.dataset.rel); }
    if (t.name === "fl") state.focusLayout = t.value;
    state.types.add("Root");
    if (state.view !== "map") render();
  });
  $("tab-filters").addEventListener("click", (ev) => {
    const b = ev.target.closest("button");
    if (!b) return;
    const kind = b.dataset.all || b.dataset.none;
    if (!kind) return;
    const on = !!b.dataset.all;
    document.querySelectorAll(`#tab-filters input[data-${kind}]`).forEach((c) => {
      c.checked = on;
      const key = kind === "type" ? c.dataset.type : c.dataset.rel;
      const set = kind === "type" ? state.types : state.rels;
      on ? set.add(key) : set.delete(key);
    });
    state.types.add("Root");
    if (state.view !== "map") render();
  });

  // ------------------------------------------------------------ path finder
  function buildPathUI() {
    $("node-names").innerHTML = NODES.map((n) => `<option value="${esc(n.name)}">`).join("");
  }
  const byName = new Map();
  NODES.forEach((n) => { const k = n.name.toLowerCase(); if (!byName.has(k)) byName.set(k, n.id); });
  function resolveNode(text) {
    const t = text.trim().toLowerCase();
    if (!t) return null;
    if (byName.has(t)) return byName.get(t);
    if (byId.has(t)) return t;
    const hit = search(text, 1)[0];
    return hit ? hit.id : null;
  }
  $("path-go").addEventListener("click", () => {
    const a = resolveNode($("path-from").value), b = resolveNode($("path-to").value);
    const out = $("path-out");
    if (!a || !b) { out.textContent = "Pick two items (start typing a name)."; return; }
    const useMentions = $("path-mentions").checked;
    const prev = new Map([[a, null]]);
    const q = [a];
    while (q.length && !prev.has(b)) {
      const cur = q.shift();
      for (const e of incident(cur)) {
        if (e.r === "mentions" && !useMentions) continue;
        const other = e.s === cur ? e.t : e.s;
        if (!prev.has(other)) { prev.set(other, { from: cur, e: e }); q.push(other); }
      }
    }
    if (!prev.has(b)) { out.textContent = "No connection found."; return; }
    const path = [], pe = [];
    for (let x = b; x; x = prev.get(x) ? prev.get(x).from : null) { path.unshift(x); if (prev.get(x)) pe.unshift(prev.get(x).e); }
    out.innerHTML = `<ol>${path.map((x, i) => {
      const e = pe[i];
      const relTxt = e ? (e.s === x ? REL[e.r].forward : REL[e.r].inverse) : "";
      return `<li>${chip(byId.get(x))}${e ? `<div class="rel">${esc(relTxt)} ↓</div>` : ""}</li>`;
    }).join("")}</ol>`;
    renderPath(path, pe);
  });
  $("path-out").addEventListener("click", (ev) => { const g = ev.target.closest("[data-go]"); if (g) go(g.dataset.go); });

  // ---------------------------------------------------------------- legend
  function buildLegend() {
    const groupsUsed = new Set(NODES.map((n) => n.group));
    $("legend-body").innerHTML = `<h5>Colour = knowledge area</h5><div class="lg-grid">${Object.entries(GROUPS).filter(([k]) => groupsUsed.has(k)).map(([, g]) =>
      `<div class="lg-item" title="${esc(g.label)}"><span class="dot" style="background:${g[theme()]}"></span>${esc(g.label)}</div>`).join("")}</div>
      <h5>Shape = item type</h5><div style="color:var(--text-muted)">${shapeIcon("Tool", css("--text-secondary"), 12)} ${shapeIcon("Metric", css("--text-secondary"), 12)} ${shapeIcon("Statistical Test", css("--text-secondary"), 12)} … the shape key is in the <b>Filters</b> tab.</div>`;
  }

  // ----------------------------------------------------------------- study
  const KNOWN_KEY = "lssbb-known";
  let known = new Set();
  try { known = new Set(JSON.parse(localStorage.getItem(KNOWN_KEY) || "[]")); } catch (e) { known = new Set(); }
  const saveKnown = () => { try { localStorage.setItem(KNOWN_KEY, JSON.stringify([...known])); } catch (e) { /* private mode */ } };
  let deck = [], cardIdx = 0, revealed = false, reviewed = 0;
  function buildStudyUI() {
    $("study-domain").innerHTML = `<option value="">All domains</option>` + Object.entries(DOMAINS).sort((a, b) => a[1].order - b[1].order).map(([id, d]) => `<option value="${id}">${esc(d.name)}</option>`).join("");
    const types = [...new Set(NODES.map((n) => n.type))].filter((t) => !["Root", "Domain", "Topic"].includes(t)).sort();
    $("study-type").innerHTML = `<option value="">All types</option>` + types.map((t) => `<option>${esc(t)}</option>`).join("");
  }
  function newDeck() {
    const d = $("study-domain").value, t = $("study-type").value, skip = $("study-unknown").checked;
    deck = NODES.filter((n) => n.summary && !["Root", "Domain", "Topic"].includes(n.type) && (!d || n.domain === d) && (!t || n.type === t) && (!skip || !known.has(n.id)));
    for (let i = deck.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [deck[i], deck[j]] = [deck[j], deck[i]]; }
    cardIdx = 0;
    showCard();
  }
  function showCard() {
    revealed = false;
    const card = $("card");
    if (!deck.length) { card.innerHTML = `<div class="c-front">Nothing to study here 🎉</div><div class="c-back">Change the filters or reset your progress.</div>`; updateProgress(); return; }
    const n = deck[cardIdx % deck.length];
    const mode = $("study-mode").value;
    const front = mode === "name" ? esc(n.name) : esc(n.summary);
    card.innerHTML = `<div class="c-type">${esc(n.type)} · ${esc(DOMAINS[n.domain].name)}</div><div class="c-front" style="${mode === "def" ? "font-size:17px;font-weight:500" : ""}">${front}</div><div class="c-back" id="c-back" hidden></div>`;
    updateProgress();
  }
  function reveal() {
    if (!deck.length) return;
    const n = deck[cardIdx % deck.length];
    const back = $("c-back");
    back.hidden = false;
    back.innerHTML = $("study-mode").value === "name" ? esc(n.summary) : `<b>${esc(n.name)}</b>${n.aliases && n.aliases.length ? ` <span style="color:var(--text-muted)">(${esc(n.aliases.join(", "))})</span>` : ""}`;
    revealed = true;
  }
  function nextCard(knewIt) {
    if (!deck.length) return;
    const n = deck[cardIdx % deck.length];
    reviewed++;
    if (knewIt) { known.add(n.id); saveKnown(); deck.splice(cardIdx % deck.length, 1); }
    else { cardIdx++; }
    showCard();
  }
  function updateProgress() {
    $("study-progress").textContent = `${deck.length} card(s) in deck · ${known.size} known overall · ${reviewed} reviewed this session`;
  }
  $("study-btn").addEventListener("click", () => { $("study-modal").classList.add("open"); newDeck(); });
  $("study-close").addEventListener("click", () => $("study-modal").classList.remove("open"));
  $("study-modal").addEventListener("click", (ev) => { if (ev.target.id === "study-modal") $("study-modal").classList.remove("open"); });
  ["study-domain", "study-type", "study-mode", "study-unknown"].forEach((id) => $(id).addEventListener("change", newDeck));
  $("card-reveal").addEventListener("click", reveal);
  $("card-known").addEventListener("click", () => nextCard(true));
  $("card-again").addEventListener("click", () => nextCard(false));
  $("card-reset").addEventListener("click", () => { known = new Set(); saveKnown(); newDeck(); });
  $("card-open").addEventListener("click", () => { if (deck.length) { $("study-modal").classList.remove("open"); go(deck[cardIdx % deck.length].id); } });

  // -------------------------------------------------------------- routing
  function go(id) {
    if (!byId.has(id)) return;
    results.classList.remove("open");
    if (location.hash.slice(1) === id) select(id, true);
    else location.hash = id;
  }
  function select(id, forceFocus) {
    state.selected = id;
    showDetail(id);
    syncTree(id);
    if (!forceFocus && state.view === "full") { highlight(id, true); return; }
    if (!forceFocus && state.view === "3d") { if (G3) select3d(id, true); return; }
    state.view = "focus";
    render();
  }
  window.addEventListener("hashchange", () => {
    const id = decodeURIComponent(location.hash.slice(1));
    if (byId.has(id)) select(id, false);
  });

  // ------------------------------------------------------------- controls
  document.querySelectorAll(".views button").forEach((b) => b.addEventListener("click", () => {
    state.view = b.dataset.view;
    if (state.view === "focus" && !state.selected) state.selected = "lssbb";
    render();
  }));
  $("depth-seg").addEventListener("click", (ev) => {
    const b = ev.target.closest("button");
    if (!b) return;
    state.depth = +b.dataset.depth;
    [...$("depth-seg").children].forEach((x) => x.classList.toggle("on", x === b));
    if (state.view === "focus") render();
  });
  $("mention-seg").addEventListener("click", (ev) => {
    const b = ev.target.closest("button");
    if (!b) return;
    state.mentions = b.dataset.m === "1";
    [...$("mention-seg").children].forEach((x) => x.classList.toggle("on", x === b));
    if (state.view !== "map") render();
  });
  document.querySelectorAll(".tabs button").forEach((b) => b.addEventListener("click", () => {
    document.querySelectorAll(".tabs button").forEach((x) => x.classList.toggle("on", x === b));
    ["outline", "filters", "path"].forEach((t) => { $("tab-" + t).hidden = t !== b.dataset.tab; });
  }));
  // panel collapse / wide reading view animate the grid; keep canvases sized
  $("app").addEventListener("transitionend", (ev) => { if (ev.target === $("app")) resizeAll(); });
  const afterGrid = () => { resizeAll(); setTimeout(resizeAll, 420); };
  $("left-toggle").addEventListener("click", () => { $("app").classList.toggle("collapsed-left"); afterGrid(); });
  $("theme-toggle").addEventListener("click", () => {
    const next = theme() === "dark" ? "light" : "dark";
    document.documentElement.setAttribute("data-theme", next);
    try { localStorage.setItem("lssbb-theme", next); } catch (e) { /* ignore */ }
    applyTheme();
  });
  function applyTheme() {
    [[cy, false], [cyFull, true]].forEach(([c, big]) => {
      if (!c) return;
      c.batch(() => c.nodes().forEach((x) => { const n = byId.get(x.id()); if (n) x.data("color", colorOf(n)); }));
      c.style(cyStyle(big));
    });
    if (G3) { G3.backgroundColor(css("--page")); g3Refresh(); }
    buildLegend();
    buildTree();
    if (state.selected) { showDetail(state.selected); syncTree(state.selected); } else showWelcome();
  }
  function zoomBy(f) {
    if (layer === "3d") { if (G3) zoom3d(1 / f); return; }
    const c = activeCy();
    if (!c) return;
    c.animate({ zoom: { level: Math.min(c.maxZoom(), Math.max(c.minZoom(), c.zoom() * f)), renderedPosition: { x: c.width() / 2, y: c.height() / 2 } } },
      { duration: MOTION ? 260 : 0, easing: "ease-out-cubic" });
  }
  $("zoom-in").addEventListener("click", () => zoomBy(1.35));
  $("zoom-out").addEventListener("click", () => zoomBy(1 / 1.35));
  $("zoom-fit").addEventListener("click", () => {
    if (layer === "3d") { if (G3) G3.zoomToFit(MOTION ? 900 : 0, 30); return; }
    const c = activeCy();
    if (c) c.animate({ fit: { eles: c.elements().not(".leaving"), padding: 30 } }, { duration: MOTION ? 500 : 0, easing: EASE });
  });
  $("spin").addEventListener("click", () => setSpin(!g3Rotate));
  $("png").addEventListener("click", () => {
    let uri = null;
    if (layer === "3d") { if (G3) uri = G3.renderer().domElement.toDataURL("image/png"); }
    else { const c = activeCy(); if (c) uri = c.png({ full: true, scale: 2, bg: css("--page") }); }
    if (!uri) return;
    const a = document.createElement("a");
    a.href = uri;
    a.download = layer === "3d" ? "lssbb-graph-3d.png" : "lssbb-graph.png";
    a.click();
  });
  document.addEventListener("keydown", (ev) => {
    const modal = $("study-modal").classList.contains("open");
    if (modal) {
      if (ev.key === "Escape") $("study-modal").classList.remove("open");
      else if (ev.key === " ") { ev.preventDefault(); revealed ? nextCard(false) : reveal(); }
      else if (ev.key === "k") nextCard(true);
      else if (ev.key === "a") nextCard(false);
      return;
    }
    const typing = /INPUT|SELECT|TEXTAREA/.test(document.activeElement.tagName);
    if (ev.key === "/" && document.activeElement !== input && !typing) {
      ev.preventDefault();
      input.focus();
      input.select();
      return;
    }
    if (typing || ev.ctrlKey || ev.metaKey || ev.altKey) return;
    const views = { "1": "map", "2": "focus", "3": "full", "4": "3d" };
    if (views[ev.key]) {
      state.view = views[ev.key];
      if (state.view === "focus" && !state.selected) state.selected = "lssbb";
      render();
    } else if (ev.key === "Escape") {
      if (state.view === "full") clearHighlight();
      if (state.view === "3d") clear3d();
    }
  });
  let resizeTimer = 0;
  window.addEventListener("resize", () => { clearTimeout(resizeTimer); resizeTimer = setTimeout(resizeAll, 80); });

  // ----------------------------------------------------------------- boot
  // read-only handle for the browser console and automated tests
  window.LSSBB = { state: state, get cy() { return cy; }, get cyFull() { return cyFull; }, get g3() { return G3; }, get layer() { return layer; } };
  $("brand-sub").textContent = `Knowledge Graph · ${KG.meta.stats.nodes} items · ${KG.meta.stats.edges} links`;
  buildTree();
  buildFilters();
  buildPathUI();
  buildLegend();
  buildStudyUI();
  // Optional URL parameters: ?view=map|focus|full|3d&theme=light|dark  (+ #node_id)
  const params = new URLSearchParams(location.search);
  if (params.get("theme") === "light" || params.get("theme") === "dark") {
    document.documentElement.setAttribute("data-theme", params.get("theme"));
    buildLegend();
    buildTree();
  }
  const start = decodeURIComponent(location.hash.slice(1));
  const wantView = params.get("view");
  if (wantView === "full" || wantView === "3d") {
    state.view = wantView;
    if (byId.has(start)) { state.selected = start; showDetail(start); syncTree(start); } else showWelcome();
    render();
  } else if (byId.has(start)) select(start, false);
  else { showWelcome(); render(); }
})();
