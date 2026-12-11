---
id: sample_size_determination
type: Tool
domain: "Analyze Phase"
aliases: ["Sample size", "power and sample size", "how many samples"]
tags: [lssbb/Tool, domain/analyze, phase/measure, phase/analyze, phase/improve]
bok: "ASQ CSSBB VI.B.2 · IASSC 3.2"
---
# Sample Size Determination

> Calculating how many observations are needed to estimate a parameter with a given precision (margin of error) or to detect a specified effect with given α and power, based on the variability, effect size and design.

```formula
Estimate a mean ± E:          n = (z_{α/2} · σ / E)²
Estimate a proportion ± E:    n = z_{α/2}² · p(1 − p) / E²
One-sample test, detect Δ:    n = ((z_{α/2} + z_β) · σ / Δ)²         (t-based: slightly larger)
Two-sample test, per group:   n = 2 · ((z_{α/2} + z_β) · σ / Δ)²
Two proportions, per group:   n ≈ (z_{α/2}√(2p̄q̄) + z_β√(p₁q₁ + p₂q₂))² / (p₁ − p₂)²
```
**Example:** to detect a 1-minute change in mean cycle time (σ = 2 min) with α = 0.05 (two-sided) and 90% power, n = ((1.960 + 1.282) × 2/1)² = 42.0, so **43 observations** (z-based; about 45 with t). Comparing two processes needs about **85 per group**.

**Practical inputs:** σ from historical data or a pilot; Δ from the business (the smallest change worth acting on); adjust for expected data loss.


> [!example] Computed worked example: Sample size and power for detecting a change in mean cycle time

> Process σ = 2 min (from historical data), α = 0.05 (two-sided). Exact t-test calculations:
>
> | Smallest change worth detecting Δ | 1-sample / paired: n for 80% power | … 90% power | 2-sample: n per group for 80% power | … 90% power |
> | :--- | ---: | ---: | ---: | ---: |
> | 0.5 min (d = 0.25) | 128 | 171 | 253 | 338 |
> | 1 min (d = 0.50) | 34 | 44 | 64 | 86 |
> | 1.5 min (d = 0.75) | 16 | 21 | 29 | 39 |
> | 2 min (d = 1.00) | 10 | 13 | 17 | 23 |
>
> **Reading the table:** halving the detectable difference roughly **quadruples** the sample size. A paired or one-sample design needs far fewer observations than comparing two independent groups.
>
> ![[sample_size_power_24.svg]]


## Relationships

- **is part of**: [[Hypothesis Testing Fundamentals]]
- **uses**: [[Effect Size]], [[Standard Error (SE)]], [[Statistical Power (1 − β)]]
- **is related to**: [[Confidence Interval]], [[Data Collection Plan]], [[Effect Size]], [[Replication]], [[Sampling Methods]], [[Standard Error (SE)]], [[Statistical Power (1 − β)]], [[Survey Design]], [[Type II Error (β, False Negative)]]
- **requires (prerequisite)**: [[Standard Error (SE)]], [[Statistical Power (1 − β)]]
- **is used in**: [[Analyze Phase]], [[Improve Phase]], [[Measure Phase]]
- **is used by**: [[Planning a Designed Experiment]], [[Survey Design]]
