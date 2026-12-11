---
id: average_run_length
type: Metric
domain: "Control Phase"
aliases: ["ARL", "ARL0", "ARL1", "chart sensitivity"]
tags: [lssbb/Metric, domain/control, phase/control]
---
# Average Run Length (ARL)

> The expected number of points plotted before a control chart signals. In-control ARL (ARL₀) should be large, to avoid false alarms (about 370 for a 3σ Shewhart rule-1 chart). Out-of-control ARL (ARL₁) should be small, to detect real shifts quickly.

```formula
ARL = 1 / p,    p = probability that a single point signals
X̄ chart, mean shift δσ, subgroup size n:   p = Φ(−3 + δ√n) + Φ(−3 − δ√n)
```
| Situation | p | ARL |
|---|---|---|
| In control, rule 1 only | 0.0027 | **≈ 370** |
| Individuals chart, 1σ shift | 0.0228 | **≈ 44** |
| X̄ chart n = 5, 1σ shift (δ√n = 2.24) | 0.222 | **≈ 4.5** |
| Individuals chart, 2σ shift | 0.159 | ≈ 6.3 |

**Lesson:** Shewhart individuals charts are slow to detect small shifts (1σ). Use subgrouping, supplementary rules, or [[EWMA Chart (Exponentially Weighted Moving Average)|EWMA]] and [[CUSUM Chart (Cumulative Sum)|CUSUM]] charts when small shifts matter.

## Relationships

- **is part of**: [[SPC Fundamentals]]
- **is related to**: [[CUSUM Chart (Cumulative Sum)]], [[EWMA Chart (Exponentially Weighted Moving Average)]], [[Phase I vs Phase II SPC]], [[Type I Error (α, False Positive)]], [[Type II Error (β, False Negative)]], [[Western Electric Rules]]
- **is used in**: [[Control Phase]]
- **is a prerequisite for**: [[CUSUM Chart (Cumulative Sum)]], [[EWMA Chart (Exponentially Weighted Moving Average)]]
