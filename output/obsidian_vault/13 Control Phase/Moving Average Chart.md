---
id: moving_average_chart
type: Chart
domain: "Control Phase"
aliases: ["MA chart", "moving average control chart"]
tags: [lssbb/Chart, domain/control, phase/measure, phase/control]
---
# Moving Average Chart

> A control chart that plots the unweighted average of the most recent w observations, with limits μ ± 3σ/√w. It smooths noise to show small shifts, but its points are correlated and the most recent change is diluted.

Each plotted point averages w values (for example w = 5), so consecutive points share data and run rules do not apply in the usual way. EWMA is generally preferred, because it weights recent data more and has a cleaner theory.

## Relationships

- **is part of**: [[Advanced & Special-Purpose Control Charts]]
- **is a type of**: [[Control Chart]]
- **is an alternative to**: [[EWMA Chart (Exponentially Weighted Moving Average)]]
- **is used in**: [[Control Phase]], [[Measure Phase]]
- **is related to**: [[EWMA Chart (Exponentially Weighted Moving Average)]]
