---
id: confidence_vs_prediction_intervals
type: Concept
domain: "Analyze Phase"
aliases: ["Prediction interval", "PI", "confidence band", "prediction band"]
tags: [lssbb/Concept, domain/analyze]
bok: "IASSC 4.2"
---
# Confidence vs Prediction Intervals (Regression)

> In regression, a confidence interval estimates the mean response at a given X. A prediction interval estimates the range for a single new observation at that X, and is always wider because it adds the individual scatter. Both widen as X moves away from its mean.

```formula
CI (mean at x₀):          ŷ₀ ± t_{α/2, n−2} · s · √( 1/n + (x₀ − x̄)²/Sxx )
PI (new value at x₀):     ŷ₀ ± t_{α/2, n−2} · s · √( 1 + 1/n + (x₀ − x̄)²/Sxx )
```
**Which one to use:** to set a process window so that **individual** parts meet specification, use the **prediction** interval. For example, choose the oven temperature range for which the 95% PI of coating thickness stays within the specifications. The CI is for the average.

## Relationships

- **is part of**: [[Correlation & Regression]]
- **is related to**: [[Confidence Interval]], [[Confirmation Runs]], [[Simple Linear Regression]], [[Tolerance Design (tolerance_design)]]
