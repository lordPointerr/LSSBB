---
id: poisson_rate_test
type: Statistical Test
domain: "Analyze Phase"
aliases: ["Poisson test", "rate test", "2-sample Poisson rate", "comparing defect rates"]
tags: [lssbb/StatisticalTest, domain/analyze, phase/analyze]
---
# Poisson Rate Test (1- and 2-Sample)

> Tests a count-based rate (defects per unit, events per time) against a target, or compares two rates, using the Poisson distribution. For two samples it conditions on the total count, which gives an exact binomial test.

**Two-sample exact method:** with equal exposure, given a total of N = x₁ + x₂ events, x₂ ~ Binomial(N, 0.5) under H₀. With unequal exposure t₁ and t₂, use p₀ = t₂/(t₁ + t₂).

**Example:** 52 defects in 20 days before the change, 30 defects in 20 days after. N = 82, and x₂ = 30.
- P(X ≤ 30 | Binomial(82, 0.5)) = 0.0099 (one-sided). The two-sided p = **0.020**.
- The rate fell significantly, from 2.6 to 1.5 per day (−42%).

## Relationships

- **is part of**: [[Tests for Proportions & Counts]]
- **uses**: [[Poisson Distribution]]
- **is related to**: [[Defects per Unit (DPU)]], [[Poisson Distribution]], [[c Chart (Count of Defects)]], [[u Chart (Defects per Unit)]]
- **is used in**: [[Analyze Phase]]
