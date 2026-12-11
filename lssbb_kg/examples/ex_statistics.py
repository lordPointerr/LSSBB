"""Computed examples: descriptive statistics, graphs, probability and distributions."""
from __future__ import annotations

import numpy as np
from scipy import stats

from . import ExampleResult, example
from ._common import (
    AQUA, AXIS, BLUE, CRITICAL, INK_2, LIMIT, MUTED, ORANGE, SURFACE, data_block, f, label_end, md_table,
    new_fig, p_fmt, to_svg,
)


# ------------------------------------------------------------ descriptive
@example("descriptive_stats_handle_time", "Descriptive statistics of call handle times, step by step")
def descriptive_stats_handle_time() -> ExampleResult:
    x = np.array([4.2, 5.1, 6.3, 5.8, 4.9, 7.4, 5.5, 6.1, 12.6, 5.2, 4.7, 6.0])
    n = len(x)
    mean = x.mean()
    dev = x - mean
    ss = (dev ** 2).sum()
    var = ss / (n - 1)
    sd = np.sqrt(var)
    q1, med, q3 = np.percentile(x, [25, 50, 75])
    iqr = q3 - q1
    se = sd / np.sqrt(n)
    tcrit = stats.t.ppf(0.975, n - 1)
    rows = [[i + 1, f(v, 1), f(d, 3), f(d * d, 3)] for i, (v, d) in enumerate(zip(x, dev))]
    rows.append(["**Σ**", f(x.sum(), 1), f(dev.sum(), 3), f"**{f(ss, 3)}**"])
    res = ExampleResult("Descriptive statistics of call handle times, step by step")
    res.md("Twelve call handle times (minutes), illustrative data:")
    res.md(data_block(x, 12, 1))
    res.md("**Step 1: the mean.** x̄ = Σx / n = " + f"{f(x.sum(), 1)} / {n} = **{f(mean, 3)}** min. **Step 2: deviations and squared deviations:**")
    res.md(md_table(["i", "xᵢ", "xᵢ − x̄", "(xᵢ − x̄)²"], rows, "rrrr"))
    stats_rows = [
        ["Mean x̄", f(mean, 3)], ["Median", f(med, 3)], ["Mode", "none (all values distinct)"],
        ["Range (max − min)", f"{f(x.max(), 1)} − {f(x.min(), 1)} = {f(np.ptp(x), 1)}"],
        ["Variance s² = Σ(x − x̄)²/(n − 1)", f"{f(ss, 3)}/{n - 1} = {f(var, 3)}"],
        ["Standard deviation s", f(sd, 3)], ["Coefficient of variation", f"{sd / mean * 100:.1f}%"],
        ["Q1 / Q3 (linear interpolation)", f"{f(q1, 3)} / {f(q3, 3)}"], ["IQR", f(iqr, 3)],
        ["Upper fence Q3 + 1.5·IQR", f(q3 + 1.5 * iqr, 3)],
        ["Skewness (sample, bias-corrected)", f(stats.skew(x, bias=False), 2)],
        ["Excess kurtosis (sample)", f(stats.kurtosis(x, bias=False), 2)],
        ["Standard error of the mean s/√n", f(se, 3)],
        [f"95% CI for μ: x̄ ± t(0.975, {n - 1})·SE", f"{f(mean, 2)} ± {f(tcrit, 3)} × {f(se, 3)} = [{f(mean - tcrit * se, 2)}, {f(mean + tcrit * se, 2)}]"],
    ]
    res.md("**Step 3: summary statistics:**")
    res.md(md_table(["Statistic", "Value"], stats_rows, "lr"))
    xo = x[x != 12.6]
    res.md(
        f"**Interpretation:** the 12.6-minute call lies above the upper fence ({f(q3 + 1.5 * iqr, 2)}), so it is a potential outlier. "
        f"It pulls the mean ({f(mean, 2)}) well above the median ({f(med, 2)}) and creates strong right skew. Without it, the mean is "
        f"{f(xo.mean(), 2)} and s is {f(xo.std(ddof=1), 2)}. **Investigate it before deleting it.** For example, was it an escalated "
        "complaint call? For skewed time data, report the median and percentiles alongside the mean."
    )
    return res


# ------------------------------------------------------ histogram & box plot
@example("histogram_boxplot", "Histogram and box plots: fill weights from three filling heads")
def histogram_boxplot() -> ExampleResult:
    rng = np.random.default_rng(2024)
    heads = {"Head A": (502.0, 1.2), "Head B": (501.8, 1.3), "Head C": (503.4, 1.5)}
    data = {h: rng.normal(m, s, 80) for h, (m, s) in heads.items()}
    allx = np.concatenate(list(data.values()))
    lsl, usl = 498.0, 506.0
    rows = []
    for h, v in data.items():
        rows.append([h, len(v), f(v.mean(), 2), f(np.median(v), 2), f(v.std(ddof=1), 2), f(v.min(), 1), f(v.max(), 1), int(((v < lsl) | (v > usl)).sum())])
    rows.append(["All", len(allx), f(allx.mean(), 2), f(np.median(allx), 2), f(allx.std(ddof=1), 2), f(allx.min(), 1), f(allx.max(), 1), int(((allx < lsl) | (allx > usl)).sum())])
    f_stat, p = stats.f_oneway(*data.values())
    res = ExampleResult("Histogram and box plots: fill weights from three filling heads")
    res.md(f"Illustrative data: 80 bottles from each of 3 filling heads (target 502 g, specification {lsl:.0f}–{usl:.0f} g).")
    res.md(md_table(["Group", "n", "Mean", "Median", "s", "Min", "Max", "Out of spec"], rows, "lrrrrrrr"))
    res.md(
        "The combined histogram looks roughly bell-shaped but slightly right-heavy. Only the **stratified box plots** reveal that head C runs about 1.5 g high, "
        f"which uses up most of the upper tolerance. One-way ANOVA confirms the difference (F = {f(f_stat, 1)}, p {('= ' + p_fmt(p)) if p >= 1e-4 else p_fmt(p)}). "
        "Action: re-centre head C. A histogram alone hides the stratification."
    )
    fig, (ax1, ax2) = new_fig(7.4, 3.2, 1, 2, gridspec_kw={"width_ratios": [1.3, 1]})
    ax1.hist(allx, bins=18, color=BLUE, edgecolor=SURFACE, linewidth=1.2)
    for v, lab in ((lsl, "LSL"), (usl, "USL")):
        ax1.axvline(v, color=LIMIT, lw=1.0, ls=(0, (4, 3)))
        ax1.text(v, ax1.get_ylim()[1] * 0.95, f" {lab}", color=INK_2, fontsize=8.5, va="top")
    ax1.axvline(502, color=INK_2, lw=1.0)
    ax1.set_xlabel("Fill weight (g)")
    ax1.set_ylabel("Count")
    ax1.set_title("All heads combined")
    bp = ax2.boxplot(list(data.values()), tick_labels=list(data.keys()), widths=0.45, patch_artist=True,
                     medianprops=dict(color="white", lw=1.6), whiskerprops=dict(color=INK_2), capprops=dict(color=INK_2),
                     flierprops=dict(marker="o", markersize=4, markerfacecolor=MUTED, markeredgecolor="none"))
    for b in bp["boxes"]:
        b.set_facecolor(BLUE)
        b.set_edgecolor(BLUE)
    for v in (lsl, usl):
        ax2.axhline(v, color=LIMIT, lw=1.0, ls=(0, (4, 3)))
    ax2.set_ylabel("Fill weight (g)")
    ax2.set_title("Stratified by head")
    res.fig(to_svg(fig))
    return res


# ---------------------------------------------------------------- run chart
@example("run_chart_example", "Run chart with run rules and a runs test")
def run_chart_example() -> ExampleResult:
    rng = np.random.default_rng(31)
    y = np.concatenate([rng.normal(42, 3, 18), rng.normal(36.5, 3, 12)]).round(1)
    med = float(np.median(y))
    side = np.sign(y - med)
    s = side[side != 0]
    runs = 1 + int(np.sum(s[1:] != s[:-1]))
    n1, n2 = int((s > 0).sum()), int((s < 0).sum())
    mu_r = 2 * n1 * n2 / (n1 + n2) + 1
    var_r = 2 * n1 * n2 * (2 * n1 * n2 - n1 - n2) / ((n1 + n2) ** 2 * (n1 + n2 - 1))
    z = (runs - mu_r) / np.sqrt(var_r)
    p_cluster = stats.norm.cdf(z)
    longest, cur, start_best, start = 1, 1, 0, 0
    for i in range(1, len(s)):
        if s[i] == s[i - 1]:
            cur += 1
            if cur > longest:
                longest, start_best = cur, start
        else:
            cur, start = 1, i
    res = ExampleResult("Run chart with run rules and a runs test")
    res.md("Thirty days of average order-processing time (minutes). A new intake form was introduced on day 19 (illustrative data):")
    res.md(data_block(y, 10, 1))
    res.md(md_table(["Statistic", "Value"], [
        ["Median (centre line)", f(med, 2)], ["Points above / below median", f"{n1} / {n2}"],
        ["Number of runs observed", runs], ["Expected runs if random", f(mu_r, 1)],
        ["Runs test Z", f(z, 2)], ["P(this few runs by chance), one-sided", p_fmt(p_cluster)],
        ["Longest run on one side of the median", longest],
    ], "lr"))
    res.md(
        f"**Verdict:** far fewer runs than expected (p = {p_fmt(p_cluster)}) and a run of {longest} points on one side of the median (a shift needs ≥ 6) "
        "indicate a **non-random shift**. It coincides with the new form on day 19. Confirm it with a before/after test and switch to a control chart once enough stable data exist."
    )
    fig, ax = new_fig(7.0, 3.0)
    x = np.arange(1, len(y) + 1)
    ax.plot(x, y, color=BLUE, marker="o", ms=4.5, lw=1.4)
    ax.axhline(med, color=INK_2, lw=1.0)
    label_end(ax, None, med, f"Median {med:.1f}")
    ax.axvline(18.5, color=MUTED, lw=1.0)
    ax.text(18.7, ax.get_ylim()[1], "new intake form →", va="top", fontsize=8.5, color=INK_2)
    ax.set_xlim(0.3, len(y) + 0.7)
    ax.set_xlabel("Day")
    ax.set_ylabel("Avg processing time (min)")
    ax.set_title("Run chart: a sustained shift below the median after day 18")
    res.fig(to_svg(fig))
    return res


# ------------------------------------------------------------------ Pareto
@example("pareto_complaints", "Pareto analysis of customer complaints: by count vs by cost")
def pareto_complaints() -> ExampleResult:
    cats = {"Late delivery": (142, 35), "Wrong item shipped": (61, 120), "Damaged in transit": (48, 180),
            "Billing error": (37, 60), "Missing parts": (22, 90), "Rude service": (9, 50), "Other": (14, 40)}

    def pareto(values: dict):
        items = sorted(((k, v) for k, v in values.items() if k != "Other"), key=lambda kv: -kv[1])
        items.append(("Other", values["Other"]))
        tot = sum(v for _, v in items)
        cum = np.cumsum([v for _, v in items]) / tot * 100
        return items, tot, cum

    by_count, tc, cc = pareto({k: v[0] for k, v in cats.items()})
    by_cost, tk, ck = pareto({k: v[0] * v[1] for k, v in cats.items()})
    rows = []
    for (k, v), c in zip(by_count, cc):
        rows.append([k, v, f"${cats[k][1]}", f"{v / tc * 100:.1f}%", f"{c:.1f}%", f"${v * cats[k][1]:,}"])
    res = ExampleResult("Pareto analysis of customer complaints: by count vs by cost")
    res.md(f"Illustrative data: {tc} complaints in one quarter, with the estimated cost to resolve each type.")
    res.md(md_table(["Category", "Count", "Cost each", "% of count", "Cumulative %", "Total cost"], rows, "lrrrrr"))
    res.md(
        f"- **By count**, late delivery dominates ({by_count[0][1] / tc * 100:.0f}% of complaints), and the top 3 make up {cc[2]:.0f}%.\n"
        f"- **By cost**, the order changes: *{by_cost[0][0]}* and *{by_cost[1][0]}* lead, and together account for {ck[1]:.0f}% of the ${tk:,} total.\n"
        "- **Decision:** choose the Pareto that matches the goal (customer experience vs cost) and drill down into the top bars (stratify by carrier, warehouse, product)."
    )
    fig, axes = new_fig(7.6, 3.3, 1, 2)
    for ax, (items, tot, cum), title in ((axes[0], (by_count, tc, cc), "By number of complaints"), (axes[1], (by_cost, tk, ck), "By cost of complaints")):
        labels = [k for k, _ in items]
        pct = [v / tot * 100 for _, v in items]
        xs = np.arange(len(items))
        ax.bar(xs, pct, color=BLUE, width=0.78, edgecolor=SURFACE, linewidth=1.5)
        ax.plot(xs, cum, color=ORANGE, marker="o", ms=4, lw=1.6)
        ax.axhline(80, color=AXIS, lw=0.8)
        ax.set_ylim(0, 105)
        ax.set_xticks(xs)
        ax.set_xticklabels([l.replace(" ", "\n", 1) for l in labels], fontsize=7.2)
        ax.set_ylabel("% of total (bars) · cumulative % (line)")
        ax.set_title(title)
    res.fig(to_svg(fig, "Bars and cumulative line share one percentage axis (no dual axis). The ranking changes when complaints are weighted by cost."))
    return res


# ------------------------------------------------------------------- Bayes
@example("bayes_inspection", "Bayes' theorem: how reliable is a 'reject' from an inspection system?")
def bayes_inspection() -> ExampleResult:
    prev, sens, fa = 0.02, 0.95, 0.03
    n = 10_000
    bad = n * prev
    good = n - bad
    tp, fn = bad * sens, bad * (1 - sens)
    fp, tn = good * fa, good * (1 - fa)
    ppv = tp / (tp + fp)
    npv = tn / (tn + fn)
    res = ExampleResult("Bayes' theorem: how reliable is a 'reject' from an inspection system?")
    res.md(f"A vision system detects **{sens:.0%}** of defective parts (sensitivity) and falsely rejects **{fa:.0%}** of good parts. The process makes **{prev:.0%}** defectives. Out of {n:,} parts:")
    res.md(md_table(["", "Flagged (reject)", "Passed", "Total"], [
        ["Truly defective", f(tp, 0), f(fn, 0), f(bad, 0)], ["Truly good", f(fp, 0), f(tn, 0), f(good, 0)],
        ["Total", f(tp + fp, 0), f(fn + tn, 0), f(n, 0)]], "lrrr"))
    res.md(
        f"P(defective | flagged) = {f(tp, 0)} / {f(tp + fp, 0)} = **{ppv:.1%}**. By Bayes' theorem: (0.95 × 0.02) / (0.95 × 0.02 + 0.03 × 0.98).\n\n"
        f"Most rejected parts are actually good, because good parts vastly outnumber bad ones. P(good | passed) = **{npv:.2%}**. "
        "**Implications:** re-inspect rejects before scrapping them, tighten false-alarm rates, and above all reduce the defect rate at the source."
    )
    fig, ax = new_fig(6.4, 3.0)
    pr = np.logspace(-3, np.log10(0.3), 200)
    for fa_i, col in ((0.01, BLUE), (0.03, ORANGE), (0.10, AQUA)):
        p = sens * pr / (sens * pr + fa_i * (1 - pr))
        ax.semilogx(pr * 100, p * 100, color=col, lw=1.8, label=f"False-alarm rate {fa_i:.0%}")
    ax.axvline(prev * 100, color=MUTED, lw=1.0)
    ax.plot(prev * 100, ppv * 100, "o", color=ORANGE, ms=6)
    ax.annotate(f"{ppv:.0%} at 2% defective", (prev * 100, ppv * 100), xytext=(8, -4), textcoords="offset points", fontsize=8.5, color=INK_2)
    ax.set_xlabel("Process defect rate (%, log scale)")
    ax.set_ylabel("P(defective | flagged) %")
    ax.set_title("Rare defects mean most alarms are false")
    ax.legend(loc="lower right")
    res.fig(to_svg(fig))
    return res


# ------------------------------------------------------- distributions gallery
@example("distributions_gallery", "Gallery of the probability distributions used in Lean Six Sigma")
def distributions_gallery() -> ExampleResult:
    fig, axes = new_fig(7.8, 4.6, 2, 4)
    ax = axes[0, 0]
    x = np.linspace(-4, 4, 300)
    ax.plot(x, stats.norm.pdf(x), color=BLUE, lw=1.6, label="Normal")
    ax.plot(x, stats.t.pdf(x, 3), color=ORANGE, lw=1.6, label="t (3 df)")
    ax.set_title("Normal vs t")
    ax.legend(fontsize=7)
    ax = axes[0, 1]
    x = np.linspace(0.01, 6, 300)
    for s, col in ((0.25, BLUE), (0.5, ORANGE), (1.0, AQUA)):
        ax.plot(x, stats.lognorm.pdf(x, s), color=col, lw=1.6, label=f"σ = {s}")
    ax.set_title("Lognormal")
    ax.legend(fontsize=7)
    ax = axes[0, 2]
    x = np.linspace(0, 5, 300)
    for lam, col in ((0.5, BLUE), (1.0, ORANGE), (2.0, AQUA)):
        ax.plot(x, stats.expon.pdf(x, scale=1 / lam), color=col, lw=1.6, label=f"λ = {lam}")
    ax.set_title("Exponential")
    ax.legend(fontsize=7)
    ax = axes[0, 3]
    x = np.linspace(0.01, 2.5, 300)
    for b, col in ((0.7, BLUE), (1.0, ORANGE), (3.5, AQUA)):
        ax.plot(x, stats.weibull_min.pdf(x, b), color=col, lw=1.6, label=f"β = {b}")
    ax.set_ylim(0, 2.0)
    ax.set_title("Weibull (η = 1)")
    ax.legend(fontsize=7)
    ax = axes[1, 0]
    k = np.arange(0, 9)
    ax.bar(k, stats.binom.pmf(k, 20, 0.1), color=BLUE, width=0.75)
    ax.set_title("Binomial (n = 20, p = 0.1)")
    ax = axes[1, 1]
    ax.bar(k, stats.poisson.pmf(k, 3), color=BLUE, width=0.75)
    ax.set_title("Poisson (λ = 3)")
    ax = axes[1, 2]
    x = np.linspace(0.01, 20, 300)
    for d, col in ((2, BLUE), (5, ORANGE), (10, AQUA)):
        ax.plot(x, stats.chi2.pdf(x, d), color=col, lw=1.6, label=f"{d} df")
    ax.set_title("Chi-square")
    ax.legend(fontsize=7)
    ax = axes[1, 3]
    x = np.linspace(0.01, 4, 300)
    for (d1, d2), col in (((5, 20), BLUE), ((10, 50), ORANGE)):
        ax.plot(x, stats.f.pdf(x, d1, d2), color=col, lw=1.6, label=f"F({d1}, {d2})")
    ax.set_title("F")
    ax.legend(fontsize=7)
    for a in axes.flat:
        a.tick_params(labelsize=7)
        a.title.set_fontsize(9)
    res = ExampleResult("Gallery of the probability distributions used in Lean Six Sigma")
    res.md("Shapes of the main distributions, drawn from their exact PDFs and PMFs:")
    res.fig(to_svg(fig, "Top: continuous models for measurements and lifetimes. Bottom: count models and the sampling distributions behind tests."))
    return res


# ------------------------------------------------------ normal probabilities
@example("normal_probabilities", "Normal probabilities: how many bottles are under- or over-filled?")
def normal_probabilities() -> ExampleResult:
    mu, sd, lsl, usl = 502.0, 1.5, 500.0, 506.0
    zl, zu = (lsl - mu) / sd, (usl - mu) / sd
    pl, pu = stats.norm.cdf(zl), stats.norm.sf(zu)
    mu2 = (lsl + usl) / 2
    pl2 = stats.norm.cdf((lsl - mu2) / sd)
    sd3 = 1.0
    p3 = 2 * stats.norm.cdf((lsl - mu2) / sd3)
    req_sd = (mu2 - lsl) / stats.norm.ppf(1 - 0.001)
    res = ExampleResult("Normal probabilities: how many bottles are under- or over-filled?")
    res.md(f"A filler runs at μ = {mu} g with σ = {sd} g (normal). Specification: {lsl:.0f}–{usl:.0f} g.")
    res.md(md_table(["Question", "Calculation", "Answer"], [
        ["P(underfill)", f"Z = ({lsl:.0f} − {mu:.0f})/{sd} = {f(zl, 3)} → Φ({f(zl, 3)})", f"**{pl:.2%}**"],
        ["P(overfill)", f"Z = ({usl:.0f} − {mu:.0f})/{sd} = {f(zu, 3)} → 1 − Φ({f(zu, 3)})", f"**{pu:.2%}**"],
        ["Total out of spec", "sum", f"**{pl + pu:.2%}** ({(pl + pu) * 1e6:,.0f} PPM)"],
        [f"Re-centre to μ = {mu2:.0f}", f"each tail Φ(−{(mu2 - lsl) / sd:.3f})", f"{2 * pl2:.2%} total"],
        [f"Re-centre and cut σ to {sd3}", "2 × Φ(−3)", f"{p3:.2%} total"],
        ["σ needed for ≤ 0.1% underfill at μ = 503", f"σ ≤ 3 / Φ⁻¹(0.999) = 3 / {f(stats.norm.ppf(0.999), 3)}", f"σ ≤ **{f(req_sd, 3)} g**"],
        ["1st percentile of fills (current)", f"μ + Φ⁻¹(0.01)·σ = {mu} − 2.326 × {sd}", f(mu + stats.norm.ppf(0.01) * sd, 2) + " g"],
    ], "lll"))
    res.md("**Lesson:** centring the process halves the defects at almost no cost. Reducing σ (a DMAIC project) is what makes it capable.")
    fig, ax = new_fig(6.6, 3.0)
    x = np.linspace(496, 509, 500)
    y1 = stats.norm.pdf(x, mu, sd)
    ax.plot(x, y1, color=BLUE, lw=1.8, label=f"Current: μ = {mu:.0f}, σ = {sd}")
    ax.fill_between(x, y1, where=(x < lsl) | (x > usl), color=BLUE, alpha=0.25, lw=0)
    ax.plot(x, stats.norm.pdf(x, mu2, sd3), color=ORANGE, lw=1.8, label=f"Improved: μ = {mu2:.0f}, σ = {sd3}")
    for v, lab in ((lsl, "LSL"), (usl, "USL")):
        ax.axvline(v, color=LIMIT, lw=1.0, ls=(0, (4, 3)))
        ax.text(v, ax.get_ylim()[1] * 0.97, f" {lab}", fontsize=8.5, color=INK_2, va="top")
    ax.set_xlabel("Fill weight (g)")
    ax.set_ylabel("Density")
    ax.set_title("Shaded areas = defects in the current process")
    ax.legend(loc="upper right", fontsize=8)
    res.fig(to_svg(fig))
    return res


# ---------------------------------------------------- discrete distributions
@example("discrete_distributions", "Binomial, Poisson and hypergeometric probabilities")
def discrete_distributions() -> ExampleResult:
    n, p = 20, 0.05
    b0, b1 = stats.binom.pmf(0, n, p), stats.binom.pmf(1, n, p)
    pois0, pois1 = stats.poisson.pmf(0, n * p), stats.poisson.pmf(1, n * p)
    N, D, s = 50, 5, 10
    h0 = stats.hypergeom.pmf(0, N, D, s)
    bh0 = stats.binom.pmf(0, s, D / N)
    n2, p2, k2 = 200, 0.1, 15
    exact = stats.binom.cdf(k2, n2, p2)
    mu, sdv = n2 * p2, np.sqrt(n2 * p2 * (1 - p2))
    approx_cc = stats.norm.cdf((k2 + 0.5 - mu) / sdv)
    approx_no = stats.norm.cdf((k2 - mu) / sdv)
    res = ExampleResult("Binomial, Poisson and hypergeometric probabilities")
    res.md(md_table(["Situation", "Model", "Result"], [
        [f"Sample {n} parts from a process with {p:.0%} defective: P(0 defective)", f"Binomial(n = {n}, p = {p})", f(b0, 4)],
        ["… P(exactly 1)", "Binomial", f(b1, 4)],
        ["… P(2 or more)", "1 − P(0) − P(1)", f(1 - b0 - b1, 4)],
        ["Same, approximated by Poisson (λ = np = 1)", "Poisson", f"P(0) = {f(pois0, 4)}, P(1) = {f(pois1, 4)}"],
        [f"Lot of N = {N} with D = {D} defectives; sample {s} without replacement: P(0)", "Hypergeometric", f(h0, 4)],
        ["… the same with a binomial approximation (p = 0.1)", "Binomial", f"{f(bh0, 4)} (too optimistic: the sample is 20% of the lot)"],
        [f"n = {n2}, p = {p2}: P(X ≤ {k2})", "Exact binomial", f(exact, 4)],
        ["… normal approximation with continuity correction", f"Φ(({k2} + 0.5 − {mu:.0f}) / {f(sdv, 3)})", f(approx_cc, 4)],
        ["… normal approximation without correction", f"Φ(({k2} − {mu:.0f}) / {f(sdv, 3)})", f(approx_no, 4)],
    ], "lll"))
    res.md("**Takeaways:** with low defect rates, even samples of 20 usually show zero defectives, so attribute sampling has little power. The binomial approximation fails when the sample is a large fraction of the lot. Use the continuity correction for normal approximations.")
    fig, ax = new_fig(6.4, 2.9)
    k = np.arange(0, 7)
    w = 0.38
    ax.bar(k - w / 2, stats.binom.pmf(k, n, p), width=w, color=BLUE, label=f"Binomial(20, 0.05)", edgecolor=SURFACE, linewidth=1.2)
    ax.bar(k + w / 2, stats.poisson.pmf(k, n * p), width=w, color=ORANGE, label="Poisson(1.0)", edgecolor=SURFACE, linewidth=1.2)
    ax.set_xlabel("Number of defectives in the sample")
    ax.set_ylabel("Probability")
    ax.set_title("Poisson closely approximates the binomial when p is small")
    ax.legend()
    res.fig(to_svg(fig))
    return res


# ---------------------------------------------------------------------- CLT
@example("clt_simulation", "Central limit theorem: averages of a skewed process become normal")
def clt_simulation() -> ExampleResult:
    rng = np.random.default_rng(1810)
    mu = 5.0
    sizes = [1, 2, 5, 30]
    reps = 20_000
    rows = []
    fig, axes = new_fig(7.8, 2.6, 1, 4)
    for ax, n in zip(axes, sizes):
        means = rng.exponential(mu, size=(reps, n)).mean(axis=1)
        rows.append([n, f(means.mean(), 3), f(means.std(ddof=1), 3), f(mu / np.sqrt(n), 3), f(stats.skew(means), 2)])
        ax.hist(means, bins=50, density=True, color=BLUE, edgecolor="none")
        xx = np.linspace(means.min(), means.max(), 300)
        ax.plot(xx, stats.norm.pdf(xx, mu, mu / np.sqrt(n)), color=ORANGE, lw=1.6)
        ax.set_title(f"n = {n}")
        ax.set_yticks([])
        ax.tick_params(labelsize=7.5)
    res = ExampleResult("Central limit theorem: averages of a skewed process become normal")
    res.md(f"The population is exponential (μ = σ = {mu}, very right-skewed, like waiting times). For each sample size n, {reps:,} samples are drawn and their means computed (seed 1810):")
    res.md(md_table(["n", "Mean of x̄", "SD of x̄ (simulated)", "σ/√n (theory)", "Skewness of x̄"], rows, "rrrrr"))
    res.md("The mean of x̄ stays at μ, its spread shrinks exactly as σ/√n, and its skewness fades (theoretical skewness = 2/√n). By n = 30 the normal curve (orange) fits well.")
    res.fig(to_svg(fig, "Histograms of 20,000 sample means; orange = normal curve N(μ, σ/√n)."))
    return res
