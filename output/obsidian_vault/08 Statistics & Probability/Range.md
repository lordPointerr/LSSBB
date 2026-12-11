---
id: range_stat
type: Metric
domain: "Statistics & Probability"
aliases: ["Range", "R", "max minus min"]
tags: [lssbb/Metric, domain/statistics, phase/measure]
---
# Range

> The difference between the largest and smallest values, R = max − min. It is a simple measure of spread used in range control charts and the R̄/d₂ estimate of σ for small subgroups, but sensitive to extremes and inefficient for large samples.

```formula
R = x_max − x_min          σ̂ = R̄ / d₂     (d₂ = 2.326 for n = 5)
```
The range works well for small subgroups (n ≤ about 8–10), which is why the [[X̄-R Chart (Average and Range Chart)|X̄-R chart]] uses it. For larger n, use the standard deviation ([[X̄-S Chart (Average and Standard Deviation Chart)|X̄-S]]), which uses all the data.

## Relationships

- **is part of**: [[Descriptive Statistics]]
- **is related to**: [[Control Chart Constants (A₂, D₃, D₄, d₂, c₄, A₃, B₃, B₄)]], [[Standard Deviation]], [[X̄-R Chart (Average and Range Chart)]]
- **is used in**: [[Measure Phase]]
