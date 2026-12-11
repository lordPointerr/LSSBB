---
id: exponential_distribution
type: Distribution
domain: "Statistics & Probability"
aliases: ["Exponential", "constant failure rate", "negative exponential"]
tags: [lssbb/Distribution, domain/statistics]
---
# Exponential Distribution

> The continuous distribution of time between independent random events occurring at a constant rate λ, f(t) = λe^(−λt), with mean 1/λ. It models constant-failure-rate (random) failures and inter-arrival times, and is memoryless.

```formula
f(t) = λ e^(−λt)     F(t) = 1 − e^(−λt)     R(t) = e^(−λt)     mean = 1/λ = MTBF
```
**Example:** MTBF = 500 h (λ = 0.002/h). P(survive a 100 h mission) = e^(−0.2) = **0.819**. P(survive 500 h) = e^(−1) = 0.368. Only 36.8% of units survive to the MTBF.

**Memoryless:** a unit that has run 1,000 h is as good as new, under this model. That is valid for random failures in the useful-life period of the [[Bathtub Curve]], but not for wear-out (use a [[Weibull Distribution|Weibull]] with β > 1).

## Relationships

- **is part of**: [[Probability Distributions]]
- **is related to**: [[Bathtub Curve]], [[Failure Rate (Hazard Rate)]], [[MTBF - MTTF]], [[Poisson Distribution]], [[Reliability]], [[Weibull Distribution]]
- **is used by**: [[Reliability]], [[g Chart & t Chart (Rare Events)]]
