---
id: confounding_aliasing
type: Concept
domain: "Improve Phase"
aliases: ["Aliasing", "alias structure", "confounded effects", "defining relation", "generator"]
tags: [lssbb/Concept, domain/improve]
bok: "ASQ CSSBB VII.A.4 · IASSC 4.5"
---
# Confounding & Aliasing

> In fractional factorial (and blocked) designs, certain effects cannot be estimated separately because their columns are identical. Each estimated contrast measures the sum of aliased effects, as defined by the design's generators and defining relation.

**Example: 2⁴⁻¹ design** (8 runs for 4 factors) with generator **D = ABC**.
- Defining relation: **I = ABCD**.
- Multiplying each effect by I gives the aliases: A = BCD, B = ACD, C = ABD, D = ABC; **AB = CD**, **AC = BD**, **AD = BC**.
- So the "AB" column estimates AB + CD together.

**Handling aliasing**
- Choose a design of adequate [[Design Resolution|resolution]].
- Use process knowledge and the [[Effect Sparsity, Hierarchy & Heredity|heredity principle]] to decide which alias is likely to be active.
- **Fold over** (run the mirror-image fraction) or add runs to de-alias the effects that matter.

## Relationships

- **is part of**: [[DOE Fundamentals & Planning]]
- **is related to**: [[Blocking]], [[Design Resolution]], [[Fractional Factorial Design (2ᵏ⁻ᵖ)]]
- **is used by**: [[Fractional Factorial Design (2ᵏ⁻ᵖ)]]
- **is a prerequisite for**: [[Fractional Factorial Design (2ᵏ⁻ᵖ)]]
