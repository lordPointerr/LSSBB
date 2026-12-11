---
id: two_sample_t_test
type: Statistical Test
domain: "Analyze Phase"
aliases: ["2-sample t", "independent samples t-test", "Welch t-test", "pooled t-test"]
tags: [lssbb/StatisticalTest, domain/analyze, phase/analyze, phase/improve]
bok: "ASQ CSSBB VI.B.4 · IASSC 3.4"
---
# Two-Sample t-Test

> Tests whether the means of two independent groups differ. The pooled version assumes equal variances; Welch's version (preferred by default) does not, and uses adjusted degrees of freedom. It assumes independence and approximate normality.

```formula
Welch:   t = (x̄₁ − x̄₂) / √(s₁²/n₁ + s₂²/n₂),   df ≈ (s₁²/n₁ + s₂²/n₂)² / [ (s₁²/n₁)²/(n₁−1) + (s₂²/n₂)²/(n₂−1) ]
Pooled:  sₚ² = [(n₁−1)s₁² + (n₂−1)s₂²]/(n₁ + n₂ − 2),   t = (x̄₁ − x̄₂)/(sₚ√(1/n₁ + 1/n₂)),   df = n₁ + n₂ − 2
```
**Typical uses:** before vs after an improvement (independent samples), supplier A vs B, machine 1 vs 2, day vs night shift.

**Do not use it when** the same units are measured twice, which needs the [[Paired t-Test]]. With 3 or more groups, use [[One-Way ANOVA|ANOVA]] rather than multiple t-tests.


> [!example] Computed worked example: Two-sample t-test: did the new process reduce cycle time?

> Cycle times (minutes) for 25 orders before and 25 orders after an improvement (independent samples, illustrative data):
>
> | Sample | n | Mean | s | Median |
> | :--- | ---: | ---: | ---: | ---: |
> | Before | 25 | 41.94 | 5.14 | 42.8 |
> | After | 25 | 37.26 | 5.62 | 38.1 |
>
> | Test | Statistic | df | p-value |
> | :--- | ---: | ---: | ---: |
> | Levene (equal variances?) | W = 0.576 | 1, 48 | 0.4516 |
> | **Welch t-test** (unequal variances, recommended) | t = 3.071 | 47.6 | **0.0035** |
> | Pooled t-test (equal variances) | t = 3.071 | 48 | 0.0035 |
>
> - Difference in means = **4.68 min**, 95% CI [1.61, 7.74] min.
> - Cohen's d ≈ 0.87 (a large effect).
> - **Decision:** p = 0.0035 < α = 0.05 → **reject H₀** (statistically significant). The improvement is statistically significant. The CI shows it is at least 1.6 minutes, which is practically meaningful too.
>
> ![[two_sample_t_26.svg]]


## Relationships

- **is part of**: [[Tests for Means]]
- **uses**: [[Student's t Distribution]]
- **is an alternative to**: [[Mann-Whitney U Test]]
- **is related to**: [[Equivalence Testing (TOST)]], [[Levene's Test (Brown-Forsythe)]], [[One-Way ANOVA]], [[Paired t-Test]], [[Student's t Distribution]], [[Welch's ANOVA]]
- **requires (prerequisite)**: [[One-Sample t-Test]]
- **is used in**: [[Analyze Phase]], [[Improve Phase]]
- **contrasts with**: [[Paired t-Test]]
- **is extended by**: [[One-Way ANOVA]]
- **is a prerequisite for**: [[One-Way ANOVA]]
