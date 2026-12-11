---
id: variance
type: Metric
domain: "Statistics & Probability"
aliases: ["s squared", "sigma squared", "mean square"]
tags: [lssbb/Metric, domain/statistics, phase/measure]
bok: "ASQ CSSBB V.D.2"
---
# Variance

> The average squared deviation from the mean, σ² = Σ(x − μ)²/N for a population and s² = Σ(x − x̄)²/(n − 1) for a sample. Variances of independent sources add, which is the basis of variance components, tolerance stack-up and ANOVA.

```formula
s² = Σ (xᵢ − x̄)² / (n − 1)          (computational form: [Σxᵢ² − (Σxᵢ)²/n] / (n − 1))
Independent X, Y:   Var(X ± Y) = Var(X) + Var(Y)
Var(aX + b) = a² Var(X)
```
**Why n − 1 (Bessel's correction)?** Deviations are measured from x̄, which is itself fitted to the data, so the squared deviations are slightly too small. Dividing by n − 1 makes s² an unbiased estimator of σ² (one [[Degrees of Freedom (df)|degree of freedom]] is used up estimating the mean).

**Additivity is everywhere in LSS:**
- σ²_observed = σ²_process + σ²_measurement ([[Gage Repeatability & Reproducibility (GR&R)]]);
- the ANOVA partition SS_total = SS_between + SS_within ([[One-Way ANOVA]]);
- the RSS tolerance stack, σ_assembly = √Σσᵢ² ([[Tolerance Stack-Up (Worst Case vs RSS)]]).

Standard deviations do **not** add.

## Relationships

- **is part of**: [[Descriptive Statistics]]
- **is related to**: [[Expected Value]], [[One-Way ANOVA]], [[Standard Deviation]], [[Tolerance Stack-Up (Worst Case vs RSS)]], [[Variance Components Analysis]]
- **requires (prerequisite)**: [[Mean (Arithmetic Average)]]
- **is used in**: [[Measure Phase]]
- **is a prerequisite for**: [[Measurement System Analysis (MSA)]], [[Standard Deviation]], [[Tolerance Stack-Up (Worst Case vs RSS)]]
- **is used by**: [[Tolerance Stack-Up (Worst Case vs RSS)]], [[Variance Components Analysis]]
