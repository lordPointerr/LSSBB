---
id: mean
type: Metric
domain: "Statistics & Probability"
aliases: ["Average", "arithmetic mean", "x-bar", "mu"]
tags: [lssbb/Metric, domain/statistics, phase/measure]
bok: "ASQ CSSBB V.D.2 · IASSC 2.2"
---
# Mean (Arithmetic Average)

> The sum of the values divided by their number (x̄ = Σxᵢ / n). It is the most common measure of central tendency, efficient for symmetric data but sensitive to outliers and skew.

```formula
x̄ = (Σ xᵢ) / n          μ = (Σ xᵢ) / N
Weighted mean = Σ wᵢxᵢ / Σ wᵢ          Geometric mean = (Π xᵢ)^(1/n)
```
**Example:** handle times (min) of 4.1, 5.0, 5.3, 6.2 and 21.0 give a mean of **8.32**, but the median is 5.3. A single 21-minute call drags the mean far from the typical value.

**Variants:** a **trimmed mean** (drop the top and bottom x%) is robust to outliers. A **geometric mean** is right for averaging growth rates or ratios ([[Normalized Yield]] is a geometric mean of yields).

## Relationships

- **is part of**: [[Descriptive Statistics]]
- **contrasts with**: [[Median]]
- **is related to**: [[Central Limit Theorem (CLT)]], [[Standard Deviation]], [[Student's t Distribution]]
- **is used in**: [[Measure Phase]]
- **is used by**: [[Coefficient of Variation (CV)]], [[Cpk (Process Capability Index)]]
- **is a prerequisite for**: [[Standard Deviation]], [[Variance]]
