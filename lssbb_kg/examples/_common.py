"""Shared helpers for computed examples: chart style, SVG export, Markdown tables."""
from __future__ import annotations

import io
import re

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

from . import Figure  # noqa: E402

# Validated reference palette (light mode) - categorical slots in fixed order.
SERIES = ["#2a78d6", "#eb6834", "#1baf7a", "#eda100", "#e87ba4", "#008300", "#6250d6", "#e34948"]
BLUE, ORANGE, AQUA, YELLOW, MAGENTA, GREEN, VIOLET, RED = SERIES
SURFACE = "#fcfcfb"
INK = "#0b0b0b"
INK_2 = "#52514e"
MUTED = "#898781"
GRID = "#e1e0d9"
AXIS = "#c3c2b7"
# Status colours (reserved for good / warning / critical meaning only).
GOOD = "#0ca30c"
WARNING = "#fab219"
CRITICAL = "#d03b3b"
LIMIT = "#52514e"  # control / spec limit lines use ink, not a series colour

FONT_STACK = "system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif"

plt.rcParams.update(
    {
        "figure.facecolor": SURFACE,
        "axes.facecolor": SURFACE,
        "savefig.facecolor": SURFACE,
        "axes.edgecolor": AXIS,
        "axes.linewidth": 0.8,
        "axes.labelcolor": INK_2,
        "axes.titlecolor": INK,
        "axes.titlesize": 11,
        "axes.titleweight": "bold",
        "axes.titlelocation": "left",
        "axes.labelsize": 9.5,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.grid": True,
        "axes.axisbelow": True,
        "grid.color": GRID,
        "grid.linewidth": 0.6,
        "grid.linestyle": "-",
        "xtick.color": MUTED,
        "ytick.color": MUTED,
        "xtick.labelcolor": INK_2,
        "ytick.labelcolor": INK_2,
        "xtick.labelsize": 8.5,
        "ytick.labelsize": 8.5,
        "legend.frameon": False,
        "legend.fontsize": 8.5,
        "lines.linewidth": 1.6,
        "lines.markersize": 5.5,
        "font.size": 9.5,
        "svg.fonttype": "none",
        "axes.prop_cycle": matplotlib.cycler(color=SERIES),
    }
)

_FONT_RE = re.compile(r"font-family:\s*'?[^;\"']+'?")
_FONT_SHORTHAND_RE = re.compile(r"font:\s*([0-9.]+(?:px|pt)?\s+)?([0-9.]+px)\s+'[^']*'")


def new_fig(w: float = 6.4, h: float = 3.4, nrows: int = 1, ncols: int = 1, **kw):
    """Create a figure in the house style. Argument order follows matplotlib: nrows, ncols."""
    fig, ax = plt.subplots(nrows, ncols, figsize=(w, h), **kw)
    return fig, ax


def to_svg(fig, caption: str = "") -> Figure:
    """Serialize a matplotlib figure to a responsive inline SVG."""
    buf = io.StringIO()
    fig.tight_layout()
    fig.savefig(buf, format="svg", bbox_inches="tight", pad_inches=0.08)
    plt.close(fig)
    svg = buf.getvalue()
    svg = svg[svg.find("<svg"):]
    svg = re.sub(r"<metadata>.*?</metadata>", "", svg, flags=re.S)
    # text is real text: render it in the UI sans stack instead of DejaVu
    svg = _FONT_SHORTHAND_RE.sub(lambda m: f"font: {m.group(1) or ''}{m.group(2)} {FONT_STACK}", svg)
    svg = _FONT_RE.sub(f"font-family: {FONT_STACK}", svg)
    svg = re.sub(r'(<svg[^>]*?)\swidth="[^"]*"', r"\1", svg, count=1)
    svg = re.sub(r'(<svg[^>]*?)\sheight="[^"]*"', r'\1 class="kg-svg"', svg, count=1)
    return Figure(svg=svg, caption=caption)


def md_table(headers: list[str], rows: list[list], align: str | None = None) -> str:
    """Markdown table. `align` is a string like 'lrr' (left/right/center)."""
    align = align or ("l" + "r" * (len(headers) - 1))
    marks = {"l": ":---", "r": "---:", "c": ":---:"}
    lines = ["| " + " | ".join(str(h) for h in headers) + " |",
             "| " + " | ".join(marks[a] for a in align) + " |"]
    for row in rows:
        lines.append("| " + " | ".join(str(c) for c in row) + " |")
    return "\n".join(lines) + "\n"


def f(x, d: int = 3) -> str:
    """Format a number with `d` decimals, thousands separators, and a real minus sign."""
    if x is None:
        return "-"
    if isinstance(x, (int, np.integer)):
        s = f"{int(x):,}"
    else:
        x = float(x)
        if np.isnan(x):
            return "-"
        if abs(x) < 0.5 * 10 ** (-d):
            x = 0.0
        s = f"{x:,.{d}f}"
    return s.replace("-", "−")


def p_fmt(p: float) -> str:
    if p < 0.0001:
        return "< 0.0001"
    return f"{p:.4f}"


def verdict(p: float, alpha: float = 0.05, h0: str = "H₀") -> str:
    if p < alpha:
        return f"p = {p_fmt(p)} < α = {alpha} → **reject {h0}** (statistically significant)."
    return f"p = {p_fmt(p)} ≥ α = {alpha} → **fail to reject {h0}** (not statistically significant)."


def data_block(values, per_line: int = 10, d: int | None = None) -> str:
    vals = list(values)
    fmt = (lambda v: f"{v:.{d}f}") if d is not None else (lambda v: f"{v:g}")
    lines = []
    for i in range(0, len(vals), per_line):
        lines.append("  ".join(fmt(v) for v in vals[i:i + per_line]))
    return "```text\n" + "\n".join(lines) + "\n```\n"


def label_end(ax, x, y, text, color=INK_2, dx=4, **kw):
    """Direct label. x=None places it just outside the right edge of the axes (for limit lines)."""
    if x is None:
        import matplotlib.transforms as mtransforms
        trans = mtransforms.blended_transform_factory(ax.transAxes, ax.transData)
        ax.text(1.01, y, text, transform=trans, va="center", ha="left", fontsize=8.2, color=color, clip_on=False, **kw)
        return
    ax.annotate(text, (x, y), xytext=(dx, 0), textcoords="offset points", va="center", fontsize=8.5, color=color, **kw)


# --------------------------------------------------------------------------
# Control-chart helpers
# --------------------------------------------------------------------------
D2 = {2: 1.128, 3: 1.693, 4: 2.059, 5: 2.326, 6: 2.534, 7: 2.704, 8: 2.847, 9: 2.970, 10: 3.078}
D3_ = {2: 0.853, 3: 0.888, 4: 0.880, 5: 0.864, 6: 0.848, 7: 0.833, 8: 0.820, 9: 0.808, 10: 0.797}


def c4(n: int) -> float:
    from math import gamma, sqrt
    return sqrt(2.0 / (n - 1)) * gamma(n / 2) / gamma((n - 1) / 2)


def xbar_r_constants(n: int) -> dict:
    d2, d3 = D2[n], D3_[n]
    return {"A2": 3 / (d2 * np.sqrt(n)), "D3": max(0.0, 1 - 3 * d3 / d2), "D4": 1 + 3 * d3 / d2, "d2": d2}


def spc_signals(y, cl, sigma) -> dict:
    """Western Electric / Nelson style tests on a plotted statistic.
    sigma may be a scalar or an array (varying limits). Returns {rule: [indices]}."""
    y = np.asarray(y, float)
    z = (y - np.asarray(cl, float)) / np.asarray(sigma, float)
    n = len(y)
    out = {"1 point beyond 3σ": [], "9 in a row on one side": [], "6 in a row trending": [],
           "2 of 3 beyond 2σ": [], "4 of 5 beyond 1σ": []}
    for i in range(n):
        if abs(z[i]) > 3:
            out["1 point beyond 3σ"].append(i)
        if i >= 8 and (all(z[i - 8:i + 1] > 0) or all(z[i - 8:i + 1] < 0)):
            out["9 in a row on one side"].append(i)
        if i >= 5:
            d = np.diff(y[i - 5:i + 1])
            if all(d > 0) or all(d < 0):
                out["6 in a row trending"].append(i)
        if i >= 2:
            w = z[i - 2:i + 1]
            if (sum(w > 2) >= 2 and z[i] > 2) or (sum(w < -2) >= 2 and z[i] < -2):
                out["2 of 3 beyond 2σ"].append(i)
        if i >= 4:
            w = z[i - 4:i + 1]
            if (sum(w > 1) >= 4 and z[i] > 1) or (sum(w < -1) >= 4 and z[i] < -1):
                out["4 of 5 beyond 1σ"].append(i)
    return {k: v for k, v in out.items() if v}


def control_plot(ax, y, cl, ucl, lcl, x=None, title="", ylabel="", flagged=None, show_lcl=True,
                 phase_at=None, fmt="{:.3f}"):
    """Draw a control chart in the house style. ucl/lcl may be arrays (stepped limits)."""
    y = np.asarray(y, float)
    x = np.arange(1, len(y) + 1) if x is None else np.asarray(x)
    ax.plot(x, y, color=BLUE, lw=1.4, marker="o", ms=4.2, zorder=3)
    lim_kw = dict(color=LIMIT, lw=1.0, ls=(0, (4, 3)))
    if np.ndim(ucl) == 0:
        ax.axhline(ucl, **lim_kw)
        label_end(ax, None, ucl, "UCL " + fmt.format(ucl))
        if show_lcl and lcl is not None and np.ndim(lcl) == 0:
            ax.axhline(lcl, **lim_kw)
            label_end(ax, None, lcl, "LCL " + fmt.format(lcl))
    else:
        ax.step(x, ucl, where="mid", **lim_kw)
        if show_lcl and lcl is not None:
            ax.step(x, lcl, where="mid", **lim_kw)
        label_end(ax, None, np.asarray(ucl)[-1], "UCL")
    if np.ndim(cl) == 0:
        ax.axhline(cl, color=INK_2, lw=1.0)
        label_end(ax, None, cl, "CL " + fmt.format(cl))
    else:
        ax.plot(x, cl, color=INK_2, lw=1.0)
    if flagged:
        idx = sorted(set(flagged))
        ax.scatter(x[idx], y[idx], s=70, facecolor="none", edgecolor=CRITICAL, lw=1.8, zorder=4,
                   label="Signal (special cause)")
        ax.legend(loc="upper left")
    if phase_at is not None:
        ax.axvline(phase_at, color=MUTED, lw=1.0)
    ax.set_title(title)
    ax.set_ylabel(ylabel)
    ax.margins(x=0.02)
    ax.set_xlim(x[0] - 0.8, x[-1] + 0.8)


def signals_md(sig: dict, offset: int = 1) -> str:
    if not sig:
        return "No out-of-control signals: the process appears **stable** (common-cause variation only)."
    lines = ["Out-of-control signals found:"]
    for rule, idx in sig.items():
        lines.append(f"- **{rule}** at point(s) {', '.join(str(i + offset) for i in idx)}")
    return "\n".join(lines)


def p_eq(p: float) -> str:
    """'p = 0.0123' or 'p < 0.0001'."""
    return "p < 0.0001" if p < 0.0001 else f"p = {p:.4f}"
