---
id: factor_analysis
type: Tool
domain: "Analyze Phase"
aliases: ["Exploratory factor analysis", "EFA", "latent factors", "varimax rotation"]
tags: [lssbb/Tool, domain/analyze, phase/analyze]
bok: "ASQ CSSBB VI.A.3"
---
# Factor Analysis

> A technique that models observed variables as linear combinations of a few unobserved latent factors plus unique error. It explains the correlations among variables (for example survey items) by underlying constructs, often with rotation (varimax) for interpretability.

**PCA vs factor analysis:** PCA summarizes the **total variance** with components (data reduction). Factor analysis models the **shared (common) variance** as caused by latent factors (a measurement model).

**Example:** a 15-question customer survey reduces to three factors, *speed* (wait time, callback, delivery questions), *competence* (accuracy, knowledge) and *courtesy* (friendliness, respect). This lets the team build a [[CTQ Tree]] from validated constructs instead of 15 noisy items.

**Steps:** check suitability (correlations, KMO statistic) → extract the factors → decide how many → rotate (varimax for uncorrelated factors, oblique for correlated ones) → name the factors from their loadings → compute the factor scores.

## Relationships

- **is part of**: [[Multivariate Analysis]]
- **is a type of**: [[Multivariate Analysis (Overview)]]
- **contrasts with**: [[Principal Component Analysis (PCA)]]
- **is used in**: [[Analyze Phase]]
- **is related to**: [[Multivariate Analysis (Overview)]], [[Principal Component Analysis (PCA)]]
