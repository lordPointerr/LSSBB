"""Computed examples: measurement system analysis and process capability."""
from __future__ import annotations

import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
from scipy import stats
from statsmodels.stats.anova import anova_lm
from statsmodels.stats.diagnostic import normal_ad
from statsmodels.stats.inter_rater import fleiss_kappa

from . import ExampleResult, example
from ._common import (
    AQUA, AXIS, BLUE, CRITICAL, D2, GOOD, INK_2, LIMIT, MUTED, ORANGE, SURFACE, data_block, f, label_end, md_table,
    new_fig, p_eq, p_fmt, to_svg,
)


def _spec_lines(ax, lsl=None, usl=None, target=None):
    top = ax.get_ylim()[1]
    for v, lab in ((lsl, "LSL"), (usl, "USL")):
        if v is not None:
            ax.axvline(v, color=LIMIT, lw=1.0, ls=(0, (4, 3)))
            ax.text(v, top * 0.98, f" {lab}", va="top", fontsize=8.3, color=INK_2)
    if target is not None:
        ax.axvline(target, color=INK_2, lw=1.0)
        ax.text(target, top * 0.98, " Target", va="top", fontsize=8.3, color=INK_2)


# --------------------------------------------------------------- linearity
@example("linearity_bias", "Gage linearity and bias study")
def linearity_bias() -> ExampleResult:
    rng = np.random.default_rng(55)
    refs = np.array([2.0, 4.0, 6.0, 8.0, 10.0])
    reps = 12
    ref_col = np.repeat(refs, reps)
    bias = 0.028 - 0.0045 * ref_col + rng.normal(0, 0.010, ref_col.size)
    df = pd.DataFrame({"ref": ref_col, "bias": bias})
    fit = smf.ols("bias ~ ref", df).fit()
    b0, b1 = fit.params["Intercept"], fit.params["ref"]
    p_slope = fit.pvalues["ref"]
    pv = 0.90
    rows = []
    for r in refs:
        bb = df.loc[df.ref == r, "bias"]
        t = bb.mean() / (bb.std(ddof=1) / np.sqrt(len(bb)))
        rows.append([f(r, 1), f(bb.mean(), 4), f(bb.std(ddof=1), 4), f(t, 2), p_fmt(2 * stats.t.sf(abs(t), len(bb) - 1))])
    avg_bias = df.bias.mean()
    res = ExampleResult("Gage linearity and bias study")
    res.md(f"Five reference parts (2–10 mm, certified by the metrology lab) were each measured {reps} times in random order. Bias = measurement − reference value (illustrative data, seed 55).")
    res.md(md_table(["Reference (mm)", "Mean bias", "s", "t", "p (bias = 0)"], rows, "rrrrr"))
    res.md(
        f"**Regression of bias on reference:** bias = {f(b0, 4)} + ({f(b1, 5)}) × reference; slope p-value {p_fmt(p_slope)}; R² = {f(fit.rsquared, 2)}.\n\n"
        f"- The slope is significantly non-zero, so the gage has a **linearity problem**: it reads high on small parts and low on large ones.\n"
        f"- Linearity = |slope| × process variation = {f(abs(b1), 5)} × {pv} = **{f(abs(b1) * pv, 4)} mm**; %Linearity = |slope| × 100 = **{abs(b1) * 100:.2f}%**.\n"
        f"- Average bias across the range = {f(avg_bias, 4)} mm. Bias is significant at the ends of the range, not in the middle.\n"
        "- **Action:** recalibrate at several points across the range (or apply a correction curve), then repeat the study."
    )
    fig, ax = new_fig(6.4, 3.1)
    jit = rng.uniform(-0.12, 0.12, ref_col.size)
    ax.scatter(ref_col + jit, bias, s=12, color=BLUE, alpha=0.55, edgecolor="none", label="Individual biases")
    means = df.groupby("ref").bias.mean()
    ax.plot(means.index, means.values, "s", color=BLUE, ms=7, label="Mean bias per part")
    xx = np.linspace(1.5, 10.5, 100)
    pred = fit.get_prediction(pd.DataFrame({"ref": xx})).summary_frame(alpha=0.05)
    ax.plot(xx, pred["mean"], color=ORANGE, lw=1.8, label="Fitted line")
    ax.fill_between(xx, pred["mean_ci_lower"], pred["mean_ci_upper"], color=ORANGE, alpha=0.18, lw=0)
    ax.axhline(0, color=INK_2, lw=1.0)
    label_end(ax, None, 0, "No bias")
    ax.set_xlabel("Reference value (mm)")
    ax.set_ylabel("Bias (mm)")
    ax.set_title("Bias changes across the gage's range: a linearity problem")
    ax.legend(loc="lower left", fontsize=8)
    res.fig(to_svg(fig))
    return res


# ---------------------------------------------------------------- GR&R
@example("gage_rr_anova", "Crossed Gage R&R by the ANOVA method (10 parts × 3 operators × 3 trials)")
def gage_rr_anova() -> ExampleResult:
    rng = np.random.default_rng(321)
    p_, o_, r_ = 10, 3, 3
    part_true = 10.0 + rng.normal(0, 0.10, p_)
    op_off = np.array([0.0, 0.020, -0.010])
    inter = rng.normal(0, 0.005, (p_, o_))
    recs = []
    for i in range(p_):
        for j in range(o_):
            for _ in range(r_):
                recs.append((f"P{i + 1:02d}", "ABC"[j], part_true[i] + op_off[j] + inter[i, j] + rng.normal(0, 0.020)))
    df = pd.DataFrame(recs, columns=["part", "op", "y"])
    fit = smf.ols("y ~ C(part) + C(op) + C(part):C(op)", df).fit()
    a = anova_lm(fit, typ=2)
    ss = {"P": a.loc["C(part)", "sum_sq"], "O": a.loc["C(op)", "sum_sq"], "PO": a.loc["C(part):C(op)", "sum_sq"], "E": a.loc["Residual", "sum_sq"]}
    dfs = {"P": p_ - 1, "O": o_ - 1, "PO": (p_ - 1) * (o_ - 1), "E": p_ * o_ * (r_ - 1)}
    ms = {k: ss[k] / dfs[k] for k in ss}
    F = {"P": ms["P"] / ms["PO"], "O": ms["O"] / ms["PO"], "PO": ms["PO"] / ms["E"]}
    pval = {"P": stats.f.sf(F["P"], dfs["P"], dfs["PO"]), "O": stats.f.sf(F["O"], dfs["O"], dfs["PO"]), "PO": stats.f.sf(F["PO"], dfs["PO"], dfs["E"])}
    aov_rows = [["Part", dfs["P"], f(ss["P"], 5), f(ms["P"], 6), f(F["P"], 1), p_fmt(pval["P"])],
                ["Operator", dfs["O"], f(ss["O"], 5), f(ms["O"], 6), f(F["O"], 2), p_fmt(pval["O"])],
                ["Part × Operator", dfs["PO"], f(ss["PO"], 5), f(ms["PO"], 6), f(F["PO"], 2), p_fmt(pval["PO"])],
                ["Repeatability", dfs["E"], f(ss["E"], 5), f(ms["E"], 6), "", ""],
                ["Total", sum(dfs.values()), f(sum(ss.values()), 5), "", "", ""]]
    pooled = pval["PO"] > 0.25
    if pooled:
        mse = (ss["PO"] + ss["E"]) / (dfs["PO"] + dfs["E"])
        v_e, v_po = mse, 0.0
        v_o = max(0.0, (ms["O"] - mse) / (p_ * r_))
        v_p = max(0.0, (ms["P"] - mse) / (o_ * r_))
    else:
        v_e = ms["E"]
        v_po = max(0.0, (ms["PO"] - ms["E"]) / r_)
        v_o = max(0.0, (ms["O"] - ms["PO"]) / (p_ * r_))
        v_p = max(0.0, (ms["P"] - ms["PO"]) / (o_ * r_))
    v_rep = v_o + v_po
    v_grr = v_e + v_rep
    v_tot = v_grr + v_p
    tol = 0.60
    comps = [("Total Gage R&R", v_grr), ("  Repeatability", v_e), ("  Reproducibility", v_rep), ("    Operator", v_o),
             ("    Operator × Part", v_po), ("Part-to-part", v_p), ("Total variation", v_tot)]
    rows = []
    for name, v in comps:
        sd = np.sqrt(v)
        rows.append([name, f(v, 7), f(v / v_tot * 100, 2), f(sd, 5), f(6 * sd, 4), f(sd / np.sqrt(v_tot) * 100, 2), f(6 * sd / tol * 100, 2)])
    ndc = int(np.floor(1.41 * np.sqrt(v_p) / np.sqrt(v_grr)))
    pct_sv = np.sqrt(v_grr / v_tot) * 100
    pct_tol = 6 * np.sqrt(v_grr) / tol * 100
    verdict = "acceptable" if pct_sv < 10 else ("marginal (conditionally acceptable)" if pct_sv <= 30 else "unacceptable")
    means_op = df.groupby("op").y.mean()
    res = ExampleResult("Crossed Gage R&R by the ANOVA method (10 parts × 3 operators × 3 trials)")
    res.md(f"Ten parts covering the process range were measured 3 times each by operators A, B and C in random, blind order (90 measurements, illustrative data, seed 321). Tolerance = {tol} mm.")
    res.md("**Two-way ANOVA with interaction.** Part and operator are tested against the interaction mean square (random effects):")
    res.md(md_table(["Source", "df", "SS", "MS", "F", "p"], aov_rows, "lrrrrr"))
    res.md(
        f"The Part × Operator interaction has p = {p_fmt(pval['PO'])}, "
        + ("which is above 0.25, so it is **pooled into repeatability** (reduced model)." if pooled else "which is at or below 0.25, so it is **kept** in the model.")
    )
    res.md(md_table(["Source", "Var. comp.", "%Contribution", "StdDev", "Study Var (6σ)", "%Study Var", "%Tolerance"], rows, "lrrrrrr"))
    res.md(
        f"**Verdict:** %Study Var = **{pct_sv:.1f}%**, %Tolerance = **{pct_tol:.1f}%**, ndc = **{ndc}**, so the measurement system is **{verdict}**. "
        + ("Repeatability (equipment) is the larger component, so look at the gage, fixture and part locating; " if v_e > v_rep else "Reproducibility (operators) is the larger component; ")
        + f"operator B also reads on average {f((means_op['B'] - means_op['A']) * 1000, 0)} µm higher than A (a significant operator effect). "
        "**Actions:** improve the fixture and measuring method (contact force, measurement location), retrain the operators, then re-run the study."
    )
    fig, (ax1, ax2) = new_fig(7.6, 3.2, 1, 2)
    labels = ["Gage R&R", "Repeat", "Reprod", "Part"]
    vals = [v_grr, v_e, v_rep, v_p]
    x = np.arange(4)
    w = 0.26
    ax1.bar(x - w, [v / v_tot * 100 for v in vals], w, color=BLUE, label="% Contribution", edgecolor=SURFACE, lw=1)
    ax1.bar(x, [np.sqrt(v / v_tot) * 100 for v in vals], w, color=ORANGE, label="% Study Var", edgecolor=SURFACE, lw=1)
    ax1.bar(x + w, [6 * np.sqrt(v) / tol * 100 for v in vals], w, color=AQUA, label="% Tolerance", edgecolor=SURFACE, lw=1)
    ax1.set_xticks(x)
    ax1.set_xticklabels(labels)
    ax1.set_ylabel("Percent")
    ax1.set_title("Components of variation")
    ax1.legend(fontsize=7.5)
    pm = df.groupby(["part", "op"]).y.mean().unstack()
    for col, c in zip("ABC", (BLUE, ORANGE, AQUA)):
        ax2.plot(range(1, p_ + 1), pm[col].values, marker="o", ms=4, lw=1.4, color=c, label=f"Operator {col}")
    ax2.set_xticks(range(1, p_ + 1))
    ax2.set_xlabel("Part")
    ax2.set_ylabel("Mean of 3 trials (mm)")
    ax2.set_title("Part × operator plot")
    ax2.legend(fontsize=7.5)
    res.fig(to_svg(fig, "Most variation should come from parts. Parallel operator lines mean no interaction; an offset line (B) means a reproducibility issue."))
    return res


# --------------------------------------------------------- attribute agreement
@example("attribute_kappa", "Attribute agreement analysis with kappa (3 inspectors, 30 parts, 2 trials)")
def attribute_kappa() -> ExampleResult:
    rng = np.random.default_rng(77)
    n_items = 30
    standard = np.array([1] * 18 + [0] * 12)  # 1 = good, 0 = bad
    borderline = np.zeros(n_items, bool)
    borderline[[4, 9, 15, 20, 24, 28]] = True
    err = {"Inspector A": (0.03, 0.05), "Inspector B": (0.08, 0.10), "Inspector C": (0.05, 0.30)}  # (P reject good, P accept bad)
    ratings = {}
    for name, (fr, fa) in err.items():
        trials = []
        for _ in range(2):
            r = standard.copy()
            for i in range(n_items):
                pe = (fr if standard[i] == 1 else fa) * (2.0 if borderline[i] else 1.0)
                if rng.random() < pe:
                    r[i] = 1 - r[i]
            trials.append(r)
        ratings[name] = np.array(trials)

    def cohen(a, b):
        po = np.mean(a == b)
        pa1, pb1 = a.mean(), b.mean()
        pe = pa1 * pb1 + (1 - pa1) * (1 - pb1)
        return (po - pe) / (1 - pe)

    rows = []
    eff = {}
    diag = []
    for name, tr in ratings.items():
        within = np.mean(tr[0] == tr[1])
        vs_std = np.mean((tr[0] == standard) & (tr[1] == standard))
        allr = tr.flatten()
        std2 = np.tile(standard, 2)
        miss = np.mean(allr[std2 == 0] == 1)
        false_alarm = np.mean(allr[std2 == 1] == 0)
        k_std = cohen(allr, std2)
        eff[name] = (vs_std, int(round(vs_std * n_items)))
        rows.append([name, f"{within:.0%}", f(cohen(tr[0], tr[1]), 2), f"{vs_std:.0%}", f(k_std, 2), f"{miss:.0%}", f"{false_alarm:.0%}"])
        if vs_std >= 0.9:
            diag.append(f"**{name}** meets the 90% effectiveness target")
        elif within < 0.8:
            diag.append(f"**{name}** is inconsistent with themself (repeatability {within:.0%}), so the criteria are unclear to them")
        elif miss > 0.15:
            diag.append(f"**{name}** is lenient: they pass {miss:.0%} of bad parts (consumer risk)")
        elif false_alarm > 0.15:
            diag.append(f"**{name}** is strict: they reject {false_alarm:.0%} of good parts (producer cost)")
        else:
            diag.append(f"**{name}** is below target")
    allmat = np.vstack([ratings[k] for k in ratings])
    all_agree = np.mean(np.all(allmat == allmat[0], axis=0))
    all_std = np.mean(np.all(allmat == standard, axis=0))
    table = np.column_stack([(allmat == 1).sum(axis=0), (allmat == 0).sum(axis=0)])
    fk = fleiss_kappa(table)
    res = ExampleResult("Attribute agreement analysis with kappa (3 inspectors, 30 parts, 2 trials)")
    res.md("Thirty parts (18 good, 12 bad according to the expert standard, including 6 deliberately borderline parts) were judged pass/fail twice by each inspector, in random order (simulated, seed 77).")
    res.md(md_table(["Appraiser", "Within (repeat) agreement", "κ within", "Both trials = standard", "κ vs standard", "Miss rate (bad passed)", "False alarm (good rejected)"], rows, "lrrrrrr"))
    res.md(
        f"- **Between appraisers:** all 6 ratings agree on {all_agree:.0%} of parts; Fleiss' κ = **{f(fk, 2)}**.\n"
        f"- **All appraisers vs standard:** {all_std:.0%} of parts were judged correctly by everyone, every time.\n"
        "- **Diagnosis:** " + "; ".join(diag) + ".\n"
        "- **Actions:** boundary samples with photos of the reject criteria, better lighting, retraining with the samples; long term, replace visual judgment with a measurement."
    )
    fig, ax = new_fig(6.2, 2.9)
    names = list(eff)
    vals = [eff[k][0] * 100 for k in names]
    lo, hi = [], []
    for k in names:
        ci = stats.binomtest(eff[k][1], n_items).proportion_ci(method="wilson")
        lo.append(eff[k][0] * 100 - ci.low * 100)
        hi.append(ci.high * 100 - eff[k][0] * 100)
    ax.barh(names, vals, color=BLUE, height=0.5)
    ax.errorbar(vals, names, xerr=[lo, hi], fmt="none", ecolor=INK_2, capsize=4, lw=1)
    ax.axvline(90, color=LIMIT, lw=1.0, ls=(0, (4, 3)))
    ax.text(90.5, 2.45, "90% target", fontsize=8.2, color=INK_2)
    for i, v in enumerate(vals):
        ax.text(2, i, f"{v:.0f}%", va="center", color="white", fontsize=8.5, fontweight="bold")
    ax.set_xlim(0, 100)
    ax.invert_yaxis()
    ax.set_xlabel("% of parts rated correctly on both trials (95% Wilson CI)")
    ax.set_title("Appraiser effectiveness vs the standard")
    res.fig(to_svg(fig))
    return res


# -------------------------------------------------------------- capability
def shaft_baseline(seed: int = 2511) -> np.ndarray:
    """Baseline shaft diameters (25 subgroups × 5): mean 25.018, σ_within 0.012, between-subgroup σ 0.010."""
    rng = np.random.default_rng(seed)
    shifts = rng.normal(0, 0.010, 25)
    shifts -= shifts.mean()
    noise = rng.normal(0, 0.012, (25, 5))
    return 25.018 + shifts[:, None] + noise


@example("capability_shaft", "Full capability study: shaft diameter (Cp, Cpk, Pp, Ppk, Cpm, Z-bench, PPM)")
def capability_shaft() -> ExampleResult:
    k, n = 25, 5
    lsl, usl, target = 24.950, 25.050, 25.000
    data = shaft_baseline()
    x = data.flatten()
    xbarbar = data.mean()
    rbar = np.ptp(data, axis=1).mean()
    s_w = rbar / D2[n]
    s_o = x.std(ddof=1)
    cp = (usl - lsl) / (6 * s_w)
    cpu, cpl = (usl - xbarbar) / (3 * s_w), (xbarbar - lsl) / (3 * s_w)
    cpk = min(cpu, cpl)
    pp = (usl - lsl) / (6 * s_o)
    ppu, ppl = (usl - xbarbar) / (3 * s_o), (xbarbar - lsl) / (3 * s_o)
    ppk = min(ppu, ppl)
    cpm = (usl - lsl) / (6 * np.sqrt(s_o ** 2 + (xbarbar - target) ** 2))

    def ppm(sd):
        return (stats.norm.cdf((lsl - xbarbar) / sd) + stats.norm.sf((usl - xbarbar) / sd)) * 1e6

    ppm_w, ppm_o = ppm(s_w), ppm(s_o)
    obs = ((x < lsl) | (x > usl)).mean() * 1e6
    zb_w, zb_o = stats.norm.isf(ppm_w / 1e6), stats.norm.isf(ppm_o / 1e6)
    N = x.size
    ci = 1.96 * np.sqrt(1 / (9 * N) + ppk ** 2 / (2 * (N - 1)))
    res = ExampleResult("Full capability study: shaft diameter (Cp, Cpk, Pp, Ppk, Cpm, Z-bench, PPM)")
    res.md(f"Shaft diameter, specification **{lsl:.3f}–{usl:.3f} mm** (target {target:.3f}). 25 subgroups of 5 consecutive shafts were taken over 5 days ({N} values; this is the baseline of [[project_cnc_shaft_variation]]; simulated, seed 2511).")
    res.md(md_table(["Quantity", "Formula", "Value"], [
        ["Grand mean X̿", "average of all values", f(xbarbar, 4)],
        ["Average range R̄", "mean of subgroup ranges", f(rbar, 4)],
        ["σ within", f"R̄ / d₂ = {f(rbar, 4)} / {D2[n]}", f(s_w, 5)],
        ["σ overall", "sample standard deviation of all 125 values", f(s_o, 5)],
        ["**Cp**", "(USL − LSL) / 6σ_within", f"**{f(cp, 2)}**"],
        ["Cpu / Cpl", "(USL − X̿)/3σ_w ; (X̿ − LSL)/3σ_w", f"{f(cpu, 2)} / {f(cpl, 2)}"],
        ["**Cpk**", "min(Cpu, Cpl)", f"**{f(cpk, 2)}**"],
        ["**Pp**", "(USL − LSL) / 6σ_overall", f"**{f(pp, 2)}**"],
        ["**Ppk**", "min(Ppu, Ppl)", f"**{f(ppk, 2)}** (95% CI ≈ {f(ppk - ci, 2)} to {f(ppk + ci, 2)})"],
        ["Cpm", "(USL − LSL) / 6√(σ_o² + (X̿ − T)²)", f(cpm, 2)],
        ["Expected PPM (within)", "Φ((LSL − X̿)/σ_w) + 1 − Φ((USL − X̿)/σ_w)", f(ppm_w, 0)],
        ["Expected PPM (overall)", "same with σ_overall", f(ppm_o, 0)],
        ["Observed PPM", "count outside the specs ÷ 125", f(obs, 0)],
        ["Z.bench within / overall", "Φ⁻¹(1 − PPM/10⁶)", f"{f(zb_w, 2)} / {f(zb_o, 2)}"],
    ], "llr"))
    res.md(
        "**Interpretation**\n\n"
        f"1. **Cp = {f(cp, 2)}** shows that the short-term spread would fit the tolerance if the process were centred.\n"
        f"2. **Cpk = {f(cpk, 2)} < Cp**, so the process is **off-centre** (mean {f((xbarbar - target) * 1000, 0)} µm above target, toward the USL).\n"
        f"3. **Ppk = {f(ppk, 2)} < Cpk**, so there is substantial **between-subgroup variation** (drift and shifts over time): σ_overall is {f((s_o / s_w - 1) * 100, 0)}% larger than σ_within.\n"
        f"4. About {ppm_o / 1e4:.1f}% of shafts are expected to be out of specification (almost all oversize), consistent with the scrap complaint.\n\n"
        "**Priorities:** (a) re-centre, which is cheap; (b) find and remove the sources of drift (temporal family: thermal growth, tool wear); (c) only then attack within-subgroup variation."
    )
    fig, ax = new_fig(6.6, 3.2)
    ax.hist(x, bins=20, density=True, color=BLUE, alpha=0.45, edgecolor=SURFACE, lw=1)
    xx = np.linspace(24.94, 25.08, 400)
    ax.plot(xx, stats.norm.pdf(xx, xbarbar, s_o), color=ORANGE, lw=1.8, label=f"Overall (σ = {s_o * 1000:.1f} µm)")
    ax.plot(xx, stats.norm.pdf(xx, xbarbar, s_w), color=AQUA, lw=1.8, label=f"Within (σ = {s_w * 1000:.1f} µm)")
    ax.set_xlim(24.94, 25.08)
    _spec_lines(ax, lsl, usl, target)
    ax.set_xlabel("Diameter (mm)")
    ax.set_ylabel("Density")
    ax.set_title(f"Cp {cp:.2f} · Cpk {cpk:.2f} · Pp {pp:.2f} · Ppk {ppk:.2f}")
    ax.legend(loc="center right", fontsize=8)
    res.fig(to_svg(fig))
    return res


# -------------------------------------------------------------- Box-Cox
@example("box_cox_example", "Non-normal capability: Box-Cox transformation of skewed cycle times")
def box_cox_example() -> ExampleResult:
    rng = np.random.default_rng(1964)
    x = rng.lognormal(np.log(12.0), 0.45, 120)
    usl = 30.0
    ad_raw, p_raw = normal_ad(x)
    xt, lam, (lo, hi) = stats.boxcox(x, alpha=0.05)
    use = 0.0 if lo <= 0 <= hi else round(lam * 2) / 2
    y = np.log(x) if use == 0 else (x ** use - 1) / use
    usl_t = np.log(usl) if use == 0 else (usl ** use - 1) / use
    ad_t, p_t = normal_ad(y)
    ppk_naive = (usl - x.mean()) / (3 * x.std(ddof=1))
    ppm_naive = stats.norm.sf((usl - x.mean()) / x.std(ddof=1)) * 1e6
    ppk_t = (usl_t - y.mean()) / (3 * y.std(ddof=1))
    ppm_t = stats.norm.sf((usl_t - y.mean()) / y.std(ddof=1)) * 1e6
    observed = (x > usl).sum()
    res = ExampleResult("Non-normal capability: Box-Cox transformation of skewed cycle times")
    res.md(f"Cycle times of 120 orders (minutes), with a customer upper limit of **{usl:.0f} min** (one-sided). The data are right-skewed (illustrative lognormal data, seed 1964).")
    res.md(md_table(["Step", "Result"], [
        ["Anderson-Darling on raw data", f"A² = {f(ad_raw, 3)}, {p_eq(p_raw)}: **not normal**"],
        ["Box-Cox λ (maximum likelihood)", f"λ̂ = {f(lam, 3)}, 95% CI [{f(lo, 3)}, {f(hi, 3)}]"],
        ["λ used (rounded within the CI)", f"{use:g} → {'natural log' if use == 0 else f'power {use:g}'}"],
        ["Anderson-Darling on transformed data", f"A² = {f(ad_t, 3)}, {p_eq(p_t)}: consistent with normal"],
        ["Transformed USL", f"{'ln(30)' if use == 0 else 'g(30)'} = {f(usl_t, 4)}"],
        ["Ppk on the transformed scale (correct)", f"**{f(ppk_t, 2)}**, expected PPM above USL ≈ **{f(ppm_t, 0)}**"],
        ["Ppk assuming normality (wrong)", f"{f(ppk_naive, 2)}, 'expected' PPM ≈ {f(ppm_naive, 0)}"],
        ["Observed beyond USL in the sample", f"{observed} of 120"],
    ], "ll"))
    res.md(
        "**Why it matters:** the normal model mis-describes the long right tail. Here it predicts the wrong number of late orders. "
        "Transforming both the data **and the specification limit** (or fitting a lognormal distribution) gives a credible tail estimate. "
        "Report the results in the original units (minutes, PPM)."
    )
    fig, (ax1, ax2) = new_fig(7.6, 3.0, 1, 2)
    ax1.hist(x, bins=20, density=True, color=BLUE, alpha=0.5, edgecolor=SURFACE)
    xx = np.linspace(0, max(x.max(), usl) * 1.05, 300)
    ax1.plot(xx, stats.norm.pdf(xx, x.mean(), x.std(ddof=1)), color=ORANGE, lw=1.6, label="Normal fit (poor)")
    ax1.axvline(usl, color=LIMIT, lw=1.0, ls=(0, (4, 3)))
    ax1.text(usl, ax1.get_ylim()[1] * 0.95, " USL", va="top", fontsize=8.3, color=INK_2)
    ax1.set_title("Original scale (minutes)")
    ax1.legend(fontsize=7.5)
    ax2.hist(y, bins=20, density=True, color=BLUE, alpha=0.5, edgecolor=SURFACE)
    yy = np.linspace(y.min() - 0.3, max(y.max(), usl_t) + 0.3, 300)
    ax2.plot(yy, stats.norm.pdf(yy, y.mean(), y.std(ddof=1)), color=AQUA, lw=1.6, label="Normal fit (good)")
    ax2.axvline(usl_t, color=LIMIT, lw=1.0, ls=(0, (4, 3)))
    ax2.text(usl_t, ax2.get_ylim()[1] * 0.95, " USL", va="top", fontsize=8.3, color=INK_2)
    ax2.set_title("Box-Cox transformed (λ = 0: ln)" if use == 0 else f"Box-Cox λ = {use:g}")
    ax2.legend(fontsize=7.5)
    res.fig(to_svg(fig))
    return res
