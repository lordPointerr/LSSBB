---
id: outliers
type: Concept
domain: "Statistics & Probability"
aliases: ["Outlier", "extreme value", "Grubbs test"]
tags: [lssbb/Concept, domain/statistics]
---
# Outliers

> Observations that lie unusually far from the rest of the data. They may be errors (measurement, data entry), special causes worth learning from, or legitimate extremes of a skewed process. Investigate them; never delete them blindly.

### Detection
Box-plot fences (1.5 × IQR) · |z| > 3 for roughly normal data · control charts (points beyond the limits) · Grubbs' test (one outlier in normal data) · residual analysis in regression (standardized residual > 2–3, Cook's distance; see [[Outliers, Leverage & Influence (Regression)]]).

### Handling them
1. **Verify** the value: a typo, wrong units, a gage error?
2. If it is an **error**, correct it if possible; otherwise exclude it, documenting the reason.
3. If it is **real**, it is a special cause. Learn from it: it may be the most valuable data point.
4. If the process is naturally skewed, it may not be an outlier at all. Use the right distribution.
5. Report results **with and without** questionable points if they change the conclusions, or use robust statistics (median, IQR, nonparametric tests).

## Relationships

- **is part of**: [[Descriptive Statistics]]
- **is related to**: [[Box Plot (Box-and-Whisker)]], [[Data Integrity & Accuracy]], [[Outliers, Leverage & Influence (Regression)]], [[Quartiles, Percentiles & Interquartile Range]], [[Special Cause Variation]]
