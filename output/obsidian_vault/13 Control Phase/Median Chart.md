---
id: median_chart
type: Chart
domain: "Control Phase"
aliases: ["Median chart", "X-tilde chart"]
tags: [lssbb/Chart, domain/control, phase/measure, phase/control]
---
# Median Chart

> A control chart that plots subgroup medians (often with all individual values shown), with limits from the median of medians ± Ã₂R̄. It is easy for operators to use without calculation, but statistically less efficient than the X̄ chart.

```formula
CL = median of subgroup medians (or average of medians);   limits = CL ± Ã₂ R̄   (n = 5: Ã₂ ≈ 0.691)
```
Operators can plot it directly: mark all 5 readings, circle the middle one. Odd subgroup sizes (3, 5) make the median obvious. It is less sensitive than X̄ and needs about 20% more data for equivalent power.

<!-- ======================================================= ATTRIBUTE CHARTS -->

## Relationships

- **is part of**: [[Control Charts for Variables Data]]
- **is a type of**: [[Control Chart]]
- **is an alternative to**: [[X̄-R Chart (Average and Range Chart)]]
- **is used in**: [[Control Phase]], [[Measure Phase]]
