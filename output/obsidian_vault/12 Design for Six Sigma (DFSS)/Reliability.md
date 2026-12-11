---
id: reliability
type: Concept
domain: "Design for Six Sigma (DFSS)"
aliases: ["Reliability function", "R(t)", "survival function", "reliability engineering"]
tags: [lssbb/Concept, domain/dfss]
bok: "ASQ CSSBB IX.B"
---
# Reliability

> The probability that an item performs its intended function without failure for a specified time under stated conditions, R(t) = P(T > t). It is quality over time, and is quantified with failure rates, MTBF, life distributions and B-lives.

```formula
R(t) = 1 − F(t)          f(t) = dF/dt          h(t) = f(t) / R(t)   (hazard / failure rate)
B10 life: time by which 10% of units fail,  F(B10) = 0.10
```
**Definition elements:** the *probability* · the *intended function* (and what counts as failure) · the *time or cycles* · the *conditions* (temperature, load, environment).

**Reliability vs quality:** a product can be perfect at time zero (high quality, conforming) and still fail early in use (low reliability), for example from latent defects or insufficient design margins.

## Relationships

- **is part of**: [[Reliability Engineering Basics]]
- **uses**: [[Exponential Distribution]], [[Weibull Distribution]]
- **is related to**: [[Availability]], [[Bathtub Curve]], [[Design for Reliability (DfR)]], [[Exponential Distribution]], [[FMECA (Failure Mode, Effects & Criticality Analysis)]], [[Failure Rate (Hazard Rate)]], [[MTBF - MTTF]], [[Planned (Preventive & Predictive) Maintenance]], [[Total Productive Maintenance (TPM)]], [[Weibull Analysis (Life Data Analysis)]], [[Weibull Distribution]]
- **is a prerequisite for**: [[Weibull Analysis (Life Data Analysis)]]
