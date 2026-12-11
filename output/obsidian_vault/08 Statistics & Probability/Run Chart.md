---
id: run_chart
type: Chart
domain: "Statistics & Probability"
aliases: ["Run chart", "run sequence plot", "line chart with median"]
tags: [lssbb/Chart, domain/statistics, phase/measure, phase/improve, phase/control]
bok: "ASQ CSSBB V.D.3"
---
# Run Chart

> A time-ordered plot of individual values or summaries with the median as the centre line. Run rules (shifts, trends, too few or too many runs, astronomical points) detect non-random patterns without needing control limits.

### Run chart rules (common healthcare-improvement set)
1. **Shift:** 6 or more consecutive points all above or all below the median (points on the median are skipped).
2. **Trend:** 5 or more consecutive points all increasing or all decreasing.
3. **Too few or too many runs:** a run is a series of points on one side of the median. Compare the number of runs with a table (or the [[Runs Test]]). Too few means clustering or shifts; too many means oscillation or sampled mixtures.
4. **Astronomical point:** an obviously extreme value (judgment).

**When to use it:** at the start of a project (little data, no stable baseline yet), for quick before/after views, and with stakeholders who are new to control charts. With 20+ points from a stable period, upgrade to a [[Control Chart]].


> [!example] Computed worked example: Run chart with run rules and a runs test

> Thirty days of average order-processing time (minutes). A new intake form was introduced on day 19 (illustrative data):
>
> ```text
> 40.8  42.8  43.8  39.1  44.3  42.8  44.3  42.8  45.5  39.2
> 47.3  45.6  40.2  44.0  43.3  36.8  43.8  40.2  35.7  34.7
> 35.2  36.7  36.8  31.8  35.7  32.5  32.7  35.5  39.1  38.4
> ```
>
> | Statistic | Value |
> | :--- | ---: |
> | Median (centre line) | 39.70 |
> | Points above / below median | 15 / 15 |
> | Number of runs observed | 8 |
> | Expected runs if random | 16.0 |
> | Runs test Z | −2.97 |
> | P(this few runs by chance), one-sided | 0.0015 |
> | Longest run on one side of the median | 12 |
>
> **Verdict:** far fewer runs than expected (p = 0.0015) and a run of 12 points on one side of the median (a shift needs ≥ 6) indicate a **non-random shift**. It coincides with the new form on day 19. Confirm it with a before/after test and switch to a control chart once enough stable data exist.
>
> ![[run_chart_example_15.svg]]


## Relationships

- **is part of**: [[Graphical Methods]]
- **uses**: [[Median]], [[Runs Test]]
- **is related to**: [[Control Chart]], [[Individuals & Moving Range (I-MR) Chart]], [[Median]], [[Runs Test]], [[Time Series Plot]]
- **is used in**: [[Control Phase]], [[Improve Phase]], [[Measure Phase]]
- **is used by**: [[Pilot Study]]
- **is illustrated by**: [[Example Project 3- Reducing Emergency Department Waiting (Healthcare Lean Six Sigma)]]
