---
id: quartiles_iqr
type: Metric
domain: "Statistics & Probability"
aliases: ["Q1", "Q3", "IQR", "percentile", "five-number summary", "fences"]
tags: [lssbb/Metric, domain/statistics, phase/measure]
---
# Quartiles, Percentiles & Interquartile Range

> Quartiles split ordered data into four equal parts (Q1 = 25th, Q2 = median, Q3 = 75th percentile). The interquartile range IQR = Q3 − Q1 is a robust measure of spread, used in box plots and the 1.5×IQR outlier rule.

```formula
IQR = Q3 − Q1          Outlier fences: Q1 − 1.5·IQR and Q3 + 1.5·IQR   (extreme: 3·IQR)
Five-number summary: min, Q1, median, Q3, max
```
**Note:** software uses different interpolation rules for quartiles, so small differences between Excel, Minitab and Python are normal.

**Example:** Q1 = 5.2 min and Q3 = 9.8 min give IQR = 4.6 min. The upper fence is 9.8 + 6.9 = 16.7 min, so a 21-minute call is flagged as a potential outlier, to be investigated rather than deleted.

## Relationships

- **is part of**: [[Descriptive Statistics]]
- **is related to**: [[Box Plot (Box-and-Whisker)]], [[Median]], [[Outliers]]
- **is used in**: [[Measure Phase]]
- **is used by**: [[Box Plot (Box-and-Whisker)]]
