---
id: weibull_distribution
type: Distribution
domain: "Statistics & Probability"
aliases: ["Weibull", "Weibull shape and scale"]
tags: [lssbb/Distribution, domain/statistics]
---
# Weibull Distribution

> A flexible continuous distribution for time-to-failure and other positive data, F(t) = 1 − exp[−(t/η)^β]. Its shape parameter β reveals the failure mode (β < 1 infant mortality, β = 1 random, β > 1 wear-out), and η is the characteristic life (63.2% failed).

```formula
F(t) = 1 − exp[ −(t/η)^β ]      R(t) = exp[ −(t/η)^β ]      h(t) = (β/η)(t/η)^(β−1)
```
| β | Hazard rate | Interpretation |
|---|---|---|
| < 1 | Decreasing | Infant mortality: manufacturing or assembly defects, so use burn-in and better process control |
| = 1 | Constant | Random failures (exponential) |
| 1–4 | Increasing | Wear-out (fatigue, corrosion); β ≈ 3.5 looks roughly normal |
| > 4 | Rapidly increasing | Sudden, old-age wear-out |

Introduced by Waloddi Weibull (1951). Fitted on Weibull probability paper or by maximum likelihood. See [[Weibull Analysis (Life Data Analysis)]].

## Relationships

- **is part of**: [[Probability Distributions]]
- **is related to**: [[Bathtub Curve]], [[Capability for Non-Normal Data]], [[Exponential Distribution]], [[Failure Rate (Hazard Rate)]], [[Probability Distributions (Overview)]], [[Reliability]], [[Weibull Analysis (Life Data Analysis)]]
- **is used by**: [[Bathtub Curve]], [[Capability for Non-Normal Data]], [[Reliability]], [[Weibull Analysis (Life Data Analysis)]]
- **is a prerequisite for**: [[Weibull Analysis (Life Data Analysis)]]
