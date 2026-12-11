"""Computed examples: control charts, chart constants and acceptance sampling."""
from __future__ import annotations

import numpy as np
from scipy import integrate, stats

from . import ExampleResult, example
from ._common import (
    AQUA, AXIS, BLUE, CRITICAL, D2, D3_, INK_2, LIMIT, MUTED, ORANGE, SURFACE, c4, control_plot, data_block, f,
    label_end, md_table, new_fig, p_fmt, signals_md, spc_signals, to_svg, xbar_r_constants,
)


# ------------------------------------------------------------ constants
@example("chart_constants", "Control chart constants derived from first principles")
def chart_constants() -> ExampleResult:
    rng = np.random.default_rng(1931)

    def d2_int(n):
        g = lambda x: 1 - stats.norm.cdf(x) ** n - (1 - stats.norm.cdf(x)) ** n
        return integrate.quad(g, -np.inf, np.inf)[0]

    rows = []
    for n in range(2, 11):
        d2 = d2_int(n)
        r = np.ptp(rng.normal(size=(400_000, n)), axis=1)
        d3 = r.std(ddof=1)
        cc = c4(n)
        A2 = 3 / (d2 * np.sqrt(n))
        D3 = max(0.0, 1 - 3 * D3_[n] / d2)
        D4 = 1 + 3 * D3_[n] / d2
        A3 = 3 / (cc * np.sqrt(n))
        B3 = max(0.0, 1 - 3 * np.sqrt(1 - cc ** 2) / cc)
        B4 = 1 + 3 * np.sqrt(1 - cc ** 2) / cc
        rows.append([n, f(d2, 3), f"{f(d3, 3)} ({f(D3_[n], 3)})", f(cc, 4), f(A2, 3), f(D3, 3), f(D4, 3), f(A3, 3), f(B3, 3), f(B4, 3), f(3 / d2, 3)])
    res = ExampleResult("Control chart constants derived from first principles")
    res.md("**d₂** = E[R]/σ, computed by numerical integration of ∫[1 − Φ(x)ⁿ − (1 − Φ(x))ⁿ]dx. **d₃** = SD(R)/σ, estimated by simulating 400,000 subgroups (published value in brackets). **c₄** = E[s]/σ = √(2/(n − 1))·Γ(n/2)/Γ((n − 1)/2). The chart factors follow from these:")
    res.md(md_table(["n", "d₂", "d₃ sim. (table)", "c₄", "A₂", "D₃", "D₄", "A₃", "B₃", "B₄", "E₂ = 3/d₂"], rows, "rrrrrrrrrrr"))
    res.md("**Use:** X̄-R: X̿ ± A₂R̄; R chart: D₃R̄, D₄R̄. X̄-S: X̿ ± A₃s̄; S chart: B₃s̄, B₄s̄. Individuals (moving range of 2): x̄ ± E₂·MR̄ = x̄ ± 2.66·MR̄, with MR UCL = D₄·MR̄ = 3.267·MR̄. Estimate σ_within = R̄/d₂ = s̄/c₄ = MR̄/1.128.")
    return res


# -------------------------------------------------------------------- I-MR
@example("imr_chart_example", "I-MR chart: daily invoice processing time")
def imr_chart_example() -> ExampleResult:
    rng = np.random.default_rng(1924)
    x = np.round(rng.normal(6.0, 0.5, 30), 2)
    x[21] = round(x[21] + 2.6, 2)
    mr = np.abs(np.diff(x))
    xbar, mrbar = x.mean(), mr.mean()
    ucl, lcl = xbar + 2.66 * mrbar, xbar - 2.66 * mrbar
    sig_i = spc_signals(x, xbar, mrbar / 1.128)
    keep = np.ones(30, bool)
    keep[21] = False
    x2 = x[keep]
    mr2 = np.abs(np.diff(x2))
    xbar2, mrbar2 = x2.mean(), mr2.mean()
    res = ExampleResult("I-MR chart: daily invoice processing time")
    res.md("Average processing time per invoice (hours), one value per working day for 30 days (illustrative data, seed 1924):")
    res.md(data_block(x, 10, 2))
    res.md(md_table(["Quantity", "Formula", "Value"], [
        ["x̄ (centre line)", "mean of 30 values", f(xbar, 3)], ["MR̄", "mean of 29 moving ranges", f(mrbar, 3)],
        ["σ_within", "MR̄/1.128", f(mrbar / 1.128, 3)],
        ["I chart UCL / LCL", "x̄ ± 2.66·MR̄", f"{f(ucl, 3)} / {f(lcl, 3)}"], ["MR chart UCL", "3.267·MR̄", f(3.267 * mrbar, 3)]], "llr"))
    res.md(signals_md(sig_i))
    res.md(f"**Investigation (OCAP):** day 22 coincided with an ERP outage (an assignable cause). It was excluded with a documented reason, and the limits were recomputed: centre line {f(xbar2, 3)}, limits {f(xbar2 - 2.66 * mrbar2, 3)} to {f(xbar2 + 2.66 * mrbar2, 3)}. The remaining data are stable: this is the baseline for improvement. **Note:** the MR chart shows two high moving ranges, around day 22 (into and out of the spike). That is expected, so don't double-count it as a separate signal.")
    fig, (ax1, ax2) = new_fig(7.0, 4.6, 2, 1, sharex=True)
    flags = sorted({i for v in sig_i.values() for i in v})
    control_plot(ax1, x, xbar, ucl, lcl, title="Individuals chart", ylabel="Hours", flagged=flags, fmt="{:.2f}")
    control_plot(ax2, mr, mrbar, 3.267 * mrbar, None, x=np.arange(2, 31), title="Moving range chart", ylabel="MR (hours)", show_lcl=False, fmt="{:.2f}")
    ax2.set_xlabel("Day")
    res.fig(to_svg(fig))
    return res


# -------------------------------------------------------------------- X̄-R
@example("xbar_r_example", "X̄-R chart: detecting a shift in the process mean")
def xbar_r_example() -> ExampleResult:
    rng = np.random.default_rng(1956)
    k, n = 25, 5
    mu = np.full(k, 10.000)
    mu[17:] += 0.025
    data = mu[:, None] + rng.normal(0, 0.020, (k, n))
    xb = data.mean(1)
    r = np.ptp(data, 1)
    xbb, rbar = xb[:17].mean(), r[:17].mean()
    cst = xbar_r_constants(n)
    ucl, lcl = xbb + cst["A2"] * rbar, xbb - cst["A2"] * rbar
    rucl = cst["D4"] * rbar
    sig_x = spc_signals(xb, xbb, cst["A2"] * rbar / 3)
    sig_r = spc_signals(r, rbar, (rucl - rbar) / 3)
    res = ExampleResult("X̄-R chart: detecting a shift in the process mean")
    res.md(f"Bore diameter (mm): 25 subgroups of {n} consecutive parts, one subgroup per hour. Control limits come from the first 17 subgroups (Phase I, stable); later subgroups are monitored (Phase II). Illustrative data, seed 1956.")
    res.md(md_table(["Quantity", "Formula", "Value"], [
        ["X̿", "mean of subgroup means (Phase I)", f(xbb, 4)], ["R̄", "mean range (Phase I)", f(rbar, 4)],
        [f"A₂, D₃, D₄ (n = {n})", "table", f"{f(cst['A2'], 3)}, {f(cst['D3'], 0)}, {f(cst['D4'], 3)}"],
        ["X̄ chart limits", "X̿ ± A₂R̄", f"{f(lcl, 4)} to {f(ucl, 4)}"], ["R chart limits", "D₃R̄ to D₄R̄", f"0 to {f(rucl, 4)}"],
        ["σ_within", "R̄/d₂", f(rbar / cst['d2'], 4)]], "llr"))
    res.md("**X̄ chart:** " + signals_md(sig_x))
    res.md("**R chart:** " + signals_md(sig_r))
    shift = xb[17:].mean() - xbb
    s_w = rbar / cst["d2"]
    res.md(f"**Interpretation:** the spread (R chart) stayed stable, but the centre moved up by about {shift * 1000:.0f} µm from subgroup 18. That is ≈ {shift / s_w:.1f}σ of individual parts, or ≈ {shift / (s_w / np.sqrt(n)):.1f}σ of subgroup means, which is why the X̄ chart catches it at once. That pattern points to a setup-type cause (new tool insert, offset change, new material lot) rather than a loss of precision. Following the OCAP: check the tool change log at hour 18, re-centre, and record the cause.")
    fig, (ax1, ax2) = new_fig(7.0, 4.6, 2, 1, sharex=True)
    control_plot(ax1, xb, xbb, ucl, lcl, title="X̄ chart (subgroup means)", ylabel="mm", flagged=sorted({i for v in sig_x.values() for i in v}), phase_at=17.5, fmt="{:.4f}")
    control_plot(ax2, r, rbar, rucl, None, title="R chart (subgroup ranges)", ylabel="mm", show_lcl=False, phase_at=17.5, fmt="{:.4f}")
    ax2.set_xlabel("Subgroup (hour)")
    res.fig(to_svg(fig, "Vertical line: end of Phase I (limits computed) and start of monitoring."))
    return res


# ------------------------------------------------------------------- p chart
@example("p_chart_example", "p chart with varying subgroup sizes: late deliveries per day")
def p_chart_example() -> ExampleResult:
    rng = np.random.default_rng(1931)
    days = 25
    n = rng.integers(150, 321, days)
    p_true = np.full(days, 0.06)
    p_true[16] = 0.14
    x = rng.binomial(n, p_true)
    pbar = x.sum() / n.sum()
    sig = np.sqrt(pbar * (1 - pbar) / n)
    ucl, lcl = pbar + 3 * sig, np.maximum(0, pbar - 3 * sig)
    p = x / n
    s = spc_signals(p, pbar, sig)
    res = ExampleResult("p chart with varying subgroup sizes: late deliveries per day")
    res.md("Daily shipments (n varies) and late deliveries (illustrative data, seed 1931):")
    res.md(md_table(["Day"] + [str(i) for i in range(1, 14)], [["Shipped"] + [str(v) for v in n[:13]], ["Late"] + [str(v) for v in x[:13]]], "l" + "r" * 13))
    res.md(md_table(["Day"] + [str(i) for i in range(14, 26)], [["Shipped"] + [str(v) for v in n[13:]], ["Late"] + [str(v) for v in x[13:]]], "l" + "r" * 12))
    res.md(f"p̄ = Σ late / Σ shipped = {x.sum()} / {n.sum():,} = **{pbar:.4f}**. The limits vary with each day's n: UCLᵢ = p̄ + 3√(p̄(1 − p̄)/nᵢ), for example {ucl.min():.4f} for the largest day and {ucl.max():.4f} for the smallest.")
    res.md(signals_md(s))
    res.md("**Next step:** investigate day 17 (a carrier no-show?). If its cause is found and removed, the process is stable at about 6% late. Reducing that common-cause level needs a DMAIC project, not daily firefighting.")
    fig, ax = new_fig(7.0, 3.0)
    control_plot(ax, p, pbar, ucl, lcl, title="p chart: proportion of late deliveries", ylabel="Proportion late", flagged=sorted({i for v in s.values() for i in v}), fmt="{:.3f}")
    ax.set_xlabel("Day")
    res.fig(to_svg(fig))
    return res


# ------------------------------------------------------------- c & u charts
@example("c_u_chart_example", "c chart and u chart: counting defects")
def c_u_chart_example() -> ExampleResult:
    rng = np.random.default_rng(1944)
    c = rng.poisson(4.2, 25)
    c[19] = 13
    cbar = c.mean()
    cu, cl_ = cbar + 3 * np.sqrt(cbar), max(0.0, cbar - 3 * np.sqrt(cbar))
    sc = spc_signals(c, cbar, np.sqrt(cbar))
    weeks = 20
    doses = np.round(rng.uniform(3.0, 6.5, weeks), 2)
    errs = rng.poisson(0.8 * doses)
    errs[12] = rng.poisson(2.4 * doses[12])
    u = errs / doses
    ubar = errs.sum() / doses.sum()
    us = np.sqrt(ubar / doses)
    su = spc_signals(u, ubar, us)
    res = ExampleResult("c chart and u chart: counting defects")
    res.md(f"**c chart (constant area of opportunity):** paint defects counted on 25 car bodies of the same model. c̄ = {f(cbar, 2)}; UCL = c̄ + 3√c̄ = **{f(cu, 2)}**; LCL = {f(cl_, 2)}.")
    res.md(signals_md(sc))
    res.md(f"**u chart (varying area of opportunity):** medication administration errors per 1,000 doses, weekly, with weekly volumes between 3,000 and 6,500 doses. ū = Σ errors / Σ thousands of doses = {errs.sum()} / {doses.sum():.2f} = **{f(ubar, 3)}**; UCLᵢ = ū + 3√(ū/nᵢ).")
    res.md(signals_md(su))
    res.md("**Why u and not c for the hospital?** The number of doses changes every week, so raw counts would rise and fall with volume. Normalizing by exposure (per 1,000 doses) makes the weeks comparable.")
    fig, (ax1, ax2) = new_fig(7.0, 4.6, 2, 1)
    control_plot(ax1, c, cbar, cu, cl_, title="c chart: paint defects per car body", ylabel="Defects", flagged=sorted({i for v in sc.values() for i in v}), fmt="{:.1f}")
    ax1.set_xlabel("Car body")
    control_plot(ax2, u, ubar, ubar + 3 * us, np.maximum(0, ubar - 3 * us), title="u chart: medication errors per 1,000 doses", ylabel="Errors / 1,000 doses", flagged=sorted({i for v in su.values() for i in v}), fmt="{:.2f}")
    ax2.set_xlabel("Week")
    res.fig(to_svg(fig))
    return res


# ------------------------------------------------------------- EWMA / CUSUM
@example("ewma_cusum", "Detecting a small shift: Shewhart vs EWMA vs CUSUM")
def ewma_cusum() -> ExampleResult:
    rng = np.random.default_rng(1954)
    mu0, sd = 50.0, 2.0
    x = np.concatenate([rng.normal(mu0, sd, 20), rng.normal(mu0 + sd, sd, 20)])
    t = np.arange(1, 41)
    i_sig = np.where(np.abs(x - mu0) > 3 * sd)[0]
    lam, L = 0.2, 3.0
    z = np.empty(40)
    prev = mu0
    for i, v in enumerate(x):
        prev = lam * v + (1 - lam) * prev
        z[i] = prev
    width = L * sd * np.sqrt(lam / (2 - lam) * (1 - (1 - lam) ** (2 * t)))
    e_sig = np.where(np.abs(z - mu0) > width)[0]
    K, H = 0.5 * sd, 5 * sd
    cp, cm = np.zeros(40), np.zeros(40)
    for i, v in enumerate(x):
        cp[i] = max(0, (cp[i - 1] if i else 0) + v - (mu0 + K))
        cm[i] = max(0, (cm[i - 1] if i else 0) + (mu0 - K) - v)
    c_sig = np.where((cp > H) | (cm > H))[0]

    def first(idx):
        return f"observation {idx[0] + 1}" if len(idx) else "no signal in 40 points"

    res = ExampleResult("Detecting a small shift: Shewhart vs EWMA vs CUSUM")
    res.md(f"Individual measurements with target μ₀ = {mu0:.0f} and known σ = {sd:.0f}. From observation 21 the mean shifts up by **1σ** (to {mu0 + sd:.0f}), a small, sustained shift (simulated, seed 1954).")
    res.md(md_table(["Chart", "Settings", "First signal (the shift starts at obs. 21)"], [
        ["Shewhart individuals", "limits μ₀ ± 3σ", first(i_sig)],
        ["EWMA", f"λ = {lam}, L = {L}", first(e_sig)],
        ["Tabular CUSUM", f"k = 0.5σ, h = 5σ (K = {K:g}, H = {H:g})", first(c_sig)]], "lll"))
    same = len(i_sig) and len(e_sig) and len(c_sig) and i_sig[0] == e_sig[0] == c_sig[0]
    if same:
        res.md("In this particular run, all three charts happened to signal at the same point, because an unusually high value appeared early after the shift. A single run can mislead, so the table below repeats the experiment 2,000 times.")
    runs, horizon = 2000, 400
    sim = rng.normal(mu0 + sd, sd, (runs, horizon))
    lim_ss = L * sd * np.sqrt(lam / (2 - lam))
    delay = {"Shewhart individuals": np.full(runs, horizon), "EWMA (λ = 0.2, L = 3)": np.full(runs, horizon), "CUSUM (k = 0.5σ, h = 5σ)": np.full(runs, horizon)}
    zz = np.full(runs, mu0)
    cpp = np.zeros(runs)
    cmm = np.zeros(runs)
    for j in range(horizon):
        v = sim[:, j]
        zz = lam * v + (1 - lam) * zz
        cpp = np.maximum(0, cpp + v - (mu0 + K))
        cmm = np.maximum(0, cmm + (mu0 - K) - v)
        for key, hit in (("Shewhart individuals", np.abs(v - mu0) > 3 * sd), ("EWMA (λ = 0.2, L = 3)", np.abs(zz - mu0) > lim_ss), ("CUSUM (k = 0.5σ, h = 5σ)", (cpp > H) | (cmm > H))):
            newly = hit & (delay[key] == horizon)
            delay[key][newly] = j + 1
    res.md(md_table(["Chart", "Average number of points to detect a 1σ shift (2,000 simulated runs)", "Median"], [[k, f(v.mean(), 1), f(np.median(v), 0)] for k, v in delay.items()], "lrr"))
    res.md("**Lesson:** Shewhart charts react quickly to *large* shifts but are slow for *small* ones: averaged over many runs, they need several times as many points as EWMA or CUSUM to flag a 1σ shift. Many control plans therefore use Shewhart limits for big upsets plus EWMA or CUSUM for drift.")
    fig, axes = new_fig(7.0, 6.2, 3, 1, sharex=True)
    control_plot(axes[0], x, mu0, mu0 + 3 * sd, mu0 - 3 * sd, title="Individuals chart", ylabel="x", flagged=list(i_sig), phase_at=20.5, fmt="{:.0f}")
    axes[1].plot(t, z, color=BLUE, lw=1.4, marker="o", ms=3.5)
    axes[1].plot(t, mu0 + width, color=LIMIT, lw=1.0, ls=(0, (4, 3)))
    axes[1].plot(t, mu0 - width, color=LIMIT, lw=1.0, ls=(0, (4, 3)))
    axes[1].axhline(mu0, color=INK_2, lw=1.0)
    if len(e_sig):
        axes[1].scatter(t[e_sig], z[e_sig], s=60, facecolor="none", edgecolor=CRITICAL, lw=1.6, zorder=4)
    axes[1].axvline(20.5, color=MUTED, lw=1)
    axes[1].set_title("EWMA chart")
    axes[1].set_ylabel("z")
    axes[2].plot(t, cp, color=BLUE, lw=1.4, marker="o", ms=3.5, label="C⁺ (upward)")
    axes[2].plot(t, cm, color=ORANGE, lw=1.4, marker="o", ms=3.5, label="C⁻ (downward)")
    axes[2].axhline(H, color=LIMIT, lw=1.0, ls=(0, (4, 3)))
    label_end(axes[2], None, H, f"H = {H:g}")
    if len(c_sig):
        axes[2].scatter(t[c_sig], cp[c_sig], s=60, facecolor="none", edgecolor=CRITICAL, lw=1.6, zorder=4)
    axes[2].axvline(20.5, color=MUTED, lw=1)
    axes[2].set_title("Tabular CUSUM")
    axes[2].legend(fontsize=7.5, loc="upper left")
    axes[2].set_xlabel("Observation")
    res.fig(to_svg(fig, "Grey vertical line: start of the 1σ shift. Circled points are signals."))
    return res


# ------------------------------------------------------------------ OC curves
@example("oc_curve_example", "OC curves, AQL/LTPD and AOQ for single sampling plans")
def oc_curve_example() -> ExampleResult:
    p = np.linspace(0.0001, 0.12, 400)
    plans = [(50, 1), (100, 2), (50, 0)]
    rows = []
    for n, c in plans:
        pa_aql = stats.binom.cdf(c, n, 0.01)
        from scipy.optimize import brentq
        ltpd = brentq(lambda q: stats.binom.cdf(c, n, q) - 0.10, 1e-6, 0.9)
        p95 = brentq(lambda q: stats.binom.cdf(c, n, q) - 0.95, 1e-7, 0.9)
        rows.append([f"n = {n}, c = {c}", f"{pa_aql:.1%}", f"{1 - pa_aql:.1%}", f"{p95:.2%}", f"{ltpd:.2%}"])
    N = 1000
    n0, c0 = plans[0]
    aoq = p * stats.binom.cdf(c0, n0, p) * (N - n0) / N
    aoql_i = int(np.argmax(aoq))
    res = ExampleResult("OC curves, AQL/LTPD and AOQ for single sampling plans")
    res.md("Probability of acceptance Pa(p) = P(defectives in the sample ≤ c), binomial model. Each plan is evaluated at an AQL of 1%:")
    res.md(md_table(["Plan", "Pa at 1% defective", "Producer's risk at 1%", "p with Pa = 95%", "LTPD (p with Pa = 10%)"], rows, "lrrrr"))
    res.md(f"**AOQ with rectifying inspection** (plan n = 50, c = 1; lots of N = {N}; rejected lots are 100% screened): AOQ(p) = p·Pa(p)·(N − n)/N. The **AOQL** is **{aoq[aoql_i]:.2%}**, reached at an incoming quality of about {p[aoql_i]:.1%}. Long-run outgoing quality is never worse than this on average.")
    res.md("**Reading it:** with n = 50, c = 1, a lot that is 7–8% defective is still accepted 10% of the time. The c = 0 plan protects the customer better (lower LTPD) but rejects more acceptable lots (higher producer's risk). Only a larger n makes the OC curve steeper on both sides.")
    fig, (ax1, ax2) = new_fig(7.6, 3.1, 1, 2)
    for (n, c), col in zip(plans, (BLUE, ORANGE, AQUA)):
        ax1.plot(p * 100, stats.binom.cdf(c, n, p), color=col, lw=1.8, label=f"n = {n}, c = {c}")
    ax1.axvline(1.0, color=AXIS, lw=0.9)
    ax1.text(1.1, 0.03, "AQL 1%", fontsize=8, color=INK_2)
    ax1.set_xlabel("Lot fraction defective (%)")
    ax1.set_ylabel("Probability of acceptance")
    ax1.set_title("Operating characteristic curves")
    ax1.legend(fontsize=7.5)
    ax2.plot(p * 100, aoq * 100, color=BLUE, lw=1.8)
    ax2.plot(p[aoql_i] * 100, aoq[aoql_i] * 100, "o", color=BLUE)
    ax2.annotate(f"AOQL {aoq[aoql_i]:.2%}", (p[aoql_i] * 100, aoq[aoql_i] * 100), xytext=(8, 2), textcoords="offset points", fontsize=8.2, color=INK_2)
    ax2.set_xlabel("Incoming fraction defective (%)")
    ax2.set_ylabel("Average outgoing quality (%)")
    ax2.set_title("AOQ curve (n = 50, c = 1)")
    res.fig(to_svg(fig))
    return res
