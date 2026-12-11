---
id: degrees_of_freedom
type: Concept
domain: "Statistics & Probability"
aliases: ["df", "DF", "degrees of freedom"]
tags: [lssbb/Concept, domain/statistics]
---
# Degrees of Freedom (df)

> The number of independent pieces of information available to estimate a quantity after constraints (such as estimated means) are accounted for. Examples are n − 1 for a sample variance, (r − 1)(c − 1) for a contingency table, and the partitioned df in ANOVA.

| Situation | df |
|---|---|
| Sample variance / one-sample t | n − 1 |
| Two-sample pooled t | n₁ + n₂ − 2 (Welch: fractional) |
| One-way ANOVA, k groups, N total | between k − 1; within N − k; total N − 1 |
| Simple regression | regression 1; error n − 2 |
| χ² contingency table r × c | (r − 1)(c − 1) |
| χ² goodness of fit with k categories, m estimated parameters | k − 1 − m |

**Intuition:** with n = 5 deviations from x̄, once you know 4 of them the 5th is fixed (they must sum to zero), so only 4 are free.

<!-- =================================================== GRAPHICAL METHODS -->

## Relationships

- **is part of**: [[Descriptive Statistics]]
- **is related to**: [[ANOVA Table]], [[Chi-Square (χ²) Distribution]], [[F Distribution]], [[Student's t Distribution]]
- **is a prerequisite for**: [[Chi-Square (χ²) Distribution]], [[Student's t Distribution]]
