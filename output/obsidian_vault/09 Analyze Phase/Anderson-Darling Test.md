---
id: anderson_darling_test
type: Statistical Test
domain: "Analyze Phase"
aliases: ["AD test", "Anderson Darling", "A-squared"]
tags: [lssbb/StatisticalTest, domain/analyze, phase/measure, phase/analyze]
---
# Anderson-Darling Test

> A goodness-of-fit test, most often used for normality, that measures the weighted squared distance between the empirical and hypothesized cumulative distributions, with extra weight in the tails. A p-value below 0.05 indicates the data are unlikely to be normal.

Software reports the AD statistic (A²) and a p-value. Smaller A² means a better fit. It is also used to **compare fits of different distributions** (normal, lognormal, Weibull…) in non-normal capability analysis: choose the distribution with the smallest AD (and a high p-value).


> [!example] Computed worked example: Normality testing: Anderson-Darling, Shapiro-Wilk and probability plots

> Two samples of n = 50 (illustrative): one from a normal process, one from a right-skewed (lognormal) process.
>
> | Data | AD A² | AD p | Shapiro W | SW p | Conclusion |
> | :--- | ---: | ---: | ---: | ---: | :--- |
> | Fill weights (normal process) | 0.409 | 0.3334 | 0.9595 | 0.0844 | consistent with normal |
> | Repair times (skewed process) | 1.598 | 0.0004 | 0.8852 | 0.0002 | **not normal** |
>
> H₀ in both tests is that the data are normal: a small p-value rejects normality. Always look at the **probability plot** as well. The curvature of the skewed data shows *how* it departs from normality (right skew), which matters more than the p-value. With small samples, tests can miss real non-normality; with very large samples, they flag trivial departures.
>
> ![[normality_ad_34.svg]]
> *Points following the straight line suggest normality; the right panel bends upward (right skew).*


## Relationships

- **is part of**: [[Goodness-of-Fit, Normality & Contingency Tables]]
- **is a type of**: [[Normality Tests]]
- **is related to**: [[Capability for Non-Normal Data]], [[Normal Probability Plot]], [[Normality Tests]]
- **is used in**: [[Analyze Phase]], [[Measure Phase]]
- **is an alternative to**: [[Shapiro-Wilk Test]]
