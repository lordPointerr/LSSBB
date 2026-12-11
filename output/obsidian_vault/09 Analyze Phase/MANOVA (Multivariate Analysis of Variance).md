---
id: manova
type: Statistical Test
domain: "Analyze Phase"
aliases: ["Multivariate ANOVA", "Wilks lambda", "Pillai trace"]
tags: [lssbb/StatisticalTest, domain/analyze, phase/analyze]
bok: "ASQ CSSBB VI.A.3"
---
# MANOVA (Multivariate Analysis of Variance)

> An extension of ANOVA that tests whether group means differ on several correlated response variables simultaneously, using statistics such as Wilks' lambda, Pillai's trace, Hotelling-Lawley trace and Roy's largest root.

**Example:** three suppliers' steel is compared on tensile strength, elongation and hardness together. Separate ANOVAs would inflate the Type I error and miss differences that exist only in combinations (for example a supplier with "normal" strength but an unusual strength-to-elongation balance).

**Statistics:** Pillai's trace is the most robust to assumption violations. Wilks' lambda is the most commonly reported.

**Assumptions:** multivariate normality, homogeneity of covariance matrices (Box's M test), independence.

If MANOVA is significant, follow up with univariate ANOVAs or discriminant analysis to see which responses drive the difference.

## Relationships

- **is part of**: [[Multivariate Analysis]]
- **is a type of**: [[Multivariate Analysis (Overview)]]
- **extends / generalizes**: [[One-Way ANOVA]]
- **is used in**: [[Analyze Phase]]
- **is related to**: [[Multivariate Analysis (Overview)]]
