---
id: definitive_screening_design
type: Methodology
domain: "Improve Phase"
aliases: ["DSD", "definitive screening"]
tags: [lssbb/Methodology, domain/improve]
---
# Definitive Screening Design (DSD)

> A modern three-level screening design (Jones & Nachtsheim, 2011) with about 2k + 1 runs for k factors. Main effects are unaliased with two-factor interactions and quadratic effects, and the quadratic effects are estimable, so curvature can be detected during screening.

- **Example:** 6 continuous factors in **13 runs** (or 17 with extra runs for robustness).
- Main effects are orthogonal to the 2FIs and quadratic terms, so screening is not distorted by curvature.
- If only 3 factors turn out active, the DSD can often fit a full quadratic model in those 3 factors directly, which may make an RSM follow-up unnecessary.
- **Limitation:** 2FIs and quadratic effects are partially aliased with each other, which makes them hard to separate if many are active.

## Relationships

- **is part of**: [[Experimental Designs]]
- **is an alternative to**: [[Fractional Factorial Design (2ᵏ⁻ᵖ)]], [[Plackett-Burman Design]]
- **is related to**: [[Fractional Factorial Design (2ᵏ⁻ᵖ)]], [[Plackett-Burman Design]], [[Response Surface Methodology (RSM)]]
