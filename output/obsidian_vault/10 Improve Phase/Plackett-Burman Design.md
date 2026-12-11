---
id: plackett_burman_design
type: Methodology
domain: "Improve Phase"
aliases: ["PB design", "Plackett Burman"]
tags: [lssbb/Methodology, domain/improve]
---
# Plackett-Burman Design

> Two-level Resolution III screening designs whose run count is a multiple of 4 (12, 20, 24, …). They screen up to N − 1 factors in N runs, with main effects partially aliased with many two-factor interactions.

Published by Plackett and Burman (1946). **Example:** screen 11 factors in only **12 runs**. Each two-factor interaction is spread (partially aliased) over many main-effect columns rather than fully aliased with one. This makes the designs useful when interactions are believed small, but risky otherwise.

**Use when:** many factors, an expensive run budget, and the goal is to find the vital few for a follow-up full or fractional factorial.

## Relationships

- **is part of**: [[Experimental Designs]]
- **is a type of**: [[Fractional Factorial Design (2ᵏ⁻ᵖ)]]
- **is related to**: [[Definitive Screening Design (DSD)]], [[Design Resolution]], [[Fractional Factorial Design (2ᵏ⁻ᵖ)]]
- **is an alternative to**: [[Definitive Screening Design (DSD)]]
