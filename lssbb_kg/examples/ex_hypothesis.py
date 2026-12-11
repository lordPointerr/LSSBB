"""Computed examples: confidence intervals, power, and hypothesis tests."""
from __future__ import annotations

import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
from scipy import stats
from statsmodels.stats.anova import anova_lm
from statsmodels.stats.diagnostic import normal_ad
from statsmodels.stats.multicomp import pairwise_tukeyhsd
from statsmodels.stats.power import TTestIndPower, TTestPower

from . import ExampleResult, example
from ._common import (
    AQUA, AXIS, BLUE, CRITICAL, INK_2, LIMIT, MUTED, ORANGE, SURFACE, data_block, f, label_end, md_table,
    new_fig, p_eq, p_fmt, to_svg, verdict,
)


def _dots(ax, groups: dict, colors=None, jitter=0.08, seed=0):
    rng = np.random.default_rng(seed)
    colors = colors or [BLUE] * len(groups)
    for i, ((name, vals), c) in enumerate(zip(groups.items(), colors)):
        vals = np.asarray(vals)
        ax.scatter(i + rng.uniform(-jitter, jitter, len(vals)), vals, s=18, color=c, alpha=0.75, edgecolor="none")
        m = vals.mean()
        se = vals.std(ddof=1) / np.sqrt(len(vals))
        tc = stats.t.ppf(0.975, len(vals) - 1)
        ax.errorbar(i + 0.25, m, yerr=tc * se, fmt="o", color=INK_2, ms=5, capsize=4, lw=1.2)
    ax.set_xticks(range(len(groups)))
    ax.set_xticklabels(list(groups.keys()))


# ------------------------------------------------------------ CI coverage
@example("ci_coverage", "What '95% confidence' means: 50 simulated confidence intervals")
def ci_coverage() -> ExampleResult:
    rng = np.random.default_rng(95)
    mu, sd, n, k = 100.0, 15.0, 10, 50
    samples = rng.normal(mu, sd, (k, n))
    means = samples.mean(axis=1)
    se = samples.std(axis=1, ddof=1) / np.sqrt(n)
    t = stats.t.ppf(0.975, n - 1)
    lo, hi = means - t * se, means + t * se
    hit = (lo <= mu) & (mu <= hi)
    res = ExampleResult("What '95% confidence' means: 50 simulated confidence intervals")
    res.md(f"Fifty samples of n = {n} are drawn from a process with true mean μ = {mu:.0f} and σ = {sd:.0f}. For each, the 95% t-interval x̄ ± t(0.975, 9)·s/√n is computed. **{hit.sum()} of {k}** intervals contain μ (about 95% is expected in the long run).")
    fig, ax = new_fig(6.6, 4.2)
    for i in range(k):
        col = BLUE if hit[i] else CRITICAL
        ax.plot([lo[i], hi[i]], [i, i], color=col, lw=1.6)
        ax.plot(means[i], i, "o", color=col, ms=3.5)
    ax.axvline(mu, color=INK_2, lw=1.1)
    label_end(ax, mu, k + 0.8, "true μ = 100", dx=-30)
    miss = np.where(~hit)[0]
    for i in miss:
        ax.annotate("misses μ", (hi[i] if hi[i] < mu else lo[i], i), xytext=(6 if hi[i] < mu else -48, 0), textcoords="offset points", fontsize=7.5, color=CRITICAL, va="center")
    ax.set_yticks([])
    ax.set_ylim(-1, k + 2)
    ax.set_xlabel("Value")
    ax.set_title("Each line is one sample's 95% CI. The method captures μ about 95% of the time")
    res.fig(to_svg(fig))
    res.md("The confidence is in the **procedure**. Any single interval either contains μ or not. Narrower intervals need larger n (width ∝ 1/√n).")
    return res


# ------------------------------------------------------------ power & n
@example("sample_size_power", "Sample size and power for detecting a change in mean cycle time")
def sample_size_power() -> ExampleResult:
    sigma = 2.0
    deltas = [0.5, 1.0, 1.5, 2.0]
    one, two = TTestPower(), TTestIndPower()
    rows = []
    for d in deltas:
        es = d / sigma
        r = [f"{d:g} min (d = {es:.2f})"]
        for pw in (0.8, 0.9):
            r.append(int(np.ceil(one.solve_power(effect_size=es, alpha=0.05, power=pw, alternative="two-sided"))))
        for pw in (0.8, 0.9):
            r.append(int(np.ceil(two.solve_power(effect_size=es, alpha=0.05, power=pw, alternative="two-sided"))))
        rows.append(r)
    res = ExampleResult("Sample size and power for detecting a change in mean cycle time")
    res.md(f"Process σ = {sigma:.0f} min (from historical data), α = 0.05 (two-sided). Exact t-test calculations:")
    res.md(md_table(["Smallest change worth detecting Δ", "1-sample / paired: n for 80% power", "… 90% power", "2-sample: n per group for 80% power", "… 90% power"], rows, "lrrrr"))
    res.md("**Reading the table:** halving the detectable difference roughly **quadruples** the sample size. A paired or one-sample design needs far fewer observations than comparing two independent groups.")
    fig, ax = new_fig(6.4, 3.0)
    dd = np.linspace(0.05, 3, 200)
    for nn, col in ((10, BLUE), (25, ORANGE), (50, AQUA)):
        ax.plot(dd, [two.power(effect_size=x / sigma, nobs1=nn, alpha=0.05) for x in dd], color=col, lw=1.8, label=f"n = {nn} per group")
    ax.axhline(0.8, color=AXIS, lw=0.9)
    label_end(ax, None, 0.8, "80% power")
    ax.set_xlabel("True difference in means Δ (min), σ = 2")
    ax.set_ylabel("Power (probability of detecting)")
    ax.set_ylim(0, 1.02)
    ax.set_title("Power curves, two-sample t-test (α = 0.05)")
    ax.legend(loc="lower right")
    res.fig(to_svg(fig))
    return res


# ----------------------------------------------------------- one-sample t
@example("one_sample_t", "One-sample t-test: is the coating thickness on target (50 µm)?")
def one_sample_t() -> ExampleResult:
    rng = np.random.default_rng(16)
    x = np.round(rng.normal(51.3, 2.0, 16), 1)
    mu0 = 50.0
    n = len(x)
    xb, s = x.mean(), x.std(ddof=1)
    se = s / np.sqrt(n)
    t = (xb - mu0) / se
    p = 2 * stats.t.sf(abs(t), n - 1)
    tc = stats.t.ppf(0.975, n - 1)
    res = ExampleResult("One-sample t-test: is the coating thickness on target (50 µm)?")
    res.md("Sixteen coating thickness measurements (µm), illustrative data:")
    res.md(data_block(x, 8, 1))
    res.md(md_table(["Step", "Calculation", "Result"], [
        ["Hypotheses", "H₀: μ = 50   vs   H₁: μ ≠ 50", "two-sided, α = 0.05"],
        ["Sample statistics", "n, x̄, s", f"{n}, {f(xb, 3)}, {f(s, 3)}"],
        ["Standard error", "s/√n", f(se, 3)],
        ["Test statistic", f"t = ({f(xb, 3)} − 50) / {f(se, 3)}", f"**{f(t, 3)}** (df = {n - 1})"],
        ["Critical value", "t(0.975, 15)", f"±{f(tc, 3)}"],
        ["p-value", "2·P(T > |t|)", f"**{p_fmt(p)}**"],
        ["95% CI for μ", f"{f(xb, 3)} ± {f(tc, 3)} × {f(se, 3)}", f"[{f(xb - tc * se, 2)}, {f(xb + tc * se, 2)}]"],
        ["Effect size", "d = (x̄ − μ₀)/s", f(abs(xb - mu0) / s, 2)],
    ], "llr"))
    res.md(f"**Decision:** {verdict(p)} The process runs about {f(xb - mu0, 1)} µm thick. Is that practically important? Compare it with the tolerance and the cost of coating material.")
    fig, ax = new_fig(6.2, 2.4)
    rng2 = np.random.default_rng(1)
    ax.scatter(x, rng2.uniform(-0.15, 0.15, n), s=26, color=BLUE, alpha=0.8, edgecolor="none")
    ax.errorbar(xb, -0.45, xerr=tc * se, fmt="o", color=INK_2, capsize=5, lw=1.4)
    ax.text(xb, -0.62, "mean ± 95% CI", ha="center", fontsize=8.2, color=INK_2, va="top")
    ax.axvline(mu0, color=LIMIT, lw=1.0, ls=(0, (4, 3)))
    ax.text(mu0, 0.35, " target 50", fontsize=8.2, color=INK_2)
    ax.set_yticks([])
    ax.set_ylim(-0.9, 0.5)
    ax.set_xlabel("Coating thickness (µm)")
    ax.set_title("The 95% CI excludes the target, so the mean differs significantly")
    res.fig(to_svg(fig))
    return res


# ----------------------------------------------------------- two-sample t
@example("two_sample_t", "Two-sample t-test: did the new process reduce cycle time?")
def two_sample_t() -> ExampleResult:
    rng = np.random.default_rng(2)
    before = np.round(rng.normal(42, 6, 25), 1)
    after = np.round(rng.normal(37, 5, 25), 1)
    welch = stats.ttest_ind(before, after, equal_var=False)
    pooled = stats.ttest_ind(before, after, equal_var=True)
    lev = stats.levene(before, after, center="median")
    d = before.mean() - after.mean()
    se = np.sqrt(before.var(ddof=1) / 25 + after.var(ddof=1) / 25)
    dfw = welch.df
    tc = stats.t.ppf(0.975, dfw)
    sp = np.sqrt((before.var(ddof=1) + after.var(ddof=1)) / 2)
    res = ExampleResult("Two-sample t-test: did the new process reduce cycle time?")
    res.md("Cycle times (minutes) for 25 orders before and 25 orders after an improvement (independent samples, illustrative data):")
    res.md(md_table(["Sample", "n", "Mean", "s", "Median"], [
        ["Before", 25, f(before.mean(), 2), f(before.std(ddof=1), 2), f(np.median(before), 1)],
        ["After", 25, f(after.mean(), 2), f(after.std(ddof=1), 2), f(np.median(after), 1)]], "lrrrr"))
    res.md(md_table(["Test", "Statistic", "df", "p-value"], [
        ["Levene (equal variances?)", f"W = {f(lev.statistic, 3)}", "1, 48", p_fmt(lev.pvalue)],
        ["**Welch t-test** (unequal variances, recommended)", f"t = {f(welch.statistic, 3)}", f(dfw, 1), f"**{p_fmt(welch.pvalue)}**"],
        ["Pooled t-test (equal variances)", f"t = {f(pooled.statistic, 3)}", "48", p_fmt(pooled.pvalue)]], "lrrr"))
    res.md(
        f"- Difference in means = **{f(d, 2)} min**, 95% CI [{f(d - tc * se, 2)}, {f(d + tc * se, 2)}] min.\n"
        f"- Cohen's d ≈ {f(d / sp, 2)} (a large effect).\n"
        f"- **Decision:** {verdict(welch.pvalue)} The improvement is statistically significant. The CI shows it is at least {f(d - tc * se, 1)} minutes, which is practically meaningful too."
    )
    fig, ax = new_fig(5.6, 3.0)
    _dots(ax, {"Before": before, "After": after}, [BLUE, ORANGE])
    ax.set_ylabel("Cycle time (min)")
    ax.set_title("Individual values with mean ± 95% CI")
    res.fig(to_svg(fig))
    return res


# ------------------------------------------------------------- paired t
@example("paired_t_sleep", "Paired t-test on real data: Student's 1908 sleep data")
def paired_t_sleep() -> ExampleResult:
    d1 = np.array([0.7, -1.6, -0.2, -1.2, -0.1, 3.4, 3.7, 0.8, 0.0, 2.0])
    d2 = np.array([1.9, 0.8, 1.1, 0.1, -0.1, 4.4, 5.5, 1.6, 4.6, 3.4])
    diff = d2 - d1
    t = stats.ttest_rel(d2, d1)
    wrong = stats.ttest_ind(d2, d1, equal_var=False)
    n = 10
    se = diff.std(ddof=1) / np.sqrt(n)
    tc = stats.t.ppf(0.975, n - 1)
    rows = [[i + 1, f(a, 1), f(b, 1), f(c, 1)] for i, (a, b, c) in enumerate(zip(d1, d2, diff))]
    res = ExampleResult("Paired t-test on real data: Student's 1908 sleep data")
    res.md("**Real published data:** extra hours of sleep for 10 patients, each given two soporific drugs (Cushny & Peebles, 1905). Student used these data in the 1908 paper that introduced the t-test, and they are distributed with R as `datasets::sleep`.")
    res.md(md_table(["Patient", "Drug 1", "Drug 2", "Difference (2 − 1)"], rows, "rrrr"))
    res.md(md_table(["Analysis", "Result"], [
        ["Mean difference d̄", f"{f(diff.mean(), 2)} h"],
        ["s of differences", f"{f(diff.std(ddof=1), 3)} h"],
        ["t = d̄ / (s_d/√n)", f"{f(diff.mean(), 2)} / {f(se, 4)} = **{f(t.statistic, 3)}** (df = 9)"],
        ["p-value (two-sided)", f"**{p_fmt(t.pvalue)}**"],
        ["95% CI of the mean difference", f"[{f(diff.mean() - tc * se, 2)}, {f(diff.mean() + tc * se, 2)}] h"],
        ["Wrong analysis: 2-sample Welch t (ignoring pairing)", f"t = {f(wrong.statistic, 3)}, p = {p_fmt(wrong.pvalue)}: *not significant*"],
    ], "lr"))
    res.md("**Lesson:** the patients differ a lot from each other (person-to-person variation), but each patient's response to drug 2 vs drug 1 is consistent. Pairing removes the between-patient variation, and the effect becomes clear (p ≈ 0.003). Treated as independent samples, the same data would wrongly suggest no difference.")
    fig, ax = new_fig(5.8, 3.1)
    for a, b in zip(d1, d2):
        ax.plot([0, 1], [a, b], color=BLUE if b > a else MUTED, lw=1.4, marker="o", ms=4.5)
    ax.set_xticks([0, 1])
    ax.set_xticklabels(["Drug 1", "Drug 2"])
    ax.set_xlim(-0.4, 1.4)
    ax.set_ylabel("Extra sleep (hours)")
    ax.set_title("9 of 10 patients slept longer on drug 2 (1 tie)")
    res.fig(to_svg(fig))
    return res


# ----------------------------------------------------------- variance tests
@example("variance_tests", "Comparing variances: F-test, Bartlett and Levene, and their robustness")
def variance_tests() -> ExampleResult:
    rng = np.random.default_rng(10)
    a = rng.normal(25.0, 0.010, 20)
    b = rng.normal(25.0, 0.016, 20)
    F = b.var(ddof=1) / a.var(ddof=1)
    pF = 2 * min(stats.f.sf(F, 19, 19), stats.f.cdf(F, 19, 19))
    bart = stats.bartlett(a, b)
    lev = stats.levene(a, b, center="median")
    res = ExampleResult("Comparing variances: F-test, Bartlett and Levene, and their robustness")
    res.md("Diameters from two machines, 20 parts each (normal data, illustrative): machine A σ_true = 10 µm, machine B σ_true = 16 µm.")
    res.md(md_table(["", "Machine A", "Machine B"], [["s (µm)", f(a.std(ddof=1) * 1000, 2), f(b.std(ddof=1) * 1000, 2)]], "lrr"))
    res.md(md_table(["Test", "Statistic", "p-value"], [
        ["F-test (s²_B / s²_A, df 19, 19)", f"F = {f(F, 3)}", p_fmt(pF)],
        ["Bartlett", f"χ² = {f(bart.statistic, 3)}", p_fmt(bart.pvalue)],
        ["Levene (Brown-Forsythe, median)", f"W = {f(lev.statistic, 3)}", p_fmt(lev.pvalue)]], "lrr"))
    sims = 2000
    fa = {"F-test": 0, "Bartlett": 0, "Levene": 0}
    for _ in range(sims):
        x = rng.standard_t(3, 20)
        y = rng.standard_t(3, 20)
        Fs = y.var(ddof=1) / x.var(ddof=1)
        fa["F-test"] += 2 * min(stats.f.sf(Fs, 19, 19), stats.f.cdf(Fs, 19, 19)) < 0.05
        fa["Bartlett"] += stats.bartlett(x, y).pvalue < 0.05
        fa["Levene"] += stats.levene(x, y, center="median").pvalue < 0.05
    res.md(f"**Robustness check by simulation:** {sims:,} pairs of samples (n = 20) are drawn from the *same* heavy-tailed distribution (t with 3 df), so H₀ is true and a good test should reject about 5% of the time:")
    res.md(md_table(["Test", "False-alarm rate (should be ≈ 5%)"], [[k, f"{v / sims:.1%}"] for k, v in fa.items()], "lr"))
    res.md("**Lesson:** the F-test and Bartlett's test are excellent for truly normal data, but give many false alarms with heavy tails or outliers. Levene / Brown-Forsythe keeps its error rate, which is why software uses it as the default.")
    fig, ax = new_fig(5.6, 2.9)
    _dots(ax, {"Machine A": (a - 25) * 1000, "Machine B": (b - 25) * 1000}, [BLUE, ORANGE])
    ax.set_ylabel("Deviation from 25 mm (µm)")
    ax.set_title("Machine B is visibly less consistent")
    res.fig(to_svg(fig))
    return res


# ------------------------------------------------------------ two-proportion
@example("two_proportion_semmelweis", "Two-proportion test on real data: Semmelweis's two clinics (1841–1846)")
def two_proportion_semmelweis() -> ExampleResult:
    years = [1841, 1842, 1843, 1844, 1845, 1846]
    b1 = [3036, 3287, 3060, 3157, 3492, 4010]
    d1 = [237, 518, 274, 260, 241, 459]
    b2 = [2442, 2659, 2739, 2956, 3241, 3754]
    d2 = [86, 202, 164, 68, 66, 105]
    n1, x1, n2, x2 = sum(b1), sum(d1), sum(b2), sum(d2)
    p1, p2 = x1 / n1, x2 / n2
    pp = (x1 + x2) / (n1 + n2)
    z = (p1 - p2) / np.sqrt(pp * (1 - pp) * (1 / n1 + 1 / n2))
    se = np.sqrt(p1 * (1 - p1) / n1 + p2 * (1 - p2) / n2)
    chi2, pchi, _, _ = stats.chi2_contingency([[x1, n1 - x1], [x2, n2 - x2]], correction=False)
    rows = [[y, a, b_, f"{b_ / a:.1%}", c, d_, f"{d_ / c:.1%}"] for y, a, b_, c, d_ in zip(years, b1, d1, b2, d2)]
    rows.append(["**Total**", f(n1), f(x1), f"**{p1:.2%}**", f(n2), f(x2), f"**{p2:.2%}**"])
    res = ExampleResult("Two-proportion test on real data: Semmelweis's two clinics (1841–1846)")
    res.md("**Real historical data** (births and maternal deaths, Vienna General Hospital, as commonly tabulated from Semmelweis's 1861 book):")
    res.md(md_table(["Year", "1st clinic births", "Deaths", "Rate", "2nd clinic births", "Deaths", "Rate"], rows, "lrrrrrr"))
    res.md(md_table(["Analysis", "Result"], [
        ["H₀: p₁ = p₂ vs H₁: p₁ ≠ p₂", "two-proportion z-test"],
        ["Pooled proportion p̄", f"({x1:,} + {x2:,}) / ({n1:,} + {n2:,}) = {f(pp, 5)}"],
        ["z = (p̂₁ − p̂₂) / √(p̄(1 − p̄)(1/n₁ + 1/n₂))", f"**{f(z, 2)}**"],
        ["p-value", f"**{p_fmt(2 * stats.norm.sf(abs(z)))}** (χ² = {f(chi2, 1)} = z²)"],
        ["Difference and 95% CI", f"{(p1 - p2) * 100:.2f} points [{(p1 - p2 - 1.96 * se) * 100:.2f}, {(p1 - p2 + 1.96 * se) * 100:.2f}]"],
        ["Relative risk p₁ / p₂", f"**{f(p1 / p2, 2)}×**"],
    ], "lr"))
    res.md("The difference is overwhelmingly significant (z ≈ 23) **and** huge in practical terms: mothers in the physicians' clinic died at about 2.6 times the rate. The statistics were clear long before the medical establishment accepted the cause.")
    fig, ax = new_fig(6.2, 3.0)
    ax.plot(years, [b / a * 100 for a, b in zip(b1, d1)], color=BLUE, marker="o", lw=1.8, label="1st clinic (physicians & students)")
    ax.plot(years, [d / c * 100 for c, d in zip(b2, d2)], color=ORANGE, marker="o", lw=1.8, label="2nd clinic (midwives)")
    ax.set_ylabel("Maternal mortality (%)")
    ax.set_ylim(0, 18)
    ax.set_title("Childbed-fever mortality by clinic, 1841–1846")
    ax.legend(loc="upper right")
    res.fig(to_svg(fig))
    return res


# ------------------------------------------------------------- one-way ANOVA
@example("one_way_anova_plants", "One-way ANOVA with Tukey comparisons on a real dataset (PlantGrowth)")
def one_way_anova_plants() -> ExampleResult:
    g = {
        "ctrl": [4.17, 5.58, 5.18, 6.11, 4.50, 4.61, 5.17, 4.53, 5.33, 5.14],
        "trt1": [4.81, 4.17, 4.41, 3.59, 5.87, 3.83, 6.03, 4.89, 4.32, 4.69],
        "trt2": [6.31, 5.12, 5.54, 5.50, 5.37, 5.29, 4.92, 6.15, 5.80, 5.26],
    }
    allv = np.concatenate(list(g.values()))
    grand = allv.mean()
    ssb = sum(len(v) * (np.mean(v) - grand) ** 2 for v in g.values())
    ssw = sum(((np.array(v) - np.mean(v)) ** 2).sum() for v in g.values())
    k, N = 3, 30
    msb, msw = ssb / (k - 1), ssw / (N - k)
    Fv = msb / msw
    p = stats.f.sf(Fv, k - 1, N - k)
    lev = stats.levene(*g.values(), center="median")
    resid = np.concatenate([np.array(v) - np.mean(v) for v in g.values()])
    sw = stats.shapiro(resid)
    tk = pairwise_tukeyhsd(allv, np.repeat(list(g.keys()), 10))
    tk_rows = [[r[0], r[1], f(float(r[2]), 3), f(float(r[3]), 4), f(float(r[4]), 3), f(float(r[5]), 3), "**yes**" if r[6] else "no"] for r in tk.summary().data[1:]]
    res = ExampleResult("One-way ANOVA with Tukey comparisons on a real dataset (PlantGrowth)")
    res.md("**Real published data:** dried plant weights under a control and two treatments, 10 plants each (Dobson, 1983; distributed with R as `datasets::PlantGrowth`). The same logic applies to comparing 3+ machines, suppliers or methods.")
    res.md(md_table(["Group", "n", "Mean", "s"], [[k_, 10, f(np.mean(v), 3), f(np.std(v, ddof=1), 3)] for k_, v in g.items()], "lrrr"))
    res.md(md_table(["Source", "SS", "df", "MS", "F", "p"], [
        ["Between groups (treatment)", f(ssb, 4), k - 1, f(msb, 4), f"**{f(Fv, 3)}**", f"**{p_fmt(p)}**"],
        ["Within groups (error)", f(ssw, 4), N - k, f(msw, 4), "", ""],
        ["Total", f(ssb + ssw, 4), N - 1, "", "", ""]], "lrrrrr"))
    res.md(f"η² = SS_between / SS_total = {f(ssb / (ssb + ssw), 3)} · Levene {p_eq(lev.pvalue)} (variances OK) · Shapiro-Wilk on residuals {p_eq(sw.pvalue)} (normality OK).")
    res.md("**Tukey HSD pairwise comparisons** (family-wise α = 0.05):")
    res.md(md_table(["Group 1", "Group 2", "Mean diff", "p-adj", "Lower", "Upper", "Significant"], tk_rows, "llrrrrl"))
    res.md(f"**Conclusion:** the means differ ({p_eq(p)}), but only **trt2 vs trt1** is significant after Tukey adjustment. Neither treatment differs significantly from the control.")
    fig, ax = new_fig(5.8, 3.0)
    _dots(ax, {k_: v for k_, v in g.items()}, [BLUE, BLUE, BLUE])
    ax.set_ylabel("Dried weight")
    ax.set_title("Individual values with mean ± 95% CI")
    res.fig(to_svg(fig))
    return res


# ------------------------------------------------------------- two-way ANOVA
@example("two_way_anova", "Two-way ANOVA with interaction: adhesive strength vs cure temperature × primer")
def two_way_anova() -> ExampleResult:
    rng = np.random.default_rng(22)
    temps = [120, 140, 160]
    means = {("P1", 120): 22.0, ("P1", 140): 26.0, ("P1", 160): 29.0, ("P2", 120): 24.0, ("P2", 140): 25.0, ("P2", 160): 25.5}
    rec = [(pr, t, means[(pr, t)] + rng.normal(0, 1.2)) for pr in ("P1", "P2") for t in temps for _ in range(4)]
    df = pd.DataFrame(rec, columns=["primer", "temp", "y"])
    fit = smf.ols("y ~ C(primer) * C(temp)", df).fit()
    a = anova_lm(fit, typ=2)
    names = {"C(primer)": "Primer", "C(temp)": "Cure temperature", "C(primer):C(temp)": "Primer × Temperature", "Residual": "Error"}
    rows = []
    for idx, r in a.iterrows():
        rows.append([names[idx], int(r["df"]), f(r["sum_sq"], 2), f(r["sum_sq"] / r["df"], 2), "" if np.isnan(r["F"]) else f(r["F"], 2), "" if np.isnan(r["PR(>F)"]) else p_fmt(r["PR(>F)"])])
    cell = df.groupby(["primer", "temp"]).y.mean().unstack()
    res = ExampleResult("Two-way ANOVA with interaction: adhesive strength vs cure temperature × primer")
    res.md("Bond strength (MPa) for 2 primers × 3 cure temperatures, 4 replicates per cell, in random order (24 runs, illustrative data, seed 22).")
    res.md(md_table(["Source", "df", "SS", "MS", "F", "p"], rows, "lrrrrr"))
    res.md("Cell means (MPa):")
    res.md(md_table(["Primer"] + [f"{t} °C" for t in temps], [[pr] + [f(cell.loc[pr, t], 2) for t in temps] for pr in ("P1", "P2")], "lrrr"))
    pint = a.loc["C(primer):C(temp)", "PR(>F)"]
    res.md(f"**Interpretation:** the **interaction is significant** ({p_eq(pint)}). The effect of temperature depends on the primer: P1 gains strongly from a hotter cure, while P2 hardly changes. Do not read the main effects alone. **Decision:** with P1, cure at 160 °C (best strength). If energy cost matters, P2 at 120–140 °C is a robust alternative that is insensitive to temperature, a robust-design insight.")
    fig, ax = new_fig(5.8, 3.0)
    for pr, col in (("P1", BLUE), ("P2", ORANGE)):
        ax.plot(temps, cell.loc[pr].values, marker="o", lw=1.8, color=col, label=f"Primer {pr}")
    ax.set_xticks(temps)
    ax.set_xlabel("Cure temperature (°C)")
    ax.set_ylabel("Mean bond strength (MPa)")
    ax.set_title("Interaction plot: non-parallel lines mean interaction")
    ax.legend()
    res.fig(to_svg(fig))
    return res


# ------------------------------------------------------------- chi-square GOF
@example("chi_square_gof", "Chi-square goodness-of-fit: are defects spread evenly across weekdays?")
def chi_square_gof() -> ExampleResult:
    days = ["Mon", "Tue", "Wed", "Thu", "Fri"]
    obs = np.array([38, 22, 21, 24, 35])
    exp = np.full(5, obs.sum() / 5)
    chi2, p = stats.chisquare(obs, exp)
    rows = [[d, o, f(e, 1), f((o - e) ** 2 / e, 2)] for d, o, e in zip(days, obs, exp)]
    rows.append(["**Total**", obs.sum(), f(exp.sum(), 0), f"**{f(chi2, 2)}**"])
    res = ExampleResult("Chi-square goodness-of-fit: are defects spread evenly across weekdays?")
    res.md(f"Defects logged over 4 weeks by day of the week ({obs.sum()} defects). H₀: defects are equally likely on every day (expected {exp[0]:.0f} per day).")
    res.md(md_table(["Day", "Observed O", "Expected E", "(O − E)²/E"], rows, "lrrr"))
    res.md(
        f"χ² = **{f(chi2, 2)}** with df = 5 − 1 = 4; critical value χ²₀.₀₅,₄ = {f(stats.chi2.ppf(0.95, 4), 2)}; **{p_eq(p)}**. "
        f"{verdict(p)} Monday and Friday look high, but with this sample the pattern could still be chance. Collect more weeks before acting, "
        "or test a specific prior hypothesis, such as start-of-week setups."
    )
    fig, ax = new_fig(5.6, 2.8)
    x = np.arange(5)
    ax.bar(x, obs, color=BLUE, width=0.6, label="Observed")
    ax.axhline(exp[0], color=INK_2, lw=1.1)
    label_end(ax, None, exp[0], "Expected 28")
    ax.set_xticks(x)
    ax.set_xticklabels(days)
    ax.set_ylabel("Defects")
    ax.set_title("Observed defects by weekday vs uniform expectation")
    res.fig(to_svg(fig))
    return res


# ------------------------------------------------------- chi-square independence
@example("chi_square_independence", "Chi-square test of independence: is the defect type related to the shift?")
def chi_square_independence() -> ExampleResult:
    obs = np.array([[45, 12, 23], [52, 28, 20], [33, 41, 26]])
    shifts, types = ["Shift A", "Shift B", "Shift C"], ["Scratch", "Dent", "Stain"]
    chi2, p, dof, exp = stats.chi2_contingency(obs, correction=False)
    contrib = (obs - exp) ** 2 / exp
    stdres = (obs - exp) / np.sqrt(exp * (1 - obs.sum(1, keepdims=True) / obs.sum()) * (1 - obs.sum(0, keepdims=True) / obs.sum()))
    rows = []
    for i, s in enumerate(shifts):
        rows.append([s] + [f"{obs[i, j]} ({f(exp[i, j], 1)})" for j in range(3)] + [obs[i].sum()])
    res = ExampleResult("Chi-square test of independence: is the defect type related to the shift?")
    res.md("Observed counts, with expected counts under independence in brackets [E = row total × column total ÷ N]:")
    res.md(md_table(["", *types, "Total"], rows + [["Total", *[obs[:, j].sum() for j in range(3)], obs.sum()]], "lrrrr"))
    res.md(f"χ² = **{f(chi2, 2)}**, df = (3 − 1)(3 − 1) = {dof}, **{p_eq(p)}**. Defect type and shift are **associated**.")
    res.md("Which cells drive it? Cell contributions (O − E)²/E, and adjusted standardized residuals (|r| > 2 is notable):")
    res.md(md_table(["", *types], [[s] + [f"{f(contrib[i, j], 2)} ({f(stdres[i, j], 2)})" for j in range(3)] for i, s in enumerate(shifts)], "lrrr"))
    res.md("**Finding:** Shift C has far more **dents** than expected (the largest residual) and Shift A fewer. Investigate handling or equipment specific to shift C, such as a different forklift team or a different rack. Next step: go to the gemba with the data.")
    fig, ax = new_fig(6.2, 2.8)
    pct = obs / obs.sum(1, keepdims=True) * 100
    left = np.zeros(3)
    for j, (t, col) in enumerate(zip(types, (BLUE, ORANGE, AQUA))):
        ax.barh(shifts, pct[:, j], left=left, color=col, label=t, edgecolor=SURFACE, lw=2, height=0.55)
        for i in range(3):
            ax.text(left[i] + pct[i, j] / 2, i, f"{pct[i, j]:.0f}%", ha="center", va="center", color="white", fontsize=8.5, fontweight="bold")
        left += pct[:, j]
    ax.invert_yaxis()
    ax.set_xlim(0, 100)
    ax.set_xlabel("Share of each shift's defects (%)")
    ax.set_title("Defect mix by shift: Shift C is dent-heavy")
    ax.legend(ncol=3, loc="lower center", bbox_to_anchor=(0.5, -0.45))
    res.fig(to_svg(fig))
    return res


# ------------------------------------------------------------- normality
@example("normality_ad", "Normality testing: Anderson-Darling, Shapiro-Wilk and probability plots")
def normality_ad() -> ExampleResult:
    rng = np.random.default_rng(1952)
    a = rng.normal(10, 1, 50)
    b = rng.lognormal(np.log(8), 0.65, 50)
    rows = []
    for name, x in (("Fill weights (normal process)", a), ("Repair times (skewed process)", b)):
        ad, pad = normal_ad(x)
        sw = stats.shapiro(x)
        rows.append([name, f(ad, 3), p_fmt(pad), f(sw.statistic, 4), p_fmt(sw.pvalue), "consistent with normal" if pad > 0.05 else "**not normal**"])
    res = ExampleResult("Normality testing: Anderson-Darling, Shapiro-Wilk and probability plots")
    res.md("Two samples of n = 50 (illustrative): one from a normal process, one from a right-skewed (lognormal) process.")
    res.md(md_table(["Data", "AD A²", "AD p", "Shapiro W", "SW p", "Conclusion"], rows, "lrrrrl"))
    res.md("H₀ in both tests is that the data are normal: a small p-value rejects normality. Always look at the **probability plot** as well. The curvature of the skewed data shows *how* it departs from normality (right skew), which matters more than the p-value. With small samples, tests can miss real non-normality; with very large samples, they flag trivial departures.")
    fig, axes = new_fig(7.4, 3.0, 1, 2)
    for ax, (name, x), col in zip(axes, (("Normal process", a), ("Skewed process", b)), (BLUE, ORANGE)):
        (osm, osr), (slope, inter, _) = stats.probplot(x, dist="norm")
        ax.plot(osm, osr, "o", color=col, ms=4)
        ax.plot(osm, slope * osm + inter, color=INK_2, lw=1.1)
        ax.set_title(name)
        ax.set_xlabel("Theoretical normal quantile")
        ax.set_ylabel("Ordered data")
    res.fig(to_svg(fig, "Points following the straight line suggest normality; the right panel bends upward (right skew)."))
    return res


# ------------------------------------------------------------ nonparametric
@example("nonparametric_suite", "Parametric vs nonparametric tests on skewed loan-processing times")
def nonparametric_suite() -> ExampleResult:
    rng = np.random.default_rng(404)
    meds = {"Branch A": 4.0, "Branch B": 4.6, "Branch C": 6.2}
    data = {k: np.round(rng.lognormal(np.log(m), 0.55, 18), 1) for k, m in meds.items()}
    an = stats.f_oneway(*data.values())
    kw = stats.kruskal(*data.values())
    mood = stats.median_test(*data.values())
    mw = stats.mannwhitneyu(data["Branch A"], data["Branch C"], alternative="two-sided")
    wt = stats.ttest_ind(data["Branch A"], data["Branch C"], equal_var=False)
    rows = [[k, len(v), f(np.median(v), 2), f(v.mean(), 2), f(stats.skew(v), 2)] for k, v in data.items()]
    res = ExampleResult("Parametric vs nonparametric tests on skewed loan-processing times")
    res.md("Loan processing times (days) from three branches, 18 applications each. Times are right-skewed (illustrative lognormal data, seed 404).")
    res.md(md_table(["Branch", "n", "Median", "Mean", "Skewness"], rows, "lrrrr"))
    res.md(md_table(["Question", "Parametric test", "Nonparametric test"], [
        ["Do the 3 branches differ?", f"One-way ANOVA: F = {f(an.statistic, 2)}, {p_eq(an.pvalue)}", f"Kruskal-Wallis: H = {f(kw.statistic, 2)}, {p_eq(kw.pvalue)}<br>Mood's median: χ² = {f(mood.statistic, 2)}, {p_eq(mood.pvalue)}"],
        ["Do A and C differ?", f"Welch t: t = {f(wt.statistic, 2)}, {p_eq(wt.pvalue)}", f"Mann-Whitney: U = {f(mw.statistic, 0)}, {p_eq(mw.pvalue)}"],
    ], "lll"))
    res.md("**Reading the results:** the rank-based tests use only the order of the observations, so the long right tails do not dominate them. When the parametric and nonparametric conclusions agree, you can be confident. When they disagree on skewed data, trust the nonparametric test (or transform the data). Report **medians** for skewed time data.")
    fig, ax = new_fig(5.8, 3.0)
    _dots(ax, data, [BLUE, BLUE, BLUE])
    ax.set_ylabel("Processing time (days)")
    ax.set_title("Skewed data by branch (mean ± 95% CI shown)")
    res.fig(to_svg(fig))
    return res
