---
id: cusum_chart
type: Chart
domain: "Control Phase"
aliases: ["CUSUM", "cumulative sum chart", "tabular CUSUM", "V-mask"]
tags: [lssbb/Chart, domain/control, phase/measure, phase/control]
---
# CUSUM Chart (Cumulative Sum)

> A control chart that accumulates deviations from target, Cₜ⁺ = max(0, xₜ − (μ₀ + K) + Cₜ₋₁⁺) and Cₜ⁻ = max(0, (μ₀ − K) − xₜ + Cₜ₋₁⁻), and signals when either sum exceeds a decision interval H. It is very efficient for detecting small persistent shifts.

```formula
K = k σ (k ≈ δ/2, e.g. 0.5 for a 1σ shift)      H = h σ (h ≈ 4–5)
Signal when Cₜ⁺ > H or Cₜ⁻ > H;  the estimated new mean ≈ μ₀ ± (K + Cₜ/Nₜ)
```
Introduced by E. S. Page (1954). The tabular form is standard today; the older graphical **V-mask** is equivalent. With k = 0.5 and h = 5, the CUSUM detects a 1σ shift in about **10 observations** on average, versus about 44 for an individuals chart, while keeping a similar false-alarm rate. See the computed comparison in [[EWMA Chart (Exponentially Weighted Moving Average)]].

## Relationships

- **is part of**: [[Advanced & Special-Purpose Control Charts]]
- **is a type of**: [[Control Chart]]
- **requires (prerequisite)**: [[Average Run Length (ARL)]], [[Control Chart]]
- **is used in**: [[Control Phase]], [[Measure Phase]]
- **is related to**: [[Average Run Length (ARL)]]
- **is an alternative to**: [[EWMA Chart (Exponentially Weighted Moving Average)]]
