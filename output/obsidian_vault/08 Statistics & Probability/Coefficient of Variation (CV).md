---
id: coefficient_of_variation
type: Metric
domain: "Statistics & Probability"
aliases: ["CV", "relative standard deviation", "RSD"]
tags: [lssbb/Metric, domain/statistics, phase/measure]
---
# Coefficient of Variation (CV)

> The standard deviation expressed as a percentage of the mean, CV = s ÷ x̄ × 100%. It allows variability to be compared across measures with different units or magnitudes (ratio-scale data only).

**Example:** process A (bolts) has x̄ = 10 mm and s = 0.05 mm, so CV = 0.5%. Process B (shafts) has x̄ = 500 mm and s = 1.5 mm, so CV = 0.3%. B is relatively more consistent despite its larger s.

CV is also used in queueing (Ca, Cs in Kingman's formula, see [[Little's Law]]) and in lab precision reporting. Do not use it for interval data (°C) or when the mean is near zero.

## Relationships

- **is part of**: [[Descriptive Statistics]]
- **uses**: [[Mean (Arithmetic Average)]], [[Standard Deviation]]
- **requires (prerequisite)**: [[Standard Deviation]]
- **is used in**: [[Measure Phase]]
- **is related to**: [[Standard Deviation]]
