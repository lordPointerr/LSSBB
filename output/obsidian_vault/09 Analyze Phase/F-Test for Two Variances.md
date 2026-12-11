---
id: f_test
type: Statistical Test
domain: "Analyze Phase"
aliases: ["F test", "two variances test", "variance ratio test"]
tags: [lssbb/StatisticalTest, domain/analyze, phase/analyze, phase/improve]
bok: "ASQ CSSBB VI.B.4 · IASSC 3.4"
---
# F-Test for Two Variances

> Tests whether two normal populations have equal variances using F = s₁²/s₂² with (n₁ − 1, n₂ − 1) degrees of freedom. It is very sensitive to non-normality; Levene's test is the robust alternative.

```formula
F = s₁² / s₂²  (larger over smaller for a two-sided test),   df = (n₁ − 1, n₂ − 1)
```
**Uses:** has the new process reduced variation? Do two machines differ in consistency? Before a pooled t-test (although Welch's t avoids the need).


> [!example] Computed worked example: Comparing variances: F-test, Bartlett and Levene, and their robustness

> Diameters from two machines, 20 parts each (normal data, illustrative): machine A σ_true = 10 µm, machine B σ_true = 16 µm.
>
> |  | Machine A | Machine B |
> | :--- | ---: | ---: |
> | s (µm) | 7.19 | 14.50 |
>
> | Test | Statistic | p-value |
> | :--- | ---: | ---: |
> | F-test (s²_B / s²_A, df 19, 19) | F = 4.061 | 0.0037 |
> | Bartlett | χ² = 8.430 | 0.0037 |
> | Levene (Brown-Forsythe, median) | W = 5.783 | 0.0212 |
>
> **Robustness check by simulation:** 2,000 pairs of samples (n = 20) are drawn from the *same* heavy-tailed distribution (t with 3 df), so H₀ is true and a good test should reject about 5% of the time:
>
> | Test | False-alarm rate (should be ≈ 5%) |
> | :--- | ---: |
> | F-test | 28.0% |
> | Bartlett | 28.0% |
> | Levene | 3.4% |
>
> **Lesson:** the F-test and Bartlett's test are excellent for truly normal data, but give many false alarms with heavy tails or outliers. Levene / Brown-Forsythe keeps its error rate, which is why software uses it as the default.
>
> ![[variance_tests_28.svg]]


## Relationships

- **is part of**: [[Tests for Variances]]
- **uses**: [[F Distribution]]
- **is an alternative to**: [[Levene's Test (Brown-Forsythe)]]
- **requires (prerequisite)**: [[F Distribution]], [[Hypothesis Testing]]
- **is used in**: [[Analyze Phase]], [[Improve Phase]]
- **is related to**: [[F Distribution]]
