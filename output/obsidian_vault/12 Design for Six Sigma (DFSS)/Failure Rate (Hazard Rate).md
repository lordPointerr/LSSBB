---
id: failure_rate
type: Metric
domain: "Design for Six Sigma (DFSS)"
aliases: ["Hazard rate", "lambda", "FIT", "AFR", "failures per million hours"]
tags: [lssbb/Metric, domain/dfss, phase/measure, phase/improve]
---
# Failure Rate (Hazard Rate)

> The instantaneous rate of failure of surviving units at time t, h(t) = f(t)/R(t), often expressed as failures per hour, FIT (failures per 10⁹ device-hours) or annualized failure rate (AFR). It is constant for exponentially distributed lifetimes.

```formula
Constant rate (exponential):  λ = number of failures / total operating time,   R(t) = e^(−λt)
1 FIT = 1 failure per 10⁹ device-hours        AFR ≈ 1 − e^(−λ × 8760)
```
**Example:** 4 failures in 100,000 unit-hours gives λ = 4 × 10⁻⁵ per hour (40,000 FIT). AFR ≈ 1 − e^(−0.35) ≈ 30% for units running 24/7. That is high, so check whether the failures are random or early-life.

## Relationships

- **is part of**: [[Reliability Engineering Basics]]
- **is related to**: [[Bathtub Curve]], [[Exponential Distribution]], [[MTBF - MTTF]], [[Reliability]], [[Weibull Distribution]]
- **is used in**: [[Improve Phase]], [[Measure Phase]]
