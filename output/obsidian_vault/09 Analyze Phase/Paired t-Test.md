---
id: paired_t_test
type: Statistical Test
domain: "Analyze Phase"
aliases: ["Paired t", "dependent samples t-test", "matched pairs t-test"]
tags: [lssbb/StatisticalTest, domain/analyze, phase/analyze, phase/improve]
bok: "ASQ CSSBB VI.B.4 · IASSC 3.4"
---
# Paired t-Test

> Tests whether the mean difference between paired observations (the same units measured under two conditions, or matched pairs) is zero, by applying a one-sample t-test to the differences. Pairing removes unit-to-unit variation and greatly increases power.

```formula
dᵢ = x₁ᵢ − x₂ᵢ      t = d̄ / (s_d / √n),   df = n − 1
```
**Typical uses:** two gages measuring the same parts; the same operators before and after training; the same patients under two treatments; left vs right sides of the same panel.

**Why pairing is powerful:** differences between units (some parts are big, some small) cancel out in dᵢ, so only the treatment effect and the noise in the differences remain.


> [!example] Computed worked example: Paired t-test on real data: Student's 1908 sleep data

> **Real published data:** extra hours of sleep for 10 patients, each given two soporific drugs (Cushny & Peebles, 1905). Student used these data in the 1908 paper that introduced the t-test, and they are distributed with R as `datasets::sleep`.
>
> | Patient | Drug 1 | Drug 2 | Difference (2 − 1) |
> | ---: | ---: | ---: | ---: |
> | 1 | 0.7 | 1.9 | 1.2 |
> | 2 | −1.6 | 0.8 | 2.4 |
> | 3 | −0.2 | 1.1 | 1.3 |
> | 4 | −1.2 | 0.1 | 1.3 |
> | 5 | −0.1 | −0.1 | 0.0 |
> | 6 | 3.4 | 4.4 | 1.0 |
> | 7 | 3.7 | 5.5 | 1.8 |
> | 8 | 0.8 | 1.6 | 0.8 |
> | 9 | 0.0 | 4.6 | 4.6 |
> | 10 | 2.0 | 3.4 | 1.4 |
>
> | Analysis | Result |
> | :--- | ---: |
> | Mean difference d̄ | 1.58 h |
> | s of differences | 1.230 h |
> | t = d̄ / (s_d/√n) | 1.58 / 0.3890 = **4.062** (df = 9) |
> | p-value (two-sided) | **0.0028** |
> | 95% CI of the mean difference | [0.70, 2.46] h |
> | Wrong analysis: 2-sample Welch t (ignoring pairing) | t = 1.861, p = 0.0794: *not significant* |
>
> **Lesson:** the patients differ a lot from each other (person-to-person variation), but each patient's response to drug 2 vs drug 1 is consistent. Pairing removes the between-patient variation, and the effect becomes clear (p ≈ 0.003). Treated as independent samples, the same data would wrongly suggest no difference.
>
> ![[paired_t_sleep_27.svg]]


<!-- ============================================================ VARIANCES -->

## Relationships

- **is part of**: [[Tests for Means]]
- **uses**: [[One-Sample t-Test]]
- **is an alternative to**: [[Wilcoxon Signed-Rank Test]]
- **contrasts with**: [[Two-Sample t-Test]]
- **requires (prerequisite)**: [[One-Sample t-Test]]
- **is used in**: [[Analyze Phase]], [[Improve Phase]]
- **is related to**: [[Blocking]], [[Student's t Distribution]], [[Two-Sample t-Test]]
- **is illustrated by**: [[Gosset, Guinness and the t-Test (1908)]]
