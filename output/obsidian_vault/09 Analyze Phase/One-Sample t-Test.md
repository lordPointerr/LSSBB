---
id: one_sample_t_test
type: Statistical Test
domain: "Analyze Phase"
aliases: ["1-sample t", "one sample t test", "Student's t-test"]
tags: [lssbb/StatisticalTest, domain/analyze, phase/analyze, phase/improve, phase/control]
bok: "ASQ CSSBB VI.B.4 · IASSC 3.4"
---
# One-Sample t-Test

> Tests whether a population mean differs from a target or hypothesized value when σ is unknown, using t = (x̄ − μ₀)/(s/√n) with n − 1 degrees of freedom. It assumes independent, approximately normal data (or a moderate n).

```formula
t = (x̄ − μ₀) / (s / √n),   df = n − 1          CI: x̄ ± t_{α/2,n−1} · s/√n
```
**Uses:** is the process on target? Did the mean meet a requirement (one-tailed)? Is the bias of a gage zero ([[Bias]])?


> [!example] Computed worked example: One-sample t-test: is the coating thickness on target (50 µm)?

> Sixteen coating thickness measurements (µm), illustrative data:
>
> ```text
> 50.1  52.6  53.4  53.4  54.9  50.5  52.4  50.6
> 48.5  49.9  51.6  49.5  50.9  53.5  52.4  52.4
> ```
>
> | Step | Calculation | Result |
> | :--- | :--- | ---: |
> | Hypotheses | H₀: μ = 50   vs   H₁: μ ≠ 50 | two-sided, α = 0.05 |
> | Sample statistics | n, x̄, s | 16, 51.663, 1.745 |
> | Standard error | s/√n | 0.436 |
> | Test statistic | t = (51.663 − 50) / 0.436 | **3.810** (df = 15) |
> | Critical value | t(0.975, 15) | ±2.131 |
> | p-value | 2·P(T > |t|) | **0.0017** |
> | 95% CI for μ | 51.663 ± 2.131 × 0.436 | [50.73, 52.59] |
> | Effect size | d = (x̄ − μ₀)/s | 0.95 |
>
> **Decision:** p = 0.0017 < α = 0.05 → **reject H₀** (statistically significant). The process runs about 1.7 µm thick. Is that practically important? Compare it with the tolerance and the cost of coating material.
>
> ![[one_sample_t_25.svg]]


## Relationships

- **is part of**: [[Tests for Means]]
- **uses**: [[Standard Error (SE)]], [[Student's t Distribution]]
- **is an alternative to**: [[One-Sample Sign Test]], [[One-Sample Z-Test]], [[Wilcoxon Signed-Rank Test]]
- **requires (prerequisite)**: [[Confidence Interval]], [[Hypothesis Testing]], [[Student's t Distribution]]
- **is used in**: [[Analyze Phase]], [[Control Phase]], [[Improve Phase]]
- **is related to**: [[Bias]], [[Student's t Distribution]]
- **is a prerequisite for**: [[Paired t-Test]], [[Two-Sample t-Test]]
- **is used by**: [[Paired t-Test]]
- **is illustrated by**: [[Gosset, Guinness and the t-Test (1908)]]
