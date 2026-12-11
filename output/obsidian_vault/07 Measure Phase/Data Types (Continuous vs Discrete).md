---
id: data_types
type: Concept
domain: "Measure Phase"
aliases: ["Types of data", "variables vs attribute data", "quantitative vs qualitative data"]
tags: [lssbb/Concept, domain/measure, phase/measure]
bok: "ASQ CSSBB V.B.1 · IASSC 2.2"
---
# Data Types (Continuous vs Discrete)

> The classification of data that drives tool selection, sample size and analysis. Continuous (variables) data are measured on a scale; discrete (attribute) data are counts or categories (binary, count, nominal, ordinal).

| Type | Examples | Typical distribution | Charts / tests |
|---|---|---|---|
| **Continuous (variables)** | Time, length, weight, temperature, cost | Normal, lognormal, Weibull… | Histogram, I-MR / X̄-R, t-test, ANOVA, regression |
| **Discrete: binary** | Pass/fail, on time/late | Binomial | p / np chart, proportion tests, logistic regression |
| **Discrete: count** | Defects per unit, calls per hour | Poisson | c / u chart, Poisson rate test |
| **Discrete: nominal (categorical)** | Defect type, supplier, shift | Multinomial | Pareto, χ² test |
| **Discrete: ordinal** | Ratings 1–5, severity classes | – | Nonparametric tests, Kappa / Kendall |

### Why it matters
- Continuous data carry **more information**, so smaller samples are needed and capability can be estimated directly.
- To estimate a 1% defect rate within ±0.5% (95% confidence) you need about **1,520 units**. A continuous measurement of the same characteristic can estimate capability from about 50–100 measurements.
- **Prefer continuous data** whenever possible: record the actual time, not just "late / on time".

## Relationships

- **is part of**: [[Data Types & Data Collection]]
- **is related to**: [[Continuous (Variables) Data]], [[Control Chart Selection]], [[Discrete (Attribute) Data]], [[Hypothesis Test Selection Roadmap]], [[Measurement Scales (NOIR)]]
- **is used in**: [[Measure Phase]]
- **has subtype**: [[Continuous (Variables) Data]], [[Discrete (Attribute) Data]]
- **is used by**: [[Control Chart Selection]]
