---
id: data_transformation
type: Tool
domain: "Analyze Phase"
aliases: ["Transformations", "log transform", "square root transform", "ladder of powers"]
tags: [lssbb/Tool, domain/analyze, phase/measure, phase/analyze]
---
# Data Transformation

> Applying a mathematical function (log, square root, reciprocal, Box-Cox, arcsine-square-root) to a variable to stabilize variance, achieve approximate normality or linearize a relationship, so that standard methods apply. Results are then interpreted or back-transformed carefully.

| Situation | Typical transformation |
|---|---|
| Right-skewed positive data; variance ∝ mean² | log(y) |
| Counts (Poisson); variance ∝ mean | √y (or √(y + 0.5)) |
| Proportions between 0 and 1 | arcsine √p, or logit |
| Rates / times where the reciprocal is natural | 1/y (for example time → speed) |
| Unknown | [[Box-Cox Transformation|Box-Cox]] chooses λ |

**Interpreting log models:** if ln(y) = b₀ + b₁x, a one-unit increase in x multiplies y by e^b₁, approximately a 100·b₁% change for small b₁.

**Back-transforming:** the back-transformed mean of logs is the **geometric mean** (≈ median), not the arithmetic mean. Transform **specification limits** consistently in capability work.

## Relationships

- **is part of**: [[Correlation & Regression]]
- **uses**: [[Box-Cox Transformation]]
- **is related to**: [[Box-Cox Transformation]], [[Capability for Non-Normal Data]], [[Data Coding]], [[Polynomial & Nonlinear Regression]], [[Residual Analysis]]
- **is used in**: [[Analyze Phase]], [[Measure Phase]]
