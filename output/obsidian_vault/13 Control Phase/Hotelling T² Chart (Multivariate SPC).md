---
id: hotelling_t2_chart
type: Chart
domain: "Control Phase"
aliases: ["T-squared chart", "multivariate control chart", "Hotelling's T2"]
tags: [lssbb/Chart, domain/control, phase/measure, phase/control]
---
# Hotelling T² Chart (Multivariate SPC)

> A multivariate control chart that combines several correlated quality characteristics into one statistic, T² = (x − x̄)ᵀS⁻¹(x − x̄), accounting for their correlation. It detects unusual combinations that separate univariate charts would miss.

**Why it is needed:** suppose length and width of a stamped part are strongly positively correlated. A part that is long but narrow can be within both univariate limits yet very unusual jointly. T² flags it, because it lies outside the correlation ellipse.

**Practice:** compute the limits from F- or χ²-based formulas (Phase I vs Phase II differ). When T² signals, **decompose** it (for example the MYT decomposition) or look at the variable contributions to find which variables caused the signal. For many variables (dozens of sensors), use PCA-based charts (T² on the principal components plus SPE / Q residual charts).

## Relationships

- **is part of**: [[Advanced & Special-Purpose Control Charts]]
- **is a type of**: [[Control Chart]]
- **uses**: [[Bivariate Normal Distribution]]
- **is used in**: [[Control Phase]], [[Measure Phase]]
- **is related to**: [[Bivariate Normal Distribution]], [[Multivariate Analysis (Overview)]], [[Principal Component Analysis (PCA)]]
