"""Computed examples: Lean metrics (OEE, takt, kanban) and DFSS (Taguchi loss, tolerances, reliability)."""
from __future__ import annotations

from math import gamma

import numpy as np
from scipy import stats

from . import ExampleResult, example
from ._common import (
    AQUA, AXIS, BLUE, CRITICAL, INK_2, LIMIT, MUTED, ORANGE, SURFACE, f, label_end, md_table, new_fig, p_eq,
    p_fmt, to_svg,
)


# --------------------------------------------------------------------- OEE
@example("oee_example", "OEE calculation and six-big-loss waterfall for one shift")
def oee_example() -> ExampleResult:
    planned = 450.0
    breakdown, setup = 25.0, 20.0
    run = planned - breakdown - setup
    ideal_ct = 1.0
    total, defects = 360, 9
    startup_rej, process_rej = 4, 5
    good = total - defects
    A = run / planned
    P = ideal_ct * total / run
    Q = good / total
    oee = A * P * Q
    speed_loss = run - ideal_ct * total
    small_stops, reduced_speed = 30.0, speed_loss - 30.0
    res = ExampleResult("OEE calculation and six-big-loss waterfall for one shift")
    res.md(f"A press line: 8-hour shift with a 30-minute break gives **{planned:.0f} min** of planned production time. Ideal cycle time = {ideal_ct:.1f} min/part. Logged events: breakdown {breakdown:.0f} min, changeover {setup:.0f} min. Output: {total} parts, of which {defects} were defective ({startup_rej} at start-up, {process_rej} in steady state).")
    res.md(md_table(["Factor", "Formula", "Value"], [
        ["Availability", f"Run time / Planned = ({planned:.0f} − {breakdown:.0f} − {setup:.0f}) / {planned:.0f} = {run:.0f}/{planned:.0f}", f"**{A:.1%}**"],
        ["Performance", f"(Ideal CT × Total) / Run time = ({ideal_ct} × {total}) / {run:.0f}", f"**{P:.1%}**"],
        ["Quality", f"Good / Total = {good}/{total}", f"**{Q:.1%}**"],
        ["**OEE**", "A × P × Q", f"**{oee:.1%}**"],
        ["Check", f"(Good × Ideal CT) / Planned = {good} × {ideal_ct} / {planned:.0f}", f"{good * ideal_ct / planned:.1%}"]], "llr"))
    res.md(md_table(["Six big losses", "Minutes lost", "OEE factor"], [
        ["1. Breakdowns", f(breakdown, 0), "Availability"], ["2. Setup & adjustment", f(setup, 0), "Availability"],
        ["3. Idling & minor stops (logged micro-stops)", f(small_stops, 0), "Performance"], ["4. Reduced speed", f(reduced_speed, 0), "Performance"],
        ["5. Process defects", f(process_rej * ideal_ct, 0), "Quality"], ["6. Start-up rejects", f(startup_rej * ideal_ct, 0), "Quality"],
        ["**Fully productive time**", f"**{good * ideal_ct:.0f}**", ""]], "lrl"))
    res.md("**Reading it:** at 78% OEE, about 99 minutes of this shift were lost. The biggest buckets are performance (micro-stops and slow running, 45 min) and availability (breakdown plus changeover, 45 min). SMED on the changeover and root-causing the micro-stops are the first kaizen targets.")
    fig, ax = new_fig(6.8, 3.0)
    labels = ["Planned\ntime", "Break-\ndowns", "Setup", "Minor\nstops", "Reduced\nspeed", "Defects", "Start-up\nrejects", "Fully\nproductive"]
    losses = [breakdown, setup, small_stops, reduced_speed, process_rej * ideal_ct, startup_rej * ideal_ct]
    level = planned
    ax.bar(0, planned, color=BLUE, width=0.62)
    for i, l in enumerate(losses, start=1):
        ax.bar(i, l, bottom=level - l, color=ORANGE, width=0.62)
        ax.text(i, level + 6, f"−{l:.0f}", ha="center", fontsize=8.3, color=INK_2)
        level -= l
    ax.bar(len(labels) - 1, level, color=BLUE, width=0.62)
    ax.text(0, planned + 6, f"{planned:.0f}", ha="center", fontsize=8.3, color=INK_2)
    ax.text(len(labels) - 1, level + 6, f"{level:.0f} ({oee:.0%})", ha="center", fontsize=8.3, color=INK_2)
    ax.set_xticks(range(len(labels)))
    ax.set_xticklabels(labels, fontsize=7.8)
    ax.set_ylabel("Minutes")
    ax.set_ylim(0, planned * 1.12)
    ax.set_title("OEE loss waterfall (orange = losses)")
    res.fig(to_svg(fig))
    return res


# ------------------------------------------------------------ takt & balance
@example("takt_line_balance", "Takt time, line balancing and yamazumi charts for an assembly line")
def takt_line_balance() -> ExampleResult:
    avail_s = 450 * 60
    demand = 450
    takt = avail_s / demand
    elems = [("E1 Load housing", 12, 12, False), ("E2 Insert bearing", 18, 18, True), ("E3 Press bearing", 14, 14, True),
             ("E4 Insert shaft", 16, 16, True), ("E5 Fasten 4 screws", 32, 24, True), ("E6 Attach cover", 20, 20, True),
             ("E7 Route wire harness", 28, 28, True), ("E8 Connect sensor", 15, 15, True), ("E9 Apply label", 8, 8, False),
             ("E10 Function test", 40, 30, False), ("E11 Visual inspection", 12, 12, False), ("E12 Pack", 25, 18, False)]
    cur_assign = [[0, 1], [2, 3, 4], [5, 6], [7, 8, 9], [10, 11]]

    def greedy(times):
        ops, cur, load = [], [], 0.0
        for i, tm in enumerate(times):
            if load + tm > takt + 1e-9 and cur:
                ops.append(cur)
                cur, load = [], 0.0
            cur.append(i)
            load += tm
        ops.append(cur)
        return ops

    new_times = [e[2] for e in elems]
    fut_assign = greedy(new_times)
    tot_cur = sum(e[1] for e in elems)
    tot_new = sum(new_times)
    cur_loads = [sum(elems[i][1] for i in op) for op in cur_assign]
    fut_loads = [sum(new_times[i] for i in op) for op in fut_assign]
    res = ExampleResult("Takt time, line balancing and yamazumi charts for an assembly line")
    res.md(f"**Takt time** = available time / demand = {avail_s:,} s / {demand} units = **{takt:.0f} s per unit**.")
    res.md(md_table(["Element", "Current time (s)", "After kaizen (s)", "Type"], [[e[0], e[1], e[2], "VA" if e[3] else "NVA / BVA"] for e in elems] + [["**Total work content**", f"**{tot_cur}**", f"**{tot_new}**", ""]], "lrrl"))
    res.md(md_table(["", "Current line", "Future line"], [
        ["Operators", len(cur_assign), len(fut_assign)],
        ["Theoretical minimum operators = ⌈work content / takt⌉", int(np.ceil(tot_cur / takt)), int(np.ceil(tot_new / takt))],
        ["Operator loads (s)", " · ".join(f"{l:.0f}" for l in cur_loads), " · ".join(f"{l:.0f}" for l in fut_loads)],
        ["Bottleneck (max load) vs takt", f"{max(cur_loads):.0f} s > {takt:.0f} s: **cannot meet demand**", f"{max(fut_loads):.0f} s ≤ {takt:.0f} s"],
        ["Balance efficiency = work content / (operators × takt)", f"{tot_cur / (len(cur_assign) * takt):.0%}", f"**{tot_new / (len(fut_assign) * takt):.0%}**"]], "lll"))
    res.md("**Story:** the current line has two operators above takt, so it misses demand and uses overtime, while two others wait. Kaizen on three elements (power driver with auto-feed, a test fixture, a packaging redesign) removes 25 s of work. Re-balancing the sequential elements to takt then needs only **4 operators** (one person is freed for other work), and every load is at or below takt.")
    fig, axes = new_fig(7.8, 3.2, 1, 2, sharey=True)
    for ax, assign, times, title in ((axes[0], cur_assign, [e[1] for e in elems], "Current: 5 operators"), (axes[1], fut_assign, new_times, "After kaizen and re-balancing: 4 operators")):
        for j, op in enumerate(assign):
            bottom = 0
            for i in op:
                ax.bar(j + 1, times[i], bottom=bottom, color=BLUE if elems[i][3] else ORANGE, width=0.6, edgecolor=SURFACE, linewidth=2)
                if times[i] >= 14:
                    ax.text(j + 1, bottom + times[i] / 2, elems[i][0].split()[0], ha="center", va="center", fontsize=7, color="white")
                bottom += times[i]
        ax.axhline(takt, color=CRITICAL, lw=1.2)
        ax.text(0.45, takt + 1.5, f"takt {takt:.0f} s", fontsize=8, color=CRITICAL)
        ax.set_xticks(range(1, len(assign) + 1))
        ax.set_xticklabels([f"Op {k}" for k in range(1, len(assign) + 1)])
        ax.set_title(title, fontsize=9.5)
    axes[0].set_ylabel("Work content per cycle (s)")
    from matplotlib.patches import Patch
    fig.legend(handles=[Patch(color=BLUE, label="Value-added"), Patch(color=ORANGE, label="NVA / business-VA")], fontsize=8, loc="lower center", ncol=2, bbox_to_anchor=(0.5, -0.06))
    res.fig(to_svg(fig, "Yamazumi (stacked work) charts. Bars above the takt line are bottlenecks."))
    return res


# ------------------------------------------------------------------- kanban
@example("kanban_sizing", "Sizing a kanban loop, and checking it by simulation")
def kanban_sizing() -> ExampleResult:
    D, L, SS, C = 480.0, 0.5, 0.10, 40
    N_raw = D * L * (1 + SS) / C
    N = int(np.ceil(N_raw))
    L2 = 0.25
    N2 = int(np.ceil(D * L2 * (1 + SS) / C))
    rng = np.random.default_rng(1953)
    hours = 72
    lead_h = int(L * 8)
    demand = rng.poisson(D / 8, hours)

    def run_loop(cards):
        onhand, in_transit, partial, level, short = cards * C, [], 0, [], 0
        for h in range(hours):
            onhand += sum(q for due, q in in_transit if due == h)
            in_transit = [x for x in in_transit if x[0] != h]
            take = min(demand[h], onhand)
            short += demand[h] - take
            onhand -= take
            partial += take
            while partial >= C:
                partial -= C
                in_transit.append((h + lead_h, C))
            level.append(onhand)
        return level, short

    level, stockouts = run_loop(N)
    level_b, stock_b = run_loop(N + 1)
    res = ExampleResult("Sizing a kanban loop, and checking it by simulation")
    res.md(md_table(["Input", "Value"], [["Demand D", f"{D:.0f} units/day (8-hour day)"], ["Replenishment lead time L (queue + make + move)", f"{L} day"], ["Safety factor", f"{SS:.0%}"], ["Container quantity C", f"{C} units"]], "lr"))
    res.md(f"**N = D × L × (1 + SS) / C = {D:.0f} × {L} × {1 + SS:.2f} / {C} = {f(N_raw, 2)} → {N} kanbans** (round up). The maximum inventory in the loop is {N} × {C} = {N * C} units.")
    res.md(md_table(["Simulation: 72 h of Poisson demand (mean " + f"{D / 8:.0f}" + "/h), replenishment " + f"{lead_h}" + " h after a container empties", f"{N} kanbans", f"{N + 1} kanbans"], [
        ["Lowest on-hand stock", min(level), min(level_b)], ["Units short (stock-out)", stockouts, stock_b],
        ["Share of demand not met", f"{stockouts / demand.sum():.2%}", f"{stock_b / demand.sum():.2%}"], ["Average on-hand inventory", f(np.mean(level), 0), f(np.mean(level_b), 0)]], "lrr"))
    res.md("**Interpretation:** " + ("the formula's 10% safety factor is thin for hour-to-hour demand swings this large. " if stockouts > 0 else "the loop held up under random demand. ") + f"One extra card trades about {C} more units of inventory for " + ("fewer stock-outs" if stock_b < stockouts else "the same service") + ". Size the safety factor from the observed demand variability, and treat any shortage as a problem to solve (smooth the demand with heijunka, shorten L).")
    res.md(f"**Lean lever:** halving the lead time (for example through SMED at the supplying process, L = {L2} day) gives N = {N2} kanbans. The loop then holds {N2 * C} units instead of {N * C}, cutting the loop inventory roughly in half with the same protection.")
    fig, ax = new_fig(6.6, 2.9)
    ax.step(np.arange(1, hours + 1), level, where="post", color=BLUE, lw=1.6)
    ax.axhline(N * C, color=AXIS, lw=0.9)
    label_end(ax, None, N * C, f"max {N * C}")
    for d in (8, 16, 24, 32, 40, 48, 56, 64):
        ax.axvline(d, color=AXIS, lw=0.5)
    ax.set_xlim(1, hours)
    ax.set_xlabel("Hour")
    ax.set_ylabel("On-hand units")
    ax.set_title(f"Inventory in a {N}-card kanban loop under random demand")
    res.fig(to_svg(fig))
    return res


# -------------------------------------------------------------- Taguchi loss
@example("taguchi_loss_example", "Taguchi loss: why 'in spec' is not good enough")
def taguchi_loss_example() -> ExampleResult:
    T, delta, A, vol = 100.0, 5.0, 20.0, 100_000
    k = A / delta ** 2
    procs = {"A: off-centre (μ 101, σ 2.0)": (101.0, 2.0, "normal"), "B: uniform across spec (goalpost)": (100.0, 2 * delta / np.sqrt(12), "uniform"),
             "C: centred & capable (μ 100, σ 1.2)": (100.0, 1.2, "normal")}
    rows = []
    for name, (mu, sd, kind) in procs.items():
        el = k * (sd ** 2 + (mu - T) ** 2)
        if kind == "uniform":
            out = 0.0
        else:
            out = stats.norm.cdf((T - delta - mu) / sd) + stats.norm.sf((T + delta - mu) / sd)
        rows.append([name, f(sd, 2), f"{out:.2%}", f"${el:.2f}", f"${el * vol:,.0f}"])
    res = ExampleResult("Taguchi loss: why 'in spec' is not good enough")
    res.md(f"Target T = {T:.0f}, functional limits ±{delta:.0f}. A unit at the limit costs the customer A = ${A:.0f} (repair, complaint), so k = A/Δ² = {A:.0f}/{delta ** 2:.0f} = **{k}**. Expected loss per unit E[L] = k[σ² + (μ − T)²], on {vol:,} units a year:")
    res.md(md_table(["Process", "σ", "% out of spec", "Expected loss / unit", "Annual loss"], rows, "lrrrr"))
    losses = [k * (sd ** 2 + (mu - T) ** 2) for mu, sd, _ in procs.values()]
    res.md(f"**Lessons:** process B ships **zero** out-of-spec units, yet causes more loss than A, because its output is spread evenly up to the limits. Process C, centred and with low variation, cuts the loss by about **{losses[0] / losses[2]:.1f}×** compared with A and **{losses[1] / losses[2]:.1f}×** compared with B. Reducing variation around the target keeps paying long after 100% conformance is reached.")
    fig, (ax1, ax2) = new_fig(7.6, 3.0, 1, 2)
    y = np.linspace(92, 108, 400)
    ax1.plot(y, k * (y - T) ** 2, color=BLUE, lw=1.8, label="Taguchi quadratic loss")
    ax1.plot(y, np.where(np.abs(y - T) > delta, A, 0), color=ORANGE, lw=1.8, label="Goalpost view")
    for v in (T - delta, T + delta):
        ax1.axvline(v, color=LIMIT, lw=1.0, ls=(0, (4, 3)))
    ax1.set_ylim(0, 40)
    ax1.set_xlabel("Characteristic value")
    ax1.set_ylabel("Loss per unit ($)")
    ax1.set_title("Loss functions")
    ax1.legend(fontsize=7.5, loc="upper center")
    for (name, (mu, sd, kind)), col in zip(procs.items(), (BLUE, ORANGE, AQUA)):
        pdf = stats.uniform.pdf(y, T - delta, 2 * delta) if kind == "uniform" else stats.norm.pdf(y, mu, sd)
        ax2.plot(y, pdf, color=col, lw=1.8, label=name.split(":")[0])
    for v in (T - delta, T + delta):
        ax2.axvline(v, color=LIMIT, lw=1.0, ls=(0, (4, 3)))
    ax2.set_xlabel("Characteristic value")
    ax2.set_ylabel("Density")
    ax2.set_title("Output distributions A, B, C")
    ax2.legend(fontsize=7.5)
    res.fig(to_svg(fig))
    return res


# ---------------------------------------------------------- tolerance stack
@example("tolerance_stack_mc", "Tolerance stack-up: worst case vs RSS vs Monte Carlo")
def tolerance_stack_mc() -> ExampleResult:
    rng = np.random.default_rng(1962)
    parts = [("Housing", 20.0, 0.10), ("Spacer", 30.0, 0.15), ("Bearing", 15.0, 0.08), ("Shaft shoulder", 35.0, 0.12)]
    spec = 0.30
    nominal = sum(p[1] for p in parts)
    wc = sum(p[2] for p in parts)
    rss = np.sqrt(sum(p[2] ** 2 for p in parts))
    n = 200_000
    centred = sum(rng.normal(p[1], p[2] / 3, n) for p in parts)
    shifted = sum(rng.normal(p[1] + p[2] / 3, p[2] / 3, n) for p in parts)
    out_c = np.mean(np.abs(centred - nominal) > spec)
    out_s = np.mean(np.abs(shifted - nominal) > spec)
    res = ExampleResult("Tolerance stack-up: worst case vs RSS vs Monte Carlo")
    res.md(f"Four parts stack linearly into an assembly length of {nominal:.0f} mm. Assembly requirement: **{nominal:.0f} ± {spec:.2f} mm**.")
    res.md(md_table(["Part", "Nominal (mm)", "Tolerance (±mm)", "Process σ if Cp = 1 (tol/3)"], [[p[0], f(p[1], 1), f(p[2], 2), f(p[2] / 3, 4)] for p in parts], "lrrr"))
    res.md(md_table(["Method", "Assembly variation", "Meets ±0.30?"], [
        ["Worst case: Σ tolᵢ", f"±{f(wc, 3)} mm", "No: would need tighter (costlier) part tolerances"],
        ["RSS: √Σ tolᵢ²", f"±{f(rss, 3)} mm", "Yes, statistically"],
        [f"Monte Carlo, parts centred, Cp = 1 ({n:,} assemblies)", f"σ = {f(centred.std(), 4)}; {out_c:.3%} outside ±0.30", "Yes"],
        ["Monte Carlo, every part mean shifted +1σ toward the max", f"{out_s:.2%} outside ±0.30", "**Risky**"]], "lll"))
    res.md("**Lessons:** worst-case analysis is safe but over-conservative. It assumes all parts sit at their limits simultaneously, which almost never happens. RSS and Monte Carlo allow wider, cheaper part tolerances **only if** the part processes are capable *and centred*. A modest systematic shift makes the statistical stack fail, so pair statistical tolerancing with Cpk and centring requirements for suppliers.")
    fig, ax = new_fig(6.6, 3.0)
    bins = np.linspace(nominal - 0.5, nominal + 0.6, 90)
    ax.hist(centred, bins=bins, color=BLUE, alpha=0.55, density=True, label="Parts centred", edgecolor="none")
    ax.hist(shifted, bins=bins, color=ORANGE, alpha=0.55, density=True, label="Parts shifted +1σ", edgecolor="none")
    for v, lab in ((nominal - spec, "−0.30"), (nominal + spec, "+0.30")):
        ax.axvline(v, color=LIMIT, lw=1.0, ls=(0, (4, 3)))
        ax.text(v, ax.get_ylim()[1] * 0.95, f" {lab}", fontsize=8.2, color=INK_2, va="top")
    ax.set_xlabel("Assembly length (mm)")
    ax.set_ylabel("Density")
    ax.set_title("Monte Carlo distribution of the assembly length")
    ax.legend(loc="upper left", fontsize=8)
    res.fig(to_svg(fig))
    return res


# ------------------------------------------------------------------- Weibull
@example("weibull_example", "Weibull life-data analysis of bearing failures")
def weibull_example() -> ExampleResult:
    t = np.array([412, 588, 712, 836, 940, 1050, 1180, 1290, 1460, 1710], float)
    n = len(t)
    c, loc, scale = stats.weibull_min.fit(t, floc=0)
    beta_mle, eta_mle = c, scale
    F = (np.arange(1, n + 1) - 0.3) / (n + 0.4)
    yv = np.log(-np.log(1 - F))
    xv = np.log(t)
    slope, inter = np.polyfit(xv, yv, 1)
    beta_rr, eta_rr = slope, np.exp(-inter / slope)
    b10 = eta_mle * (-np.log(0.9)) ** (1 / beta_mle)
    r500 = np.exp(-(500 / eta_mle) ** beta_mle)
    mttf = eta_mle * gamma(1 + 1 / beta_mle)
    res = ExampleResult("Weibull life-data analysis of bearing failures")
    res.md("Ten bearings were run to failure on a test rig. Failure times (hours):")
    res.md("```text\n" + "  ".join(str(int(v)) for v in t) + "\n```")
    res.md(md_table(["Estimate", "Median-rank regression", "Maximum likelihood"], [
        ["Shape β", f(beta_rr, 2), f"**{f(beta_mle, 2)}**"], ["Scale η (characteristic life, 63.2% failed)", f(eta_rr, 0) + " h", f"**{f(eta_mle, 0)} h**"]], "lrr"))
    res.md(md_table(["Derived quantity (MLE)", "Formula", "Value"], [
        ["B10 life (10% failed)", "η(−ln 0.9)^(1/β)", f"**{f(b10, 0)} h**"], ["Reliability at 500 h", "exp[−(500/η)^β]", f"{r500:.1%}"],
        ["MTTF", "η·Γ(1 + 1/β)", f"{f(mttf, 0)} h"]], "llr"))
    res.md(f"**Interpretation:** β ≈ {beta_mle:.1f} > 1 means **wear-out** (an increasing failure rate), so time-based preventive replacement is effective. Replacing bearings at about the B10 life ({b10:.0f} h) keeps in-service failures to about 10%. With real field data, include the **suspensions** (units still running) in the MLE fit. Ignoring them biases the life estimate downward.")
    fig, ax = new_fig(6.0, 3.3)
    ax.plot(xv, yv, "o", color=BLUE, ms=6, label="Failures (median ranks)")
    xx = np.linspace(np.log(250), np.log(3000), 50)
    ax.plot(xx, beta_mle * (xx - np.log(eta_mle)), color=ORANGE, lw=1.8, label=f"MLE fit: β = {beta_mle:.2f}, η = {eta_mle:.0f} h")
    ticks_p = [0.01, 0.05, 0.1, 0.2, 0.5, 0.632, 0.9, 0.99]
    ax.set_yticks([np.log(-np.log(1 - p)) for p in ticks_p])
    ax.set_yticklabels([f"{p * 100:g}%" for p in ticks_p])
    xt = [300, 500, 1000, 2000, 3000]
    ax.set_xticks(np.log(xt))
    ax.set_xticklabels([str(v) for v in xt])
    ax.set_xlabel("Hours to failure (log scale)")
    ax.set_ylabel("Unreliability F(t)")
    ax.set_title("Weibull probability plot: straight line = Weibull fits")
    ax.legend(fontsize=8, loc="upper left")
    res.fig(to_svg(fig))
    return res


# ----------------------------------------------------------------- bathtub
@example("bathtub_figure", "The bathtub curve built from three failure modes")
def bathtub_figure() -> ExampleResult:
    t = np.linspace(0.5, 120, 500)

    def h(beta, eta):
        return (beta / eta) * (t / eta) ** (beta - 1)

    early = h(0.5, 40) * 0.6
    random = np.full_like(t, 0.01)
    wear = h(6.0, 110)
    total = early + random + wear
    fig, ax = new_fig(6.6, 3.1)
    ax.plot(t, early, color=MUTED, lw=1.2, label="Infant mortality (Weibull β < 1)")
    ax.plot(t, random, color=AQUA, lw=1.2, label="Random failures (constant λ)")
    ax.plot(t, wear, color=ORANGE, lw=1.2, label="Wear-out (Weibull β > 1)")
    ax.plot(t, total, color=BLUE, lw=2.4, label="Total hazard: the 'bathtub'")
    ax.set_ylim(0, 0.08)
    ax.set_xlim(0, 120)
    for x0, x1, lab in ((0, 12, "Early life"), (12, 80, "Useful life"), (80, 120, "Wear-out")):
        ax.text((x0 + x1) / 2, 0.074, lab, ha="center", fontsize=8.5, color=INK_2)
    ax.set_xlabel("Age (e.g. months in service)")
    ax.set_ylabel("Failure rate h(t)")
    ax.set_title("Bathtub curve")
    ax.legend(fontsize=7.5, loc="center right")
    res = ExampleResult("The bathtub curve built from three failure modes")
    res.md("The total hazard (blue) is the sum of three competing failure mechanisms, each with its own Weibull shape:")
    res.fig(to_svg(fig))
    res.md("**Use it to choose countermeasures:** burn-in and better process control for early life; design margin and redundancy for random failures; preventive replacement before wear-out.")
    return res
