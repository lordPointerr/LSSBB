---
id: standard_error
type: Metric
domain: "Statistics & Probability"
aliases: ["SE", "standard error of the mean", "SEM"]
tags: [lssbb/Metric, domain/statistics, phase/measure]
---
# Standard Error (SE)

> The standard deviation of a statistic's sampling distribution, for example SE(x̄) = σ/√n or SE(p̂) = √(p(1 − p)/n). It measures the precision of an estimate, and precision improves only with the square root of the sample size.

```formula
SE(x̄) = σ/√n ≈ s/√n          SE(p̂) = √( p̂(1 − p̂)/n )          SE(x̄₁ − x̄₂) = √( s₁²/n₁ + s₂²/n₂ )
```
**√n law:** to halve the SE you need **4×** the sample size. To get 10× more precision you need 100× the data.

**Example:** s = 2.4 min and n = 36 give SE = 0.4 min, so the 95% CI for the mean is roughly x̄ ± 0.8 min.

**SE vs SD:** the SD describes the spread of individual values. The SE describes the uncertainty of the *mean*. Error bars must say which one they show.

## Relationships

- **is part of**: [[Sampling Distributions & the Central Limit Theorem]]
- **is related to**: [[Central Limit Theorem (CLT)]], [[Confidence Interval]], [[Law of Large Numbers]], [[Population vs Sample (Parameter vs Statistic)]], [[Sample Size Determination]], [[Sampling Distribution]]
- **requires (prerequisite)**: [[Sampling Distribution]], [[Standard Deviation]]
- **is used in**: [[Measure Phase]]
- **is used by**: [[Central Limit Theorem (CLT)]], [[Confidence Interval]], [[One-Sample t-Test]], [[Sample Size Determination]]
- **is a prerequisite for**: [[Confidence Interval]], [[Hypothesis Testing]], [[Sample Size Determination]]
