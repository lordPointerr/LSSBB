---
id: friedman_test
type: Statistical Test
domain: "Analyze Phase"
aliases: ["Friedman", "Friedman rank test"]
tags: [lssbb/StatisticalTest, domain/analyze, phase/analyze]
---
# Friedman Test

> The nonparametric equivalent of a randomized block (two-way, no-interaction) ANOVA. It ranks the treatments within each block (for example each operator or each day) and tests whether the treatments differ consistently.

**Example:** 4 work methods are each tried by 5 operators (the blocks), measuring throughput.
- Ranking the methods within each operator gives the same order every time (method 1 best, method 4 worst).
- Friedman χ² = **15.0**, df = 3, p = **0.0018**, so the methods differ significantly.
- The analysis removes the large differences between operators without assuming normality.

## Relationships

- **is part of**: [[Nonparametric Tests]]
- **is an alternative to**: [[Randomized Complete Block Design (RCBD)]], [[Two-Way ANOVA]]
- **is used in**: [[Analyze Phase]]
