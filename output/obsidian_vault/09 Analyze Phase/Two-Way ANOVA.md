---
id: two_way_anova
type: Statistical Test
domain: "Analyze Phase"
aliases: ["Two-factor ANOVA", "factorial ANOVA", "interaction ANOVA"]
tags: [lssbb/StatisticalTest, domain/analyze, phase/analyze, phase/improve]
bok: "ASQ CSSBB VI.B.5"
---
# Two-Way ANOVA

> Analyzes the effects of two categorical factors (and their interaction) on a continuous response, partitioning the variation into factor A, factor B, the A×B interaction and error. It is the basis of factorial DOE and Gage R&R analysis.

```formula
SS_total = SS_A + SS_B + SS_AB + SS_error
F_A = MS_A/MS_E,  F_B = MS_B/MS_E,  F_AB = MS_AB/MS_E    (fixed effects, with replication)
```
**Interpret the interaction first.** If A×B is significant, the effect of A depends on the level of B, so main effects alone can mislead. Plot the [[Interaction Plot]].

**Without replication** (one observation per cell), the interaction cannot be separated from the error. Treat it as a randomized block design with an additivity assumption.


> [!example] Computed worked example: Two-way ANOVA with interaction: adhesive strength vs cure temperature × primer

> Bond strength (MPa) for 2 primers × 3 cure temperatures, 4 replicates per cell, in random order (24 runs, illustrative data, seed 22).
>
> | Source | df | SS | MS | F | p |
> | :--- | ---: | ---: | ---: | ---: | ---: |
> | Primer | 1 | 2.79 | 2.79 | 2.20 | 0.1551 |
> | Cure temperature | 2 | 75.16 | 37.58 | 29.69 | < 0.0001 |
> | Primer × Temperature | 2 | 85.10 | 42.55 | 33.62 | < 0.0001 |
> | Error | 18 | 22.78 | 1.27 |  |  |
>
> Cell means (MPa):
>
> | Primer | 120 °C | 140 °C | 160 °C |
> | :--- | ---: | ---: | ---: |
> | P1 | 20.64 | 26.62 | 29.19 |
> | P2 | 25.26 | 23.77 | 25.38 |
>
> **Interpretation:** the **interaction is significant** (p < 0.0001). The effect of temperature depends on the primer: P1 gains strongly from a hotter cure, while P2 hardly changes. Do not read the main effects alone. **Decision:** with P1, cure at 160 °C (best strength). If energy cost matters, P2 at 120–140 °C is a robust alternative that is insensitive to temperature, a robust-design insight.
>
> ![[two_way_anova_31.svg]]


## Relationships

- **is part of**: [[Analysis of Variance (ANOVA)]]
- **extends / generalizes**: [[One-Way ANOVA]]
- **is related to**: [[ANOVA Table]], [[Full Factorial Design (2ᵏ)]], [[Gage Repeatability & Reproducibility (GR&R)]], [[Interaction Effect]], [[Interaction Plot]], [[Randomized Complete Block Design (RCBD)]]
- **requires (prerequisite)**: [[Interaction Effect]], [[One-Way ANOVA]]
- **is used in**: [[Analyze Phase]], [[Improve Phase]]
- **is used by**: [[Gage Repeatability & Reproducibility (GR&R)]], [[Randomized Complete Block Design (RCBD)]]
- **is a prerequisite for**: [[Gage Repeatability & Reproducibility (GR&R)]]
- **is an alternative to**: [[Friedman Test]]
