"""Computed examples: correlation, regression, logistic regression, PCA, multi-vari."""
from __future__ import annotations

import numpy as np
import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf
from scipy import stats
from statsmodels.stats.outliers_influence import variance_inflation_factor
from statsmodels.stats.stattools import durbin_watson

from . import ExampleResult, example
from ._common import (
    AQUA, AXIS, BLUE, CRITICAL, INK_2, LIMIT, MUTED, ORANGE, SURFACE, f, label_end, md_table, new_fig, p_eq,
    p_fmt, to_svg,
)


# ---------------------------------------------------------- simple regression
@example("correlation_regression", "Correlation and simple linear regression: coating thickness vs line speed")
def correlation_regression() -> ExampleResult:
    rng = np.random.default_rng(1805)
    x = np.round(np.sort(rng.uniform(10, 30, 20)), 1)
    y = np.round(52 - 0.6 * x + rng.normal(0, 1.2, 20), 2)
    df = pd.DataFrame({"speed": x, "thick": y})
    fit = smf.ols("thick ~ speed", df).fit()
    r = np.corrcoef(x, y)[0, 1]
    b0, b1 = fit.params
    se0, se1 = fit.bse
    sse = (fit.resid ** 2).sum()
    sst = ((y - y.mean()) ** 2).sum()
    ssr = sst - sse
    s = np.sqrt(sse / 18)
    x0 = 25.0
    pr = fit.get_prediction(pd.DataFrame({"speed": [x0]})).summary_frame(alpha=0.05).iloc[0]
    res = ExampleResult("Correlation and simple linear regression: coating thickness vs line speed")
    res.md("Twenty production runs: line speed X (m/min) and average coating thickness Y (µm), illustrative data (seed 1805).")
    res.md(md_table(["Statistic", "Value"], [
        ["Pearson r", f(r, 3)],
        ["Test of ρ = 0: t = r√(n−2)/√(1−r²)", f"{f(r * np.sqrt(18) / np.sqrt(1 - r * r), 2)}, {p_eq(fit.pvalues['speed'])}"],
        ["**Fitted line**", f"**Ŷ = {f(b0, 3)} + ({f(b1, 4)})·X**"],
        ["Slope b₁ ± SE (t, p)", f"{f(b1, 4)} ± {f(se1, 4)} (t = {f(b1 / se1, 2)}, {p_eq(fit.pvalues['speed'])})"],
        ["Intercept b₀ ± SE", f"{f(b0, 3)} ± {f(se0, 3)}"],
        ["R² = SSR/SST", f"{f(ssr, 2)} / {f(sst, 2)} = **{f(fit.rsquared, 3)}** (= r²)"],
        ["s (standard error of regression)", f"{f(s, 3)} µm"],
        ["ANOVA F (1, 18)", f"{f(fit.fvalue, 1)}, {p_eq(fit.f_pvalue)}"],
        [f"95% CI for the mean thickness at X = {x0:g}", f"[{f(pr['mean_ci_lower'], 2)}, {f(pr['mean_ci_upper'], 2)}]"],
        [f"95% prediction interval for one run at X = {x0:g}", f"[{f(pr['obs_ci_lower'], 2)}, {f(pr['obs_ci_upper'], 2)}]"],
        ["Residual normality (Shapiro-Wilk)", p_eq(stats.shapiro(fit.resid).pvalue)],
        ["Durbin-Watson (≈ 2 means no autocorrelation)", f(durbin_watson(fit.resid), 2)],
    ], "lr"))
    res.md(f"**Interpretation:** each extra m/min of line speed reduces thickness by about **{f(abs(b1), 2)} µm**. Speed explains {fit.rsquared:.0%} of the run-to-run variation. To keep individual runs above a 34 µm minimum, use the **prediction** interval, not the confidence interval. The residual checks support the model.")
    fig, (ax1, ax2) = new_fig(7.6, 3.1, 1, 2)
    xx = np.linspace(9, 31, 100)
    pf = fit.get_prediction(pd.DataFrame({"speed": xx})).summary_frame(alpha=0.05)
    ax1.fill_between(xx, pf["obs_ci_lower"], pf["obs_ci_upper"], color=AQUA, alpha=0.15, lw=0, label="95% prediction band")
    ax1.fill_between(xx, pf["mean_ci_lower"], pf["mean_ci_upper"], color=ORANGE, alpha=0.25, lw=0, label="95% confidence band")
    ax1.plot(xx, pf["mean"], color=ORANGE, lw=1.8)
    ax1.scatter(x, y, color=BLUE, s=22, zorder=3, label="Runs")
    ax1.set_xlabel("Line speed (m/min)")
    ax1.set_ylabel("Coating thickness (µm)")
    ax1.set_title(f"Fit: R² = {fit.rsquared:.2f}")
    ax1.legend(fontsize=7.5, loc="upper right")
    ax2.scatter(fit.fittedvalues, fit.resid, color=BLUE, s=22)
    ax2.axhline(0, color=INK_2, lw=1)
    ax2.set_xlabel("Fitted value")
    ax2.set_ylabel("Residual")
    ax2.set_title("Residuals vs fits: random, no pattern")
    res.fig(to_svg(fig))
    return res


# -------------------------------------------------------- multiple regression
@example("multiple_regression", "Multiple regression: what drives delivery time?")
def multiple_regression() -> ExampleResult:
    rng = np.random.default_rng(1806)
    n = 40
    dist = np.round(rng.uniform(2, 30, n), 1)
    stops = rng.integers(1, 9, n)
    traffic = np.round(np.clip(0.15 * dist + rng.normal(4, 1.5, n), 0, 10), 1)
    time = np.round(8 + 1.6 * dist + 4.2 * stops + rng.normal(0, 4, n), 1)
    df = pd.DataFrame({"time": time, "dist": dist, "stops": stops, "traffic": traffic})
    full = smf.ols("time ~ dist + stops + traffic", df).fit()
    X = sm.add_constant(df[["dist", "stops", "traffic"]])
    vif = {c: variance_inflation_factor(X.values, i) for i, c in enumerate(X.columns) if c != "const"}
    infl = full.get_influence()
    press = ((full.resid / (1 - infl.hat_matrix_diag)) ** 2).sum()
    pred_r2 = 1 - press / ((time - time.mean()) ** 2).sum()
    red = smf.ols("time ~ dist + stops", df).fit()
    names = {"Intercept": "Intercept", "dist": "Distance (km)", "stops": "Number of stops", "traffic": "Traffic index"}
    rows = [[names[k], f(full.params[k], 3), f(full.bse[k], 3), f(full.tvalues[k], 2), p_fmt(full.pvalues[k]), f(vif[k], 2) if k in vif else ""] for k in full.params.index]
    res = ExampleResult("Multiple regression: what drives delivery time?")
    res.md("Forty delivery routes: time (min) vs distance (km), number of stops and a traffic index (illustrative data, seed 1806).")
    res.md("**Full model:**")
    res.md(md_table(["Term", "Coefficient", "SE", "t", "p", "VIF"], rows, "lrrrrr"))
    res.md(f"R² = {f(full.rsquared, 3)} · adjusted R² = {f(full.rsquared_adj, 3)} · predicted R² (PRESS) = {f(pred_r2, 3)} · s = {f(np.sqrt(full.mse_resid), 2)} min · F = {f(full.fvalue, 1)}, {p_eq(full.f_pvalue)}")
    res.md(
        f"**Model reduction:** the traffic index is not significant ({p_eq(full.pvalues['traffic'])}), and it is partly correlated with distance (VIF {f(vif['traffic'], 2)}). Removing it gives:\n\n"
        f"**Time = {f(red.params['Intercept'], 2)} + {f(red.params['dist'], 3)}·Distance + {f(red.params['stops'], 3)}·Stops**, with adjusted R² = {f(red.rsquared_adj, 3)} (vs {f(full.rsquared_adj, 3)}).\n\n"
        f"**Interpretation:** holding stops constant, each km adds about {f(red.params['dist'], 2)} min. Each stop adds about {f(red.params['stops'], 1)} min, holding distance constant. Route design (fewer stops) is a powerful lever. All VIFs are below 5, so multicollinearity is not a concern."
    )
    fig, (ax1, ax2) = new_fig(7.4, 3.0, 1, 2)
    (osm, osr), (sl, ic, _) = stats.probplot(red.resid, dist="norm")
    ax1.plot(osm, osr, "o", color=BLUE, ms=4)
    ax1.plot(osm, sl * osm + ic, color=INK_2, lw=1)
    ax1.set_title("Normal plot of residuals")
    ax1.set_xlabel("Theoretical quantile")
    ax1.set_ylabel("Residual (min)")
    ax2.scatter(red.fittedvalues, red.resid, color=BLUE, s=20)
    ax2.axhline(0, color=INK_2, lw=1)
    ax2.set_title("Residuals vs fitted values")
    ax2.set_xlabel("Fitted delivery time (min)")
    res.fig(to_svg(fig, "Residual diagnostics of the reduced model: roughly normal, constant spread, no curvature."))
    return res


# ---------------------------------------------------------- logistic regression
@example("logistic_challenger", "Logistic regression on real data: O-ring thermal distress vs launch temperature (Challenger)")
def logistic_challenger() -> ExampleResult:
    temp = np.array([66, 70, 69, 68, 67, 72, 73, 70, 57, 63, 70, 78, 67, 53, 67, 75, 70, 81, 76, 79, 75, 76, 58])
    distress = np.array([0, 1, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 1])
    X = sm.add_constant(temp.astype(float))
    m = sm.Logit(distress, X).fit(disp=0)
    b0, b1 = m.params
    def pr(t):
        return 1 / (1 + np.exp(-(b0 + b1 * t)))
    rows = [[f"{t} °F", f"{pr(t):.1%}"] for t in (81, 70, 65, 60, 53)]
    res = ExampleResult("Logistic regression on real data: O-ring thermal distress vs launch temperature (Challenger)")
    res.md("**Real data:** the 23 Space Shuttle launches before Challenger with recovered boosters. For each: launch temperature (°F), and whether any field-joint O-ring showed thermal distress (1 = yes), as commonly analysed following Dalal, Fowlkes & Hoadley (1989).")
    below = distress[temp < 65]
    above = distress[temp >= 65]
    res.md(f"**Raw pattern:** {below.sum()} of {len(below)} launches below 65 °F had O-ring distress, vs {above.sum()} of {len(above)} launches at 65 °F or above.")
    res.md(md_table(["Logistic model: logit(p) = β₀ + β₁·T", "Estimate"], [
        ["β₀ (intercept)", f(b0, 3)], ["β₁ (per °F)", f"{f(b1, 4)} (p = {p_fmt(m.pvalues[1])})"],
        ["Odds ratio for a 10 °F *drop*", f"e^(10 × {f(-b1, 4)}) = **{f(np.exp(-10 * b1), 1)}×** higher odds of distress"],
        ["McFadden pseudo-R²", f(m.prsquared, 3)]], "lr"))
    res.md("Predicted probability of O-ring thermal distress:")
    res.md(md_table(["Launch temperature", "P(distress)"], rows + [["**36 °F (Challenger launch)**", f"**{pr(36):.2%}**"]], "lr"))
    res.md(
        "**Caveats:** 36 °F is far below every previous launch (53–81 °F), so this is a large extrapolation, and the model predicts distress, not catastrophic failure. "
        "But every reasonable model fitted to the **complete** data points the same way: the risk rises sharply as temperature falls. The charts discussed the night before showed only the flights *with* damage, which hid the pattern."
    )
    fig, ax = new_fig(6.6, 3.1)
    rng = np.random.default_rng(0)
    ax.scatter(temp, distress + rng.uniform(-0.03, 0.03, len(temp)), color=BLUE, s=26, zorder=3, label="Previous flights (jittered)")
    tt = np.linspace(30, 85, 300)
    ax.plot(tt, pr(tt), color=ORANGE, lw=1.8, label="Fitted logistic curve")
    ax.axvline(36, color=CRITICAL, lw=1.2)
    ax.text(36.6, 0.55, "Challenger launch\n≈ 36 °F", color=CRITICAL, fontsize=8.5)
    ax.axvspan(53, 81, color=AXIS, alpha=0.25, lw=0)
    ax.text(67, 0.42, "range of\nprevious launches", ha="center", fontsize=8, color=INK_2)
    ax.set_xlabel("Launch temperature (°F)")
    ax.set_ylabel("P(O-ring thermal distress)")
    ax.set_yticks([0, 0.25, 0.5, 0.75, 1.0])
    ax.legend(loc="center right", fontsize=8)
    ax.set_title("Including all flights reveals the temperature effect")
    res.fig(to_svg(fig))
    return res


# ------------------------------------------------------------------------ PCA
@example("pca_example", "Principal component analysis of six correlated part measurements")
def pca_example() -> ExampleResult:
    rng = np.random.default_rng(1933)
    n = 120
    batch = np.repeat([0, 1], n // 2)
    size = rng.normal(0, 1, n)
    hard = rng.normal(0, 1, n) + 1.4 * batch
    X = np.column_stack([
        size + rng.normal(0, 0.35, n), 0.9 * size + rng.normal(0, 0.4, n), 0.8 * size + rng.normal(0, 0.45, n),
        0.85 * size + 0.2 * hard + rng.normal(0, 0.4, n), hard + rng.normal(0, 0.35, n), 0.9 * hard + rng.normal(0, 0.45, n)])
    names = ["Length", "Width", "Height", "Weight", "Hardness", "Tensile strength"]
    Z = (X - X.mean(0)) / X.std(0, ddof=1)
    C = np.corrcoef(Z, rowvar=False)
    evals, evecs = np.linalg.eigh(C)
    order = np.argsort(evals)[::-1]
    evals, evecs = evals[order], evecs[:, order]
    for j in range(evecs.shape[1]):
        if evecs[np.argmax(np.abs(evecs[:, j])), j] < 0:
            evecs[:, j] *= -1
    scores = Z @ evecs
    pct = evals / evals.sum() * 100
    res = ExampleResult("Principal component analysis of six correlated part measurements")
    res.md("120 cast parts, 6 measured characteristics, from two raw-material batches (illustrative data, seed 1933). The variables are standardized, so PCA uses the correlation matrix.")
    res.md(md_table(["Component", "Eigenvalue", "% variance", "Cumulative %"], [[f"PC{i + 1}", f(evals[i], 3), f(pct[i], 1), f(pct[:i + 1].sum(), 1)] for i in range(6)], "lrrr"))
    res.md(md_table(["Variable", "PC1 loading", "PC2 loading"], [[nm, f(evecs[i, 0], 3), f(evecs[i, 1], 3)] for i, nm in enumerate(names)], "lrr"))
    res.md(f"**Interpretation:** two components (eigenvalue > 1) explain **{pct[:2].sum():.0f}%** of the variation. PC1 loads on length, width, height and weight, a **'size'** factor. PC2 loads on hardness and tensile strength, a **'material'** factor. The score plot separates the two raw-material batches along PC2, which points the investigation at the material, not the casting dimensions. Six correlated charts can be monitored as two uncorrelated indices.")
    fig, (ax1, ax2) = new_fig(7.6, 3.1, 1, 2)
    xs = np.arange(1, 7)
    ax1.bar(xs, pct, color=BLUE, width=0.6, label="% variance")
    ax1.plot(xs, np.cumsum(pct), color=ORANGE, marker="o", lw=1.6, label="Cumulative %")
    ax1.set_xticks(xs)
    ax1.set_xticklabels([f"PC{i}" for i in xs])
    ax1.set_ylim(0, 105)
    ax1.set_ylabel("% of total variance")
    ax1.set_title("Scree plot")
    ax1.legend(fontsize=7.5, loc="center right")
    for b, col, lab in ((0, BLUE, "Batch 1"), (1, ORANGE, "Batch 2")):
        ax2.scatter(scores[batch == b, 0], scores[batch == b, 1], s=16, color=col, alpha=0.8, label=lab, edgecolor="none")
    ax2.axhline(0, color=AXIS, lw=0.8)
    ax2.axvline(0, color=AXIS, lw=0.8)
    ax2.set_xlabel("PC1 score ('size')")
    ax2.set_ylabel("PC2 score ('material')")
    ax2.set_title("Score plot")
    ax2.legend(fontsize=7.5)
    res.fig(to_svg(fig))
    return res


# ------------------------------------------------------------------ multi-vari
@example("multi_vari_example", "Multi-vari study: positional, cyclical or temporal variation?")
def multi_vari_example() -> ExampleResult:
    rng = np.random.default_rng(1950)
    times = ["08:00", "11:00", "14:00", "17:00"]
    drift = [0.000, 0.010, 0.019, 0.027]
    pos_eff = np.array([-0.0015, 0.0, 0.0015])
    data = np.zeros((4, 5, 3))
    for t in range(4):
        for p in range(5):
            part = rng.normal(0, 0.0025)
            data[t, p, :] = 20.000 + drift[t] + part + pos_eff + rng.normal(0, 0.0010, 3)
    within_rng = np.ptp(data, axis=2).mean()
    part_means = data.mean(axis=2)
    ptp_rng = np.ptp(part_means, axis=1).mean()
    time_means = part_means.mean(axis=1)
    time_rng = np.ptp(time_means)
    v_pos = data.var(axis=2, ddof=1).mean()
    v_part = max(0.0, part_means.var(axis=1, ddof=1).mean() - v_pos / 3)
    v_time = max(0.0, time_means.var(ddof=1) - part_means.var(axis=1, ddof=1).mean() / 5)
    tot = v_pos + v_part + v_time
    res = ExampleResult("Multi-vari study: positional, cyclical or temporal variation?")
    res.md("Shaft diameters: every 3 hours, **5 consecutive shafts** were measured at **3 positions** along the shaft (60 measurements; illustrative data with a temperature drift, seed 1950).")
    res.md(md_table(["Family of variation", "What it compares", "Average range (µm)", "Variance estimate (µm²)", "Share"], [
        ["Positional (within part)", "3 positions on the same shaft", f(within_rng * 1000, 1), f(v_pos * 1e6, 2), f"{v_pos / tot:.0%}"],
        ["Cyclical (part to part)", "consecutive shafts at the same time", f(ptp_rng * 1000, 1), f(v_part * 1e6, 2), f"{v_part / tot:.0%}"],
        ["Temporal (time to time)", "averages of the 4 time periods", f(time_rng * 1000, 1), f(v_time * 1e6, 2), f"**{v_time / tot:.0%}**"],
    ], "llrrr"))
    res.md("**Conclusion:** the **temporal** family dominates. The diameter grows steadily during the day (warm-up and thermal drift), while within-part taper and part-to-part differences are small. The search for the root cause should focus on time-dependent Xs (coolant temperature, spindle warm-up, tool wear), not on the fixture or the material. This is exactly what the example project found ([[project_cnc_shaft_variation]]).")
    fig, ax = new_fig(7.0, 3.2)
    x0 = 0
    centers = []
    for t in range(4):
        xs = x0 + np.arange(5)
        for p in range(5):
            ax.plot([xs[p]] * 2, [data[t, p].min(), data[t, p].max()], color=MUTED, lw=1.2)
            ax.plot([xs[p]] * 3, data[t, p], "o", color=BLUE, ms=3.2)
        ax.plot(xs, part_means[t], color=ORANGE, lw=1.2, marker="_", ms=10)
        centers.append((xs.mean(), time_means[t]))
        ax.text(xs.mean(), 19.995, times[t], ha="center", fontsize=8.5, color=INK_2)
        x0 += 7
    cx, cy = zip(*centers)
    ax.plot(cx, cy, color=INK_2, lw=2, marker="s", ms=6, label="Time-period means")
    ax.set_xticks([])
    ax.set_ylabel("Diameter (mm)")
    ax.set_ylim(19.993, data.max() + 0.004)
    ax.set_title("Multi-vari chart: vertical bars = positions within a part; groups = time periods")
    ax.legend(loc="upper left", fontsize=8)
    res.fig(to_svg(fig))
    return res
