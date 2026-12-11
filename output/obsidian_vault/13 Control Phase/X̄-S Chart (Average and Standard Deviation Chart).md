---
id: xbar_s_chart
type: Chart
domain: "Control Phase"
aliases: ["Xbar-S", "X-bar S chart", "average and standard deviation chart"]
tags: [lssbb/Chart, domain/control, phase/measure, phase/control]
bok: "ASQ CSSBB VIII.A.3 · IASSC 5.2"
---
# X̄-S Chart (Average and Standard Deviation Chart)

> Like the X̄-R chart but uses the subgroup standard deviation instead of the range. It is preferred for larger subgroups (n ≥ 10) or variable subgroup sizes: X̿ ± A₃s̄ for averages, and B₃s̄ to B₄s̄ for standard deviations.

```formula
X̄ chart: X̿ ± A₃ s̄        S chart: LCL = B₃ s̄, UCL = B₄ s̄        σ̂ = s̄ / c₄
(n = 10: A₃ = 0.975, B₃ = 0.284, B₄ = 1.716, c₄ = 0.9727)
```
The standard deviation uses all n values, whereas the range uses only the two extremes, so it is more efficient for larger n. It is common with automated data collection (for example 10 parts measured per subgroup by an in-line gauge).

## Relationships

- **is part of**: [[Control Charts for Variables Data]]
- **is a type of**: [[Control Chart]]
- **uses**: [[Control Chart Constants (A₂, D₃, D₄, d₂, c₄, A₃, B₃, B₄)]]
- **is an alternative to**: [[X̄-R Chart (Average and Range Chart)]]
- **is used in**: [[Control Phase]], [[Measure Phase]]
- **is related to**: [[Control Chart Constants (A₂, D₃, D₄, d₂, c₄, A₃, B₃, B₄)]], [[X̄-R Chart (Average and Range Chart)]]
