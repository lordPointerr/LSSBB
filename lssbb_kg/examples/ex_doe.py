"""Computed examples: designed experiments, response surfaces and Monte Carlo simulation."""
from __future__ import annotations

import itertools

import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
from matplotlib.colors import LinearSegmentedColormap
from scipy import stats
from statsmodels.stats.anova import anova_lm

from . import ExampleResult, example
from ._common import (
    AQUA, AXIS, BLUE, CRITICAL, INK_2, LIMIT, MUTED, ORANGE, SURFACE, f, label_end, md_table, new_fig, p_eq,
    p_fmt, to_svg,
)

BLUE_RAMP = LinearSegmentedColormap.from_list("blue_ramp", ["#cde2fb", "#86b6ef", "#3987e5", "#1c5cab", "#104281"])


# ------------------------------------------------------------- 2^3 factorial
@example("doe_2k_full", "2³ full factorial with replication: injection-molded part strength")
def doe_2k_full() -> ExampleResult:
    rng = np.random.default_rng(1935)
    runs = list(itertools.product([-1, 1], repeat=3))
    rows = []
    for rep in range(2):
        for (c, b, a) in runs:
            y = 50 + 4.0 * a + 2.5 * b + 0.3 * c + 1.8 * a * b + 0.2 * a * c + rng.normal(0, 1.0)
            rows.append((a, b, c, rep + 1, round(y, 2)))
    df = pd.DataFrame(rows, columns=["A", "B", "C", "rep", "y"]).sort_values(["rep", "C", "B", "A"]).reset_index(drop=True)
    full = smf.ols("y ~ A * B * C", df).fit()
    terms = ["A", "B", "C", "A:B", "A:C", "B:C", "A:B:C"]
    eff_rows = []
    tcrit = stats.t.ppf(0.975, full.df_resid)
    for tm in terms:
        coef = full.params[tm]
        eff_rows.append([tm.replace(":", ""), f(2 * coef, 3), f(coef, 3), f(full.bse[tm], 3), f(full.tvalues[tm], 2), p_fmt(full.pvalues[tm]), "**yes**" if full.pvalues[tm] < 0.05 else ""])
    red = smf.ols("y ~ A + B + A:B", df).fit()
    b0, bA, bB, bAB = red.params["Intercept"], red.params["A"], red.params["B"], red.params["A:B"]
    tc, ts, pc, ps = 235.0, 15.0, 100.0, 20.0
    k0 = b0 - bA * tc / ts - bB * pc / ps + bAB * tc * pc / (ts * ps)
    kT = bA / ts - bAB * pc / (ts * ps)
    kP = bB / ps - bAB * tc / (ts * ps)
    kTP = bAB / (ts * ps)
    best = b0 + bA + bB + bAB
    design = df[df.rep == 1][["A", "B", "C", "y"]].copy()
    design["y rep 2"] = df[df.rep == 2]["y"].values
    res = ExampleResult("2³ full factorial with replication: injection-molded part strength")
    res.md("Factors and levels: **A** = barrel temperature (220 / 250 °C), **B** = injection pressure (80 / 120 bar), **C** = hold time (5 / 10 s). Response: tensile strength (MPa). 8 runs × 2 replicates = 16 runs in random order (illustrative data, seed 1935).")
    res.md("Design matrix (coded units, standard order) and responses:")
    res.md(md_table(["A", "B", "C", "y (rep 1)", "y (rep 2)"], [[f(int(r.A)), f(int(r.B)), f(int(r.C)), f(r.y, 2), f(r["y rep 2"], 2)] for _, r in design.iterrows()], "rrrrr"))
    res.md(f"Effect = 2 × coefficient (coded). The standard error comes from the {int(full.df_resid)} df of replication; t-critical = {f(tcrit, 3)}:")
    res.md(md_table(["Term", "Effect", "Coefficient", "SE coef", "t", "p", "Significant"], eff_rows, "lrrrrrl"))
    res.md(
        f"**Reduced model** (A, B, AB; hierarchy respected): R² = {f(red.rsquared, 3)}, adjusted R² = {f(red.rsquared_adj, 3)}.\n\n"
        f"- Coded: **ŷ = {f(b0, 2)} + {f(bA, 2)}·A + {f(bB, 2)}·B + {f(bAB, 2)}·A·B**\n"
        f"- Uncoded: **ŷ = {f(k0, 2)} + ({f(kT, 4)})·Temp + ({f(kP, 4)})·Press + {f(kTP, 6)}·Temp·Press**\n\n"
        f"**Interpretation:** temperature has the largest effect, and the **positive AB interaction** means pressure helps much more at high temperature. Hold time (C) does not matter in this range, so use the shorter, cheaper 5 s. "
        f"Best setting: A = 250 °C, B = 120 bar, predicted strength ≈ **{f(best, 1)} MPa**. Next steps: confirmation runs, and centre points to check for curvature."
    )
    fig, (ax1, ax2) = new_fig(7.6, 3.1, 1, 2)
    tv = np.array([abs(full.tvalues[t]) for t in terms])
    order = np.argsort(tv)
    ax1.barh([terms[i].replace(":", "") for i in order], tv[order], color=[BLUE if tv[i] > tcrit else AXIS for i in order], height=0.6)
    ax1.axvline(tcrit, color=LIMIT, lw=1.0, ls=(0, (4, 3)))
    ax1.text(tcrit, len(terms) - 0.45, f" t-crit = {tcrit:.2f}", fontsize=8, color=INK_2)
    ax1.set_xlabel("|standardized effect| (t)")
    ax1.set_title("Pareto of standardized effects")
    cell = df.groupby(["A", "B"]).y.mean().unstack()
    for bval, col, lab in ((-1, BLUE, "Pressure 80 bar"), (1, ORANGE, "Pressure 120 bar")):
        ax2.plot([220, 250], cell[bval].values, marker="o", lw=1.8, color=col, label=lab)
    ax2.set_xticks([220, 250])
    ax2.set_xlabel("Barrel temperature (°C)")
    ax2.set_ylabel("Mean strength (MPa)")
    ax2.set_title("A × B interaction plot")
    ax2.legend(fontsize=8)
    res.fig(to_svg(fig))
    return res


# ------------------------------------------------------- fractional factorial
@example("doe_fractional", "2⁵⁻¹ fractional factorial (Resolution V) screening with Lenth's method")
def doe_fractional() -> ExampleResult:
    rng = np.random.default_rng(1959)
    base = np.array(list(itertools.product([-1, 1], repeat=4)))[:, ::-1]
    A, B, C, D = base.T
    E = A * B * C * D
    X = {"A": A, "B": B, "C": C, "D": D, "E": E}
    y = 60 + 1.5 * A + 1.0 * C + 0.75 * A * C - 1.1 * E + 0.15 * B + rng.normal(0, 0.45, 16)
    names = ["A", "B", "C", "D", "E"] + ["".join(p) for p in itertools.combinations("ABCDE", 2)]
    effects = {}
    for nm in names:
        col = np.prod([X[ch] for ch in nm], axis=0)
        effects[nm] = (col * y).sum() / 8
    absvals = np.array([abs(v) for v in effects.values()])
    s0 = 1.5 * np.median(absvals)
    pse = 1.5 * np.median(absvals[absvals < 2.5 * s0])
    m = len(names)
    me = stats.t.ppf(0.975, m / 3) * pse
    sme = stats.t.ppf((1 + 0.95 ** (1 / m)) / 2, m / 3) * pse
    active = [k for k, v in effects.items() if abs(v) > me]
    clear = [k for k, v in effects.items() if abs(v) > sme]
    border = [k for k, v in effects.items() if me < abs(v) <= sme]
    full_word = set("ABCDE")
    alias = lambda nm: "".join(sorted(full_word - set(nm)))
    rows = [[k, f(v, 3), alias(k), "**clearly active** (> SME)" if abs(v) > sme else ("borderline (ME–SME)" if abs(v) > me else "")] for k, v in sorted(effects.items(), key=lambda kv: -abs(kv[1]))]
    res = ExampleResult("2⁵⁻¹ fractional factorial (Resolution V) screening with Lenth's method")
    res.md("Five factors screened in **16 runs** instead of 32. The design is a full 2⁴ in A, B, C, D, with generator **E = ABCD**, so the defining relation is **I = ABCDE** (Resolution V). Unreplicated; illustrative data, seed 1959.")
    res.md("Effects (sorted by size) and their aliases. In Resolution V, each main effect is aliased with a 4-factor interaction and each 2FI with a 3FI, all assumed negligible:")
    res.md(md_table(["Effect", "Estimate", "Aliased with", "Lenth"], rows, "lrll"))
    res.md(
        f"**Lenth's method:** s₀ = 1.5 × median|effect| = {f(s0, 3)}; PSE = {f(pse, 3)}; margin of error ME = t(0.975, {m / 3:.0f}) × PSE = **{f(me, 3)}**; simultaneous ME (SME) = {f(sme, 3)}.\n\n"
        f"**Clearly active (beyond SME):** {', '.join(clear)}. "
        + (f"**Borderline (between ME and SME):** {', '.join(border)}. Treat it as a hypothesis to confirm, because with 15 effects tested some fall past the individual ME by chance. " if border else "")
        + "A, C and E are the vital few, and the **AC interaction** is real (heredity: both parents are active). B and D can be set for cost and convenience. "
        "Next step: a follow-up design in A, C and E with centre points (or an RSM if curvature appears)."
    )
    fig, ax = new_fig(6.4, 3.3)
    srt = sorted(effects.items(), key=lambda kv: abs(kv[1]))
    q = stats.norm.ppf(0.5 + 0.5 * (np.arange(1, m + 1) - 0.5) / m)
    vals = np.array([abs(v) for _, v in srt])
    ax.scatter(vals, q, color=[BLUE if v > me else MUTED for v in vals], s=28, zorder=3)
    for (nm, v), qq in zip(srt, q):
        if abs(v) > me:
            ax.annotate(nm, (abs(v), qq), xytext=(5, -3), textcoords="offset points", fontsize=9, color=INK_2)
    slope = np.median(q[:8] / np.maximum(vals[:8], 1e-9))
    xx = np.linspace(0, vals.max() * 1.05, 10)
    ax.plot(xx, slope * xx, color=AXIS, lw=1)
    ax.axvline(me, color=LIMIT, lw=1.0, ls=(0, (4, 3)))
    ax.text(me, 0.05, f" ME = {me:.2f}", fontsize=8, color=INK_2)
    ax.set_xlabel("|Effect|")
    ax.set_ylabel("Half-normal quantile")
    ax.set_title("Half-normal plot: effects off the line are active")
    res.fig(to_svg(fig))
    return res


# ---------------------------------------------------------------- RSM / CCD
@example("rsm_ccd", "Response surface: rotatable central composite design for reaction yield")
def rsm_ccd() -> ExampleResult:
    rng = np.random.default_rng(1951)
    a = np.sqrt(2)
    pts = [(-1, -1), (1, -1), (-1, 1), (1, 1), (-a, 0), (a, 0), (0, -a), (0, a)] + [(0, 0)] * 5
    rows = []
    for x1, x2 in pts:
        y = 80 + 2.0 * x1 + 1.5 * x2 - 2.5 * x1 ** 2 - 1.8 * x2 ** 2 - 1.0 * x1 * x2 + rng.normal(0, 0.5)
        rows.append((x1, x2, round(y, 2)))
    df = pd.DataFrame(rows, columns=["x1", "x2", "y"])
    fit = smf.ols("y ~ x1 + x2 + I(x1**2) + I(x2**2) + x1:x2", df).fit()
    b = fit.params
    bvec = np.array([b["x1"], b["x2"]])
    Bm = np.array([[b["I(x1 ** 2)"], b["x1:x2"] / 2], [b["x1:x2"] / 2, b["I(x2 ** 2)"]]])
    xs = -0.5 * np.linalg.solve(Bm, bvec)
    ys = b["Intercept"] + 0.5 * xs @ bvec
    eig = np.linalg.eigvalsh(Bm)
    T = 160 + 10 * xs[0]
    tm = 40 + 10 * xs[1]
    coef_rows = [[k.replace("I(", "").replace(" ** 2)", "²").replace(":", "·"), f(v, 3), f(fit.bse[k], 3), p_fmt(fit.pvalues[k])] for k, v in b.items()]
    res = ExampleResult("Response surface: rotatable central composite design for reaction yield")
    res.md("Factors: x₁ = temperature, coded (T − 160)/10 °C; x₂ = time, coded (t − 40)/10 min. Rotatable CCD: 4 factorial + 4 axial (α = √2 ≈ 1.414) + 5 centre points = **13 runs** (illustrative data, seed 1951).")
    res.md(md_table(["Run", "x₁", "x₂", "Yield %"], [[i + 1, f(r.x1, 3), f(r.x2, 3), f(r.y, 2)] for i, r in df.iterrows()], "rrrr"))
    res.md("**Fitted second-order model:**")
    res.md(md_table(["Term", "Coefficient", "SE", "p"], coef_rows, "lrrr"))
    res.md(
        f"R² = {f(fit.rsquared, 3)}, adjusted R² = {f(fit.rsquared_adj, 3)}, lack-of-fit judged by the centre-point replicates.\n\n"
        f"**Stationary point:** x* = −½·B⁻¹·b = ({f(xs[0], 3)}, {f(xs[1], 3)}) coded, that is **T ≈ {f(T, 1)} °C, t ≈ {f(tm, 1)} min**, with predicted yield **{f(ys, 2)}%**. "
        f"The eigenvalues of B are {f(eig[0], 3)} and {f(eig[1], 3)}. Both are negative, so this is a **maximum** (not a saddle). Confirm with 3–5 runs at these settings."
    )
    fig, ax = new_fig(5.6, 4.0)
    g1, g2 = np.meshgrid(np.linspace(-1.6, 1.6, 120), np.linspace(-1.6, 1.6, 120))
    pred = fit.predict(pd.DataFrame({"x1": g1.ravel(), "x2": g2.ravel()})).values.reshape(g1.shape)
    cs = ax.contourf(g1, g2, pred, levels=12, cmap=BLUE_RAMP)
    cl = ax.contour(g1, g2, pred, levels=12, colors=SURFACE, linewidths=0.6)
    ax.clabel(cl, fmt="%.0f", fontsize=7, colors=INK_2)
    ax.scatter(df.x1, df.x2, color=ORANGE, edgecolor=SURFACE, s=40, zorder=3, label="Design points")
    ax.plot(xs[0], xs[1], marker="*", color="white", markeredgecolor=INK_2, ms=14, zorder=4, label="Predicted maximum")
    ax.set_xlabel("x₁ temperature (coded)")
    ax.set_ylabel("x₂ time (coded)")
    ax.set_title("Contour plot of predicted yield (%)")
    ax.legend(loc="lower left", fontsize=7.5, frameon=True, facecolor=SURFACE, edgecolor=AXIS, framealpha=0.95)
    fig.colorbar(cs, ax=ax, shrink=0.85, label="Yield %")
    res.fig(to_svg(fig))
    return res


# ----------------------------------------------------------- Monte Carlo lead time
@example("monte_carlo_leadtime", "Monte Carlo simulation of order lead time")
def monte_carlo_leadtime() -> ExampleResult:
    rng = np.random.default_rng(1946)
    n = 20_000
    steps = {"Order entry": (0.1, 0.25, 1.0), "Credit check": (0.0, 0.5, 3.0), "Picking": (0.2, 0.5, 1.5),
             "Packing": (0.1, 0.2, 0.5), "Shipping": (1.0, 2.0, 4.0)}

    def sim(spec):
        return {k: rng.triangular(a, m, b, n) for k, (a, m, b) in spec.items()}

    base = sim(steps)
    tot = sum(base.values())
    sens = {k: stats.spearmanr(v, tot)[0] for k, v in base.items()}
    improved_spec = dict(steps, **{"Credit check": (0.0, 0.05, 0.3)})
    imp = sim(improved_spec)
    tot2 = sum(imp.values())
    res = ExampleResult("Monte Carlo simulation of order lead time")
    res.md(f"Five sequential steps, each with a triangular duration (min, most likely, max) in days estimated by the team. {n:,} simulated orders (seed 1946).")
    res.md(md_table(["Step", "Min / mode / max (days)", "Mean", "Rank correlation with total"], [[k, f"{a} / {m} / {b}", f(base[k].mean(), 2), f(sens[k], 2)] for k, (a, m, b) in steps.items()], "llrr"))
    res.md(md_table(["Scenario", "Mean", "Median", "90th percentile", "P(lead time > 5 days)"], [
        ["Current process", f(tot.mean(), 2), f(np.median(tot), 2), f(np.percentile(tot, 90), 2), f"{(tot > 5).mean():.1%}"],
        ["Automated credit check", f(tot2.mean(), 2), f(np.median(tot2), 2), f(np.percentile(tot2, 90), 2), f"{(tot2 > 5).mean():.1%}"]], "lrrrr"))
    res.md("**Insights:** the sensitivity column shows that **shipping and credit check** drive most of the lead-time variation. Automating the credit check cuts the share of orders over 5 days dramatically. A single-point estimate (adding the modes = 3.45 days) would have badly understated the risk of late orders.")
    fig, ax = new_fig(6.4, 3.0)
    bins = np.linspace(0, 9, 70)
    ax.hist(tot, bins=bins, color=BLUE, alpha=0.55, label="Current", edgecolor="none")
    ax.hist(tot2, bins=bins, color=ORANGE, alpha=0.55, label="Automated credit check", edgecolor="none")
    ax.axvline(5, color=LIMIT, lw=1.0, ls=(0, (4, 3)))
    ax.text(5.05, ax.get_ylim()[1] * 0.92, " 5-day promise", fontsize=8.3, color=INK_2)
    ax.set_xlabel("Total lead time (days)")
    ax.set_ylabel("Simulated orders")
    ax.set_title("Distribution of lead time: before vs after")
    ax.legend()
    res.fig(to_svg(fig))
    return res
