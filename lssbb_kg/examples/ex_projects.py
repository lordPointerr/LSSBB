"""Computed summaries for the three end-to-end example projects."""
from __future__ import annotations

import itertools

import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
from scipy import stats

from . import ExampleResult, example
from ._common import (
    AQUA, AXIS, BLUE, CRITICAL, D2, INK_2, LIMIT, MUTED, ORANGE, SURFACE, control_plot, f, label_end, md_table,
    new_fig, p_eq, p_fmt, signals_md, spc_signals, to_svg,
)
from .ex_measure import shaft_baseline


def _cap(data: np.ndarray, lsl: float, usl: float) -> dict:
    x = data.flatten()
    m = x.mean()
    sw = np.ptp(data, axis=1).mean() / D2[data.shape[1]]
    so = x.std(ddof=1)
    ppm = (stats.norm.cdf((lsl - m) / so) + stats.norm.sf((usl - m) / so)) * 1e6
    return {"mean": m, "sw": sw, "so": so, "Cp": (usl - lsl) / (6 * sw), "Cpk": min(usl - m, m - lsl) / (3 * sw),
            "Pp": (usl - lsl) / (6 * so), "Ppk": min(usl - m, m - lsl) / (3 * so), "ppm": ppm}


# ------------------------------------------------------------- shaft project
@example("project_shaft_summary", "Project 1 data: before/after capability and the 2³ DOE")
def project_shaft_summary() -> ExampleResult:
    lsl, usl = 24.950, 25.050
    before = shaft_baseline()
    rng = np.random.default_rng(3001)
    sh = rng.normal(0, 0.002, 25)
    sh -= sh.mean()
    after = 25.001 + sh[:, None] + rng.normal(0, 0.007, (25, 5))
    cb, ca = _cap(before, lsl, usl), _cap(after, lsl, usl)
    rows = [[k, f(cb[k], 2 if k not in ("mean", "sw", "so", "ppm") else (4 if k == "mean" else (0 if k == "ppm" else 4))),
             f(ca[k], 2 if k not in ("mean", "sw", "so", "ppm") else (4 if k == "mean" else (0 if k == "ppm" else 4)))]
            for k in ("mean", "sw", "so", "Cp", "Cpk", "Pp", "Ppk", "ppm")]
    labels = {"mean": "Mean (mm)", "sw": "σ within (mm)", "so": "σ overall (mm)", "ppm": "Expected PPM out of spec (overall)"}
    rows = [[labels.get(r[0], r[0]), r[1], r[2]] for r in rows]
    runs = list(itertools.product([-1, 1], repeat=3))
    rec = []
    for rep in range(2):
        for (cc, bb, aa) in runs:
            y = 30 - 10 * aa - 7 * bb + 3 * aa * bb + 0.5 * cc + rng.normal(0, 2.0)
            rec.append((aa, bb, cc, round(y, 1)))
    df = pd.DataFrame(rec, columns=["A", "B", "C", "drift"])
    fit = smf.ols("drift ~ A * B * C", df).fit()
    eff_rows = [[tm.replace(":", "×"), f(2 * fit.params[tm], 2), p_fmt(fit.pvalues[tm])] for tm in ["A", "B", "C", "A:B", "A:C", "B:C", "A:B:C"]]
    best = fit.predict(pd.DataFrame({"A": [1], "B": [1], "C": [-1]}))[0]
    worst = fit.predict(pd.DataFrame({"A": [-1], "B": [-1], "C": [-1]}))[0]
    t_res = stats.ttest_ind(before.flatten(), after.flatten(), equal_var=False)
    lev = stats.levene(before.flatten(), after.flatten(), center="median")
    res = ExampleResult("Project 1 data: before/after capability and the 2³ DOE")
    res.md("**Capability before (baseline, Measure) vs after (pilot, Improve)**, 25 subgroups of 5 each (simulated):")
    res.md(md_table(["Metric", "Before", "After"], rows, "lrr"))
    res.md(f"Statistical confirmation: the mean moved to target (Welch t, {p_eq(t_res.pvalue)}) and the variation fell significantly (Levene, {p_eq(lev.pvalue)}).")
    res.md("**2³ DOE (Improve):** A = coolant chiller (off/on), B = wear-offset interval (100 / 25 parts), C = insert grade (A/B). Response = diameter drift over the first 2 hours of a shift (µm), 2 replicates:")
    res.md(md_table(["Term", "Effect (µm)", "p"], eff_rows, "lrr"))
    res.md(f"The chiller (A) and the frequent offset compensation (B) both cut drift strongly. Their positive AB interaction means the second measure adds less once the first is in place, but together they give the minimum drift (≈ {f(best, 0)} µm vs ≈ {f(worst, 0)} µm). Insert grade does not matter, so keep the cheaper grade.")
    fig, (ax1, ax2) = new_fig(7.8, 3.1, 1, 2)
    bins = np.linspace(24.955, 25.06, 36)
    ax1.hist(before.flatten(), bins=bins, color=BLUE, alpha=0.55, label="Before", edgecolor="none")
    ax1.hist(after.flatten(), bins=bins, color=ORANGE, alpha=0.6, label="After", edgecolor="none")
    for v, lab in ((lsl, "LSL"), (usl, "USL")):
        ax1.axvline(v, color=LIMIT, lw=1.0, ls=(0, (4, 3)))
        ax1.text(v, ax1.get_ylim()[1] * 0.96, f" {lab}", fontsize=8, color=INK_2, va="top")
    ax1.set_xlabel("Diameter (mm)")
    ax1.set_ylabel("Shafts")
    ax1.set_title(f"Ppk {cb['Ppk']:.2f} → {ca['Ppk']:.2f}")
    ax1.legend(fontsize=8, loc="upper left")
    xm = np.concatenate([before.mean(1), after.mean(1)])
    ax2.plot(np.arange(1, 51), xm, color=BLUE, marker="o", ms=3.5, lw=1.3)
    ax2.axvline(25.5, color=MUTED, lw=1)
    ax2.text(26, ax2.get_ylim()[1], "after improvement →", va="top", fontsize=8.2, color=INK_2)
    ax2.axhline(25.0, color=INK_2, lw=0.9)
    label_end(ax2, None, 25.0, "target")
    ax2.set_xlabel("Subgroup")
    ax2.set_ylabel("Subgroup mean (mm)")
    ax2.set_title("Subgroup means over time")
    res.fig(to_svg(fig))
    return res


# ----------------------------------------------------------- invoice project
@example("project_invoice_summary", "Project 2 data: Pareto, stratified χ² tests and before/after p chart")
def project_invoice_summary() -> ExampleResult:
    rng = np.random.default_rng(3011)
    n_base = 1000
    channels = rng.choice(["Email/PDF", "Portal", "EDI"], n_base, p=[0.40, 0.25, 0.35])
    clerks = rng.choice(["Clerk 1", "Clerk 2", "Clerk 3", "Clerk 4"], n_base)
    prate = {"Email/PDF": 0.11, "Portal": 0.04, "EDI": 0.015}
    err = rng.random(n_base) < np.vectorize(prate.get)(channels)
    etypes = rng.choice(["Wrong price", "Missing/wrong PO", "Wrong quantity", "Tax code", "Address"], err.sum(), p=[0.38, 0.27, 0.17, 0.10, 0.08])
    vc = pd.Series(etypes).value_counts()
    ct_ch = pd.crosstab(channels, err)
    ct_cl = pd.crosstab(clerks, err)
    chi_ch = stats.chi2_contingency(ct_ch, correction=False)
    chi_cl = stats.chi2_contingency(ct_cl, correction=False)
    x_pilot, n_pilot = 21, 1600
    x_b = int(err.sum())
    pb, pa = x_b / n_base, x_pilot / n_pilot
    pp = (x_b + x_pilot) / (n_base + n_pilot)
    z = (pb - pa) / np.sqrt(pp * (1 - pp) * (1 / n_base + 1 / n_pilot))
    res = ExampleResult("Project 2 data: Pareto, stratified χ² tests and before/after p chart")
    res.md(f"**Baseline audit (Measure):** {n_base:,} randomly sampled invoices, {x_b} defective = **{pb:.1%}** (simulated).")
    res.md(md_table(["Error type", "Count", "% of errors", "Cumulative %"], [[k, v, f"{v / vc.sum():.0%}", f"{vc.cumsum()[k] / vc.sum():.0%}"] for k, v in vc.items()], "lrrr"))
    rates_ch = (ct_ch[True] / ct_ch.sum(axis=1)).sort_values(ascending=False)
    rates_cl = ct_cl[True] / ct_cl.sum(axis=1)
    res.md(md_table(["Stratifier", "Error rate by group", "χ² test of independence"], [
        ["Order channel", " · ".join(f"{k} {v:.1%}" for k, v in rates_ch.items()), f"χ² = {f(chi_ch[0], 1)}, df = {chi_ch[2]}, **{p_eq(chi_ch[1])}**"],
        ["Clerk", " · ".join(f"{k} {v:.1%}" for k, v in rates_cl.items()), f"χ² = {f(chi_cl[0], 1)}, df = {chi_cl[2]}, {p_eq(chi_cl[1])}"]], "lll"))
    res.md("**Channel matters, the clerk does not.** Errors come from the **process** (re-keying emailed PDF orders), not from individual people." if chi_cl[1] > 0.05 else "Both stratifiers show differences. Investigate the channel first, since its effect is far larger.")
    res.md(f"**Pilot (Improve):** mistake-proofed order entry, {n_pilot:,} invoices, {x_pilot} defective = **{pa:.2%}**. Two-proportion z = {f(z, 2)}, {p_eq(2 * stats.norm.sf(abs(z)))}. The reduction is significant and large ({pb:.1%} → {pa:.1%}).")
    weeks_b = rng.binomial(250, pb, 8)
    weeks_a = rng.binomial(250, pa, 6)
    p_all = np.concatenate([weeks_b, weeks_a]) / 250
    pbar_b, pbar_a = weeks_b.sum() / 2000, weeks_a.sum() / 1500
    cl = np.array([pbar_b] * 8 + [pbar_a] * 6)
    sd = np.sqrt(cl * (1 - cl) / 250)
    fig, (ax1, ax2) = new_fig(7.8, 3.2, 1, 2)
    xs = np.arange(len(vc))
    ax1.bar(xs, vc.values / vc.sum() * 100, color=BLUE, width=0.7, edgecolor=SURFACE, lw=1.5)
    ax1.plot(xs, vc.cumsum().values / vc.sum() * 100, color=ORANGE, marker="o", ms=4, lw=1.6)
    ax1.set_xticks(xs)
    ax1.set_xticklabels([k.replace(" ", "\n", 1) for k in vc.index], fontsize=7.5)
    ax1.set_ylim(0, 105)
    ax1.set_ylabel("% of errors · cumulative %")
    ax1.set_title("Pareto of invoice error types")
    control_plot(ax2, p_all, cl, cl + 3 * sd, np.maximum(0, cl - 3 * sd), title="Weekly p chart: before | after", ylabel="Proportion defective", phase_at=8.5, fmt="{:.3f}")
    ax2.set_xlabel("Week")
    res.fig(to_svg(fig, "Right: limits recomputed for the new phase after the mistake-proofed form went live (week 9)."))
    return res


# ---------------------------------------------------------------- ED project
@example("project_ed_summary", "Project 3 data: demand vs capacity, Little's Law and before/after waiting times")
def project_ed_summary() -> ExampleResult:
    rng = np.random.default_rng(3003)
    arrivals = np.array([3, 2.5, 2, 1.5, 1.5, 2, 3, 4.5, 6.5, 8.5, 9.5, 10, 10, 9.5, 9, 8.5, 9, 9.5, 10, 9.5, 8, 6.5, 5, 4])
    cap_before = np.where((np.arange(24) >= 7) & (np.arange(24) < 23), 7.5, 4.0)
    cap_after = np.clip(arrivals * 1.12, 3.0, None)
    days_b, days_a = 56, 28
    per_day = 150
    wb = rng.lognormal(np.log(50), 0.6, (days_b, per_day))
    wa = rng.lognormal(np.log(27), 0.55, (days_a, per_day))
    med_daily = np.concatenate([np.median(wb, 1), np.median(wa, 1)])
    mw = stats.mannwhitneyu(wb.flatten()[:2000], wa.flatten()[:2000], alternative="greater")
    lam = arrivals[8:22].mean()
    Wb = wb.mean() / 60
    res = ExampleResult("Project 3 data: demand vs capacity, Little's Law and before/after waiting times")
    res.md(md_table(["Metric (door-to-provider, minutes)", "Before (8 weeks)", "After pilot (4 weeks)"], [
        ["Median", f(np.median(wb), 0), f(np.median(wa), 0)], ["Mean", f(wb.mean(), 0), f(wa.mean(), 0)],
        ["90th percentile", f(np.percentile(wb, 90), 0), f(np.percentile(wa, 90), 0)],
        ["Patients analysed", f(wb.size), f(wa.size)]], "lrr"))
    res.md(f"**Little's Law check (daytime):** arrival rate ≈ {lam:.1f} patients/h × average wait ≈ {Wb:.2f} h ⇒ about **{lam * Wb:.1f} patients waiting** on average, which matches the head counts taken in the waiting room during the Measure phase.")
    res.md(f"**Before vs after:** Mann-Whitney (one-sided, 2,000 patients per period) {p_eq(mw.pvalue)}. The median wait fell from about {np.median(wb):.0f} to {np.median(wa):.0f} minutes, and the 90th percentile fell below the 60-minute goal.")
    fig, (ax1, ax2) = new_fig(7.8, 3.1, 1, 2)
    hrs = np.arange(24)
    ax1.bar(hrs, arrivals, color=BLUE, width=0.75, label="Average arrivals")
    ax1.step(hrs, cap_before, where="mid", color=ORANGE, lw=1.8, label="Provider capacity before")
    ax1.step(hrs, cap_after, where="mid", color=AQUA, lw=1.8, label="Capacity after (peak staffing)")
    ax1.set_xlabel("Hour of day")
    ax1.set_ylabel("Patients per hour")
    ax1.set_title("Demand vs capacity")
    ax1.legend(fontsize=7, loc="upper left")
    x = np.arange(1, days_b + days_a + 1)
    ax2.plot(x, med_daily, color=BLUE, lw=1.2, marker="o", ms=2.5)
    ax2.plot([1, days_b], [np.median(med_daily[:days_b])] * 2, color=INK_2, lw=1.2)
    ax2.plot([days_b + 1, days_b + days_a], [np.median(med_daily[days_b:])] * 2, color=INK_2, lw=1.2)
    ax2.axvline(days_b + 0.5, color=MUTED, lw=1)
    ax2.text(days_b + 1.5, ax2.get_ylim()[1], "fast track live →", va="top", fontsize=8.2, color=INK_2)
    ax2.set_xlabel("Day")
    ax2.set_ylabel("Daily median wait (min)")
    ax2.set_title("Run chart of the daily median")
    res.fig(to_svg(fig))
    return res
