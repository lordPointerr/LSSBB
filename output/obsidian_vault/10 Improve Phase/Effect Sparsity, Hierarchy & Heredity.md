---
id: effect_principles
type: Principle
domain: "Improve Phase"
aliases: ["Sparsity of effects", "hierarchical ordering", "effect heredity", "Pareto principle of effects"]
tags: [lssbb/Principle, domain/improve]
---
# Effect Sparsity, Hierarchy & Heredity

> Empirical principles that justify screening and fractional designs. Sparsity: only a few effects are usually important. Hierarchy: main effects tend to be larger than two-factor interactions, which tend to be larger than higher-order ones. Heredity: significant interactions usually involve factors with significant main effects.

- **Sparsity** (a Pareto principle for effects): in a 2⁵ design with 31 possible effects, typically only a handful matter. Normal plots of effects rely on this.
- **Hierarchy:** three-factor and higher interactions are rarely large, so they can be aliased or used as an error estimate.
- **Heredity:** if AB is active, A and/or B are likely to be active too. This helps choose between aliased interactions (for example AB = CD: if A and B are large but C and D are not, attribute the effect to AB).

<!-- =========================================================== DESIGNS -->

## Relationships

- **is part of**: [[DOE Fundamentals & Planning]]
- **is related to**: [[Fractional Factorial Design (2ᵏ⁻ᵖ)]], [[Model Selection & Reduction]], [[Normal & Pareto Plots of Effects (Lenth's Method)]]
- **is used by**: [[Fractional Factorial Design (2ᵏ⁻ᵖ)]], [[Normal & Pareto Plots of Effects (Lenth's Method)]]
