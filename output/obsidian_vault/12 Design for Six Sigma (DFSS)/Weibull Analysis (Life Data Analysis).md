---
id: weibull_analysis
type: Tool
domain: "Design for Six Sigma (DFSS)"
aliases: ["Life data analysis", "Weibull plot", "B10 life", "median ranks"]
tags: [lssbb/Tool, domain/dfss, phase/measure, phase/improve]
---
# Weibull Analysis (Life Data Analysis)

> Fitting a Weibull distribution to failure (and suspension) times from tests or the field, usually on a Weibull probability plot or by maximum likelihood, to estimate the shape β (failure mode type) and scale η, predict B-lives and failure probabilities, and guide maintenance and warranty decisions.

### Steps
1. Collect the times to failure and the **suspensions** (units still running, which are censored data). Ignoring suspensions badly biases the result.
2. Rank the data and estimate F(t) with **median ranks**, (i − 0.3)/(n + 0.4) (Bernard's approximation).
3. Plot ln(ln(1/(1 − F))) against ln(t). A straight line indicates a Weibull fit. The slope = β and the intercept gives η.
4. Or fit by **maximum likelihood** (preferred with suspensions), with confidence bounds.
5. Use the fit: B10 = η(−ln 0.9)^(1/β); P(fail by warranty end); the optimal replacement interval if β > 1.

**Interpreting β:** < 1 infant mortality → improve process and screening; ≈ 1 random → design margins; > 1 wear-out → preventive replacement and design for life.


> [!example] Computed worked example: Weibull life-data analysis of bearing failures

> Ten bearings were run to failure on a test rig. Failure times (hours):
>
> ```text
> 412  588  712  836  940  1050  1180  1290  1460  1710
> ```
>
> | Estimate | Median-rank regression | Maximum likelihood |
> | :--- | ---: | ---: |
> | Shape β | 2.56 | **2.94** |
> | Scale η (characteristic life, 63.2% failed) | 1,154 h | **1,144 h** |
>
> | Derived quantity (MLE) | Formula | Value |
> | :--- | :--- | ---: |
> | B10 life (10% failed) | η(−ln 0.9)^(1/β) | **531 h** |
> | Reliability at 500 h | exp[−(500/η)^β] | 91.6% |
> | MTTF | η·Γ(1 + 1/β) | 1,020 h |
>
> **Interpretation:** β ≈ 2.9 > 1 means **wear-out** (an increasing failure rate), so time-based preventive replacement is effective. Replacing bearings at about the B10 life (531 h) keeps in-service failures to about 10%. With real field data, include the **suspensions** (units still running) in the MLE fit. Ignoring them biases the life estimate downward.
>
> ![[weibull_example_50.svg]]


## Relationships

- **is part of**: [[Reliability Engineering Basics]]
- **uses**: [[Weibull Distribution]]
- **is related to**: [[Accelerated Life Testing (ALT) & HALT]], [[Bathtub Curve]], [[Planned (Preventive & Predictive) Maintenance]], [[Reliability]], [[Weibull Distribution]]
- **requires (prerequisite)**: [[Reliability]], [[Weibull Distribution]]
- **is used in**: [[Improve Phase]], [[Measure Phase]]
- **is used by**: [[Accelerated Life Testing (ALT) & HALT]], [[Design for Reliability (DfR)]]
