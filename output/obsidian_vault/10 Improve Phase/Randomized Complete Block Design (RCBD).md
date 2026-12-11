---
id: randomized_block_design
type: Methodology
domain: "Improve Phase"
aliases: ["RCBD", "randomized block design", "blocked design"]
tags: [lssbb/Methodology, domain/improve]
bok: "ASQ CSSBB VII.A.4"
---
# Randomized Complete Block Design (RCBD)

> A design in which every treatment is applied once within each block (a homogeneous group such as a batch, day or operator), in random order within the block. Block-to-block variation is removed from the error, which improves precision.

**Example:** compare 4 catalysts using 5 raw-material batches (the blocks). Each batch is split into 4 portions, one per catalyst, in random order.
- Analysis: two-way ANOVA without interaction (catalyst + batch).
- The batch effect, possibly large, no longer inflates the error, so smaller catalyst differences become detectable.

**Model:** yᵢⱼ = μ + τᵢ (treatment) + βⱼ (block) + εᵢⱼ.

## Relationships

- **is part of**: [[Experimental Designs]]
- **uses**: [[Blocking]], [[Two-Way ANOVA]]
- **is related to**: [[Blocking]], [[Completely Randomized Design (CRD)]], [[Latin Square Design]], [[Two-Way ANOVA]]
- **is an alternative to**: [[Friedman Test]]
- **is extended by**: [[Latin Square Design]]
