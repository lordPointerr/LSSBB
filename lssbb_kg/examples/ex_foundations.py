"""Computed examples: foundations, business measures, Define tools, flow & yield metrics."""
from __future__ import annotations

import networkx as nx
import numpy as np
from scipy import optimize, stats

from . import ExampleResult, example
from ._common import (
    AQUA, AXIS, BLUE, CRITICAL, INK_2, MUTED, ORANGE, f, label_end, md_table, new_fig, p_fmt, to_svg,
)


# ------------------------------------------------------------------ funnel
@example("funnel_rules", "Deming's four funnel rules, simulated")
def funnel_rules() -> ExampleResult:
    rng = np.random.default_rng(1950)
    reps, steps = 4000, 50
    e = rng.normal(0.0, 1.0, size=(reps, steps))

    def simulate(rule: int, noise: np.ndarray) -> np.ndarray:
        z = np.zeros(noise.shape[0])
        out = np.empty_like(noise)
        for k in range(noise.shape[1]):
            y = z + noise[:, k]
            out[:, k] = y
            if rule == 1:
                z = np.zeros_like(z)
            elif rule == 2:
                z = z - y
            elif rule == 3:
                z = -y
            else:
                z = y
        return out

    sims = {r: simulate(r, e) for r in (1, 2, 3, 4)}
    rows = [
        ["1", "Leave the funnel over the target", f(sims[1].std(), 2), f(sims[1][:, -1].std(), 2), "Stable; σ = 1 (baseline)"],
        ["2", "Move funnel by −(last error) from its current position", f(sims[2][:, 1:].std(), 2), f(sims[2][:, -1].std(), 2), "Stable but σ ≈ √2 = 1.41"],
        ["3", "Set funnel at −(last error) relative to target", "grows", f(sims[3][:, -1].std(), 2), "Unstable: swings grow like √k"],
        ["4", "Set funnel over the last landing spot", "grows", f(sims[4][:, -1].std(), 2), "Random walk: drifts away like √k"],
    ]
    res = ExampleResult("Deming's four funnel rules, simulated")
    res.md(
        "Each drop lands at *funnel position + random error* (error σ = 1, target = 0). "
        f"The four adjustment rules are simulated over {steps} drops, repeated {reps:,} times (seed 1950):"
    )
    res.md(md_table(["Rule", "Adjustment", "σ of all drops", "σ at drop 50", "Behaviour"], rows, "llrrl"))
    fig, axes = new_fig(7.2, 4.4, 2, 2, sharex=True)
    titles = {1: "Rule 1 · no adjustment", 2: "Rule 2 · compensate from last position",
              3: "Rule 3 · compensate from target", 4: "Rule 4 · aim at last result"}
    x = np.arange(1, steps + 1)
    for ax, r in zip(axes.flat, (1, 2, 3, 4)):
        ax.plot(x, sims[r][0], color=BLUE, lw=1.3, marker="o", ms=2.8)
        ax.axhline(0, color=INK_2, lw=0.9)
        ax.set_title(titles[r], fontsize=9.5)
    for ax in axes[1]:
        ax.set_xlabel("Drop number")
    for ax in axes[:, 0]:
        ax.set_ylabel("Landing position")
    res.fig(to_svg(fig, "One simulated run of 50 drops per rule. Every adjustment rule makes the result worse than leaving a stable process alone."))
    res.md(
        "**Interpretation:** any rule that reacts to individual results of a stable process (rules 2–4) increases "
        "variation. Rule 2 doubles the variance; rules 3 and 4 make the process unstable. The cure is to leave a stable "
        "process alone and improve the system, or to react only to statistical signals ([[control_chart]])."
    )
    return res


# --------------------------------------------------------------- red beads
@example("red_bead_sim", "Red bead experiment: 6 willing workers, 4 days")
def red_bead_sim() -> ExampleResult:
    rng = np.random.default_rng(1982)
    workers = ["Ann", "Bob", "Chen", "Dee", "Eva", "Femi"]
    counts = rng.binomial(50, 0.20, size=(len(workers), 4))
    pbar = counts.sum() / (counts.size * 50)
    npbar = 50 * pbar
    sd = np.sqrt(50 * pbar * (1 - pbar))
    ucl, lcl = npbar + 3 * sd, max(0.0, npbar - 3 * sd)
    rows = [[w] + [int(c) for c in counts[i]] + [int(counts[i].sum())] for i, w in enumerate(workers)]
    best_day1 = workers[int(np.argmin(counts[:, 0]))]
    best_day4 = workers[int(np.argmin(counts[:, 3]))]
    res = ExampleResult("Red bead experiment: 6 willing workers, 4 days")
    res.md("Each worker scoops 50 beads per day from a box with 20% red beads (binomial simulation, seed 1982). Red beads found:")
    res.md(md_table(["Worker", "Day 1", "Day 2", "Day 3", "Day 4", "Total"], rows, "lrrrrr"))
    res.md(
        f"np̄ = {f(npbar, 2)} red beads; σ = √(n·p̄·(1 − p̄)) = {f(sd, 2)}; **UCL = {f(ucl, 1)}**, LCL = {f(lcl, 1)}. "
        f"All {counts.size} results lie inside the limits. The 'best worker' was **{best_day1}** on day 1 and **{best_day4}** on day 4: "
        "rankings are random. Rewarding or punishing workers here would be pure noise-chasing."
    )
    fig, ax = new_fig(7.0, 3.0)
    y = counts.T.flatten()
    x = np.arange(1, len(y) + 1)
    ax.plot(x, y, color=BLUE, marker="o", ms=4, lw=1.2)
    for lim, lab in ((ucl, f"UCL {ucl:.1f}"), (npbar, f"CL {npbar:.1f}"), (lcl, f"LCL {lcl:.1f}")):
        ax.axhline(lim, color=INK_2 if lab.startswith("CL") else MUTED, lw=1.0, ls="-" if lab.startswith("CL") else (0, (4, 3)))
        label_end(ax, None, lim, lab)
    for d in range(1, 4):
        ax.axvline(d * len(workers) + 0.5, color=AXIS, lw=0.8)
    ax.set_xlim(0.3, len(y) + 0.7)
    ax.set_xticks(x)
    ax.set_xticklabels([w[0] for w in workers] * 4, fontsize=7.5)
    ax.set_xlabel("Worker (grouped by day 1 → day 4)")
    ax.set_ylabel("Red beads per paddle")
    ax.set_title("np chart of red beads: every point is common-cause variation")
    res.fig(to_svg(fig))
    return res


# ------------------------------------------------------------ sigma table
@example("sigma_table", "Sigma level ↔ DPMO ↔ yield (1.5σ shift convention)")
def sigma_table() -> ExampleResult:
    levels = np.arange(1.0, 6.01, 0.5)
    rows = []
    for s in levels:
        dpmo = (1 - stats.norm.cdf(s - 1.5)) * 1e6
        rows.append([f"{s:.1f}", f"{s - 1.5:.1f}", f(dpmo, 1 if dpmo < 10 else 0), f"{100 - dpmo / 1e4:.5f}%"])
    rev = []
    for d in [500000, 308538, 100000, 66807, 10000, 6210, 1000, 233, 100, 10, 3.4]:
        z = stats.norm.ppf(1 - d / 1e6)
        rev.append([f(d, 1 if d < 10 else 0), f(z, 2), f(z + 1.5, 2)])
    res = ExampleResult("Sigma level ↔ DPMO ↔ yield (1.5σ shift convention)")
    res.md("Computed with DPMO = (1 − Φ(σ − 1.5)) × 10⁶:")
    res.md(md_table(["Sigma level (short-term)", "Long-term Z", "DPMO", "Yield"], rows, "rrrr"))
    res.md("Reverse lookup, sigma level = Φ⁻¹(1 − DPMO/10⁶) + 1.5:")
    res.md(md_table(["DPMO", "Long-term Z", "Sigma level"], rev, "rrr"))
    fig, ax = new_fig(6.2, 3.0)
    s = np.linspace(1, 6.5, 200)
    ax.semilogy(s, (1 - stats.norm.cdf(s - 1.5)) * 1e6, color=BLUE, lw=1.8)
    for lv in (3, 4, 5, 6):
        d = (1 - stats.norm.cdf(lv - 1.5)) * 1e6
        ax.plot(lv, d, "o", color=BLUE, ms=6)
        ax.annotate(f"{lv}σ: {d:,.1f}" if d < 10 else f"{lv}σ: {d:,.0f}", (lv, d), xytext=(6, 4), textcoords="offset points", fontsize=8.5, color=INK_2)
    ax.set_xlabel("Sigma level (with 1.5σ shift)")
    ax.set_ylabel("DPMO (log scale)")
    ax.set_title("Each sigma step cuts defects by roughly an order of magnitude or more")
    res.fig(to_svg(fig))
    return res


# --------------------------------------------------------------- DPMO/RTY
@example("dpmo_rty", "DPU, DPMO, first-pass yield and rolled throughput yield for a 5-step PCB process")
def dpmo_rty() -> ExampleResult:
    steps = [("Solder paste print", 40, 200), ("Component placement", 25, 150), ("Reflow soldering", 60, 200),
             ("Manual through-hole", 35, 20), ("Final test & pack", 15, 10)]
    units = 1000
    rows, cum, cum_list = [], 1.0, []
    tot_d = sum(s[1] for s in steps)
    tot_o = sum(s[2] for s in steps)
    for name, d, o in steps:
        dpu = d / units
        fpy = np.exp(-dpu)
        cum *= fpy
        cum_list.append(cum)
        dpmo = d / (units * o) * 1e6
        rows.append([name, d, o, f(dpu, 3), f(dpmo, 0), f(stats.norm.ppf(1 - dpmo / 1e6) + 1.5, 2), f"{fpy * 100:.2f}%"])
    rty = cum
    total_dpu = tot_d / units
    dpmo_all = tot_d / (units * tot_o) * 1e6
    res = ExampleResult("DPU, DPMO, first-pass yield and rolled throughput yield for a 5-step PCB process")
    res.md(f"Illustrative data: {units:,} boards; defects found at each step; opportunities per board at each step. FPY per step uses the Poisson model FPY = e^(−DPU).")
    res.md(md_table(["Step", "Defects", "Opp./unit", "DPU", "DPMO", "σ level", "FPY"], rows, "lrrrrrr"))
    res.md(
        f"- Total DPU = {f(total_dpu, 3)}, so **RTY = e^(−{f(total_dpu, 3)}) = {rty * 100:.1f}%**: about "
        f"{(1 - rty) * 100:.0f} boards in 100 need at least one repair (the [[hidden_factory]]).\n"
        f"- Overall DPMO = {tot_d} ÷ ({units:,} × {tot_o}) × 10⁶ = **{f(dpmo_all, 0)}**, about "
        f"**{f(stats.norm.ppf(1 - dpmo_all / 1e6) + 1.5, 2)}σ**.\n"
        f"- Normalized yield = RTY^(1/5) = **{rty ** 0.2 * 100:.2f}%** per step.\n"
        "- Note the contrast: the DPMO looks excellent (4.9σ) because there are many opportunities per board, yet 16% of boards need rework. "
        "Choose the metric that answers your question."
    )
    fig, ax = new_fig(6.4, 3.0)
    xs = np.arange(len(steps) + 1)
    ys = [100] + [c * 100 for c in cum_list]
    ax.plot(xs, ys, color=BLUE, marker="o", ms=6, lw=1.8)
    for xi, yi in zip(xs[1:], ys[1:]):
        ax.annotate(f"{yi:.1f}%", (xi, yi), xytext=(0, 7), textcoords="offset points", ha="center", fontsize=8.5, color=INK_2)
    ax.set_xticks(xs)
    ax.set_xticklabels(["Start"] + [s[0].replace(" ", "\n", 1) for s in steps], fontsize=7.8)
    ax.set_ylabel("Boards still defect-free (%)")
    ax.set_ylim(80, 102)
    ax.set_title("Rolled throughput yield erodes step by step")
    res.fig(to_svg(fig))
    return res


# ---------------------------------------------------------------- NPV/IRR
@example("npv_irr_example", "NPV, IRR, ROI and payback for an improvement project")
def npv_irr_example() -> ExampleResult:
    invest, saving, years, r = 120_000, 50_000, 4, 0.10
    cfs = [-invest] + [saving] * years
    disc = [cf / (1 + r) ** t for t, cf in enumerate(cfs)]
    npv = sum(disc)
    irr = optimize.brentq(lambda rate: sum(cf / (1 + rate) ** t for t, cf in enumerate(cfs)), -0.9, 5)
    cum = np.cumsum(cfs)
    cumd = np.cumsum(disc)
    payback = invest / saving

    def frac_payback(c):
        for t in range(1, len(c)):
            if c[t] >= 0:
                return t - 1 + (-c[t - 1]) / (c[t] - c[t - 1])
        return float("nan")

    roi = (saving * years - invest) / invest
    rows = [[t, f(cfs[t], 0), f(1 / (1 + r) ** t, 4), f(disc[t], 0), f(cum[t], 0), f(cumd[t], 0)] for t in range(len(cfs))]
    res = ExampleResult("NPV, IRR, ROI and payback for an improvement project")
    res.md(f"A project costs **${invest:,}** now and saves **${saving:,} per year** for {years} years. Discount rate = {r:.0%}.")
    res.md(md_table(["Year", "Cash flow ($)", "Discount factor", "PV ($)", "Cumulative ($)", "Cumulative PV ($)"], rows, "rrrrrr"))
    res.md(
        f"- **NPV** = Σ PV = **${npv:,.0f}** > 0, so the project creates value.\n"
        f"- **IRR** = **{irr * 100:.1f}%** (the rate that makes NPV = 0, solved numerically), above the 10% hurdle rate.\n"
        f"- **Simple payback** = {invest:,} ÷ {saving:,} = **{payback:.1f} years**; discounted payback ≈ **{frac_payback(cumd):.1f} years**.\n"
        f"- **ROI** (undiscounted, 4 years) = ({saving * years:,} − {invest:,}) ÷ {invest:,} = **{roi * 100:.1f}%**."
    )
    fig, ax = new_fig(6.4, 3.0)
    yrs = np.arange(len(cfs))
    ax.plot(yrs, cum / 1000, color=BLUE, marker="o", lw=1.8, label="Cumulative cash flow")
    ax.plot(yrs, cumd / 1000, color=ORANGE, marker="o", lw=1.8, label="Cumulative discounted cash flow")
    ax.axhline(0, color=INK_2, lw=0.9)
    ax.legend(loc="upper left")
    label_end(ax, yrs[-1] + 0.05, cum[-1] / 1000, f"${cum[-1] / 1000:.0f}k")
    label_end(ax, yrs[-1] + 0.05, cumd[-1] / 1000, f"NPV ${npv / 1000:.1f}k")
    ax.set_xlim(-0.2, yrs[-1] + 0.9)
    ax.set_xlabel("Year")
    ax.set_ylabel("$ thousands")
    ax.set_title("Payback is where each curve crosses zero")
    res.fig(to_svg(fig))
    return res


# ------------------------------------------------------------------- Kano
@example("kano_figure", "Kano model: curves and a survey classification")
def kano_figure() -> ExampleResult:
    data = {
        "Clean, well-maintained room": dict(A=1, O=6, M=28, I=4, R=0, Q=1),
        "Fast, reliable Wi-Fi": dict(A=5, O=22, M=8, I=5, R=0, Q=0),
        "Personalized welcome note": dict(A=21, O=3, M=1, I=14, R=1, Q=0),
        "Brand of pen on the desk": dict(A=3, O=1, M=1, I=33, R=2, Q=0),
    }
    names = {"A": "Attractive", "O": "One-dimensional", "M": "Must-be", "I": "Indifferent", "R": "Reverse", "Q": "Questionable"}
    rows, pts = [], []
    for feat, c in data.items():
        cat = max(c, key=c.get)
        base = c["A"] + c["O"] + c["M"] + c["I"]
        better = (c["A"] + c["O"]) / base
        worse = -(c["O"] + c["M"]) / base
        pts.append((feat, better, worse))
        rows.append([feat, c["A"], c["O"], c["M"], c["I"], c["R"], c["Q"], f"**{names[cat]}**", f(better, 2), f(worse, 2)])
    res = ExampleResult("Kano model: curves and a survey classification")
    res.md("Illustrative hotel survey: 40 guests answered the functional/dysfunctional question pair for each feature, classified with the Kano evaluation table.")
    res.md(md_table(["Feature", "A", "O", "M", "I", "R", "Q", "Category", "Better (CS+)", "Worse (CS−)"], rows, "lrrrrrrlrr"))
    res.md("**Reading the coefficients:** *Better* near 1 means delivering the feature delights. *Worse* near −1 means missing it causes dissatisfaction. Must-be features have high |Worse| and low Better; attractive features the reverse.")
    fig, (ax1, ax2) = new_fig(7.4, 3.3, 1, 2)
    x = np.linspace(-1, 1, 200)
    ax1.plot(x, x, color=BLUE, lw=2, label="One-dimensional")
    ax1.plot(x, -np.exp(-3 * (x + 1)) + 0.05, color=ORANGE, lw=2, label="Must-be")
    ax1.plot(x, np.exp(3 * (x - 1)) - 0.05, color=AQUA, lw=2, label="Attractive")
    ax1.axhline(0, color=AXIS, lw=0.8)
    ax1.axvline(0, color=AXIS, lw=0.8)
    ax1.set_xlabel("Requirement fulfilled →")
    ax1.set_ylabel("Customer satisfaction →")
    ax1.set_xticks([])
    ax1.set_yticks([])
    ax1.legend(loc="upper left", fontsize=8)
    ax1.set_title("Kano curves")
    for (feat, b, w) in pts:
        ax2.plot(abs(w), b, "o", color=BLUE, ms=7)
        short = {"Clean, well-maintained room": "Clean room", "Fast, reliable Wi-Fi": "Fast Wi-Fi",
                 "Personalized welcome note": "Welcome note", "Brand of pen on the desk": "Pen brand"}[feat]
        ax2.annotate(short, (abs(w), b), xytext=(-6, 6), textcoords="offset points", ha="right" if abs(w) > 0.6 else "left", fontsize=8.2, color=INK_2)
    ax2.set_xlim(0, 1)
    ax2.set_ylim(0, 1)
    ax2.axhline(0.5, color=AXIS, lw=0.8)
    ax2.axvline(0.5, color=AXIS, lw=0.8)
    ax2.set_xlabel("|Worse|: dissatisfaction if missing")
    ax2.set_ylabel("Better: satisfaction if present")
    ax2.set_title("Satisfaction coefficients")
    res.fig(to_svg(fig))
    return res


# ------------------------------------------------------------- CPM / PERT
@example("cpm_pert_example", "Critical path and PERT probability for a DMAIC project plan")
def cpm_pert_example() -> ExampleResult:
    tasks = {  # id: (name, a, m, b, predecessors)
        "A": ("Charter & SIPOC", 2, 3, 5, []),
        "B": ("VOC interviews", 3, 5, 9, ["A"]),
        "C": ("Data collection plan", 1, 2, 3, ["A"]),
        "D": ("MSA (Gage R&R)", 2, 3, 6, ["C"]),
        "E": ("Baseline data collection", 4, 5, 8, ["D"]),
        "F": ("Detailed process map", 2, 3, 4, ["A"]),
        "G": ("Root-cause analysis", 3, 5, 9, ["B", "E", "F"]),
        "H": ("Analyze tollgate report", 1, 1, 2, ["G"]),
    }
    te = {k: (a + 4 * m + b) / 6 for k, (_, a, m, b, _) in tasks.items()}
    var = {k: ((b - a) / 6) ** 2 for k, (_, a, _, b, _) in tasks.items()}
    g = nx.DiGraph()
    for k, (_, _, _, _, preds) in tasks.items():
        g.add_node(k)
        for p in preds:
            g.add_edge(p, k)
    order = list(nx.topological_sort(g))
    es, ef = {}, {}
    for k in order:
        es[k] = max((ef[p] for p in g.predecessors(k)), default=0.0)
        ef[k] = es[k] + te[k]
    T = max(ef.values())
    lf, ls = {}, {}
    for k in reversed(order):
        lf[k] = min((ls[s] for s in g.successors(k)), default=T)
        ls[k] = lf[k] - te[k]
    slack = {k: ls[k] - es[k] for k in tasks}
    crit = [k for k in order if abs(slack[k]) < 1e-9]
    sigma = np.sqrt(sum(var[k] for k in crit))
    deadline = 22
    prob = stats.norm.cdf((deadline - T) / sigma)
    rows = [[k, tasks[k][0], ", ".join(tasks[k][4]) or "–", f"{tasks[k][1]}/{tasks[k][2]}/{tasks[k][3]}", f(te[k], 2), f(es[k], 2), f(ef[k], 2), f(ls[k], 2), f(lf[k], 2), f(slack[k], 2), "**yes**" if k in crit else ""] for k in order]
    res = ExampleResult("Critical path and PERT probability for a DMAIC project plan")
    res.md("Durations in working days (optimistic a / most likely m / pessimistic b); tₑ = (a + 4m + b)/6.")
    res.md(md_table(["ID", "Task", "Pred.", "a/m/b", "tₑ", "ES", "EF", "LS", "LF", "Slack", "Critical"], rows, "llllrrrrrrl"))
    res.md(
        f"- **Critical path:** {' → '.join(crit)}, expected duration **{T:.2f} days**.\n"
        f"- σ_path = √Σσ² (critical tasks) = **{sigma:.2f} days**.\n"
        f"- P(finish within {deadline} days) = Φ(({deadline} − {T:.2f}) / {sigma:.2f}) = **{prob * 100:.0f}%**.\n"
        f"- Tasks B and F have slack: delaying them by less than their slack does not delay the project. Speeding them up does not help either."
    )
    fig, ax = new_fig(6.8, 3.2)
    for i, k in enumerate(order):
        ax.barh(i, te[k], left=es[k], height=0.55, color=BLUE if k in crit else AXIS, edgecolor="none")
        ax.text(ef[k] + 0.2, i, f"{k} {tasks[k][0]}", va="center", fontsize=8.2, color=INK_2)
    ax.set_yticks([])
    ax.invert_yaxis()
    ax.set_xlim(0, T + 9)
    ax.set_xlabel("Working days")
    ax.set_title("Schedule (ES → EF): critical tasks in blue")
    res.fig(to_svg(fig))
    return res


# ------------------------------------------------------------ Little's law
@example("littles_law_example", "Little's Law verified by simulation, and why high utilization creates queues")
def littles_law_example() -> ExampleResult:
    rng = np.random.default_rng(1961)

    def simulate(lam: float, mu: float, n: int, cs: float = 1.0):
        inter = rng.exponential(1 / lam, n)
        arrivals = np.cumsum(inter)
        if cs == 0:
            service = np.full(n, 1 / mu)
        else:
            service = rng.exponential(1 / mu, n)
        start = np.empty(n)
        dep = np.empty(n)
        free = 0.0
        for i in range(n):
            start[i] = max(arrivals[i], free)
            dep[i] = start[i] + service[i]
            free = dep[i]
        return arrivals, start, dep, service

    lam, mu, n = 0.8, 1.0, 120_000
    arr, start, dep, svc = simulate(lam, mu, n)
    warm = n // 10
    a, d = arr[warm:], dep[warm:]
    W = float(np.mean(d - a))
    horizon = (a[0], a[-1])
    lam_hat = len(a) / (horizon[1] - horizon[0])
    probe = rng.uniform(horizon[0] + 50, horizon[1] - 50, 20_000)
    order_a = np.sort(a)
    order_d = np.sort(d)
    L_obs = float(np.mean(np.searchsorted(order_a, probe) - np.searchsorted(order_d, probe)))
    res = ExampleResult("Little's Law verified by simulation, and why high utilization creates queues")
    res.md(
        f"A single-server queue (a call agent or a machine) is simulated with Poisson arrivals at λ = {lam}/min and exponential service at "
        f"μ = {mu}/min (utilization ρ = {lam / mu:.0%}), for {n:,} customers (seed 1961). WIP is measured **independently** by "
        "sampling the number of customers in the system at 20,000 random times:"
    )
    rows = [["Average number in system (sampled), L", f(L_obs, 2)],
            ["Arrival (throughput) rate, λ", f(lam_hat, 3) + " /min"],
            ["Average time in system, W", f(W, 2) + " min"],
            ["λ × W", f(lam_hat * W, 2)],
            ["Theory for M/M/1: L = ρ/(1 − ρ)", f((lam / mu) / (1 - lam / mu), 2)]]
    res.md(md_table(["Quantity", "Value"], rows, "lr"))
    res.md("L ≈ λ·W, as Little's Law requires. To cut the time in system without speeding up service, cut WIP (arrivals released), or reduce variability.")
    rhos = np.array([0.3, 0.5, 0.7, 0.8, 0.9, 0.95])
    sim_mm1, sim_md1 = [], []
    for rho in rhos:
        for cs, store in ((1.0, sim_mm1), (0.0, sim_md1)):
            ar, st, dp, _ = simulate(rho * mu, mu, 60_000, cs)
            store.append(float(np.mean(st[6000:] - ar[6000:])))
    rr = np.linspace(0.05, 0.96, 200)
    fig, ax = new_fig(6.4, 3.2)
    ax.plot(rr, rr / (1 - rr), color=BLUE, lw=1.8, label="Random service times (M/M/1, Cs = 1)")
    ax.plot(rr, rr / (2 * (1 - rr)), color=ORANGE, lw=1.8, label="Constant service times (M/D/1, Cs = 0)")
    ax.plot(rhos, sim_mm1, "o", color=BLUE, ms=5)
    ax.plot(rhos, sim_md1, "o", color=ORANGE, ms=5)
    ax.set_ylim(0, 20)
    ax.set_xlabel("Utilization ρ")
    ax.set_ylabel("Average wait in queue (× service time)")
    ax.set_title("Queues explode as utilization approaches 100%")
    ax.legend(loc="upper left")
    res.fig(to_svg(fig, "Lines: queueing theory. Dots: simulation. Halving service-time variability halves the wait at any utilization."))
    rows2 = [[f"{rho:.0%}", f(m1, 2), f(m2, 2)] for rho, m1, m2 in zip(rhos, sim_mm1, sim_md1)]
    res.md(md_table(["Utilization", "Wait, random service (sim.)", "Wait, constant service (sim.)"], rows2, "rrr"))
    res.md("**Lean + Six Sigma in one picture:** lower utilization at the constraint (Lean, TOC) and lower variability (Six Sigma) both shorten queues dramatically.")
    return res
