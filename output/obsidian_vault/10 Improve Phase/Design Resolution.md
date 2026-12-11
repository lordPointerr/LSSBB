---
id: design_resolution
type: Concept
domain: "Improve Phase"
aliases: ["Resolution III", "Resolution IV", "Resolution V", "design resolution"]
tags: [lssbb/Concept, domain/improve]
bok: "ASQ CSSBB VII.A.4 · IASSC 4.5"
---
# Design Resolution

> A classification of fractional factorial designs by their aliasing. In Resolution III, main effects are aliased with two-factor interactions. In Resolution IV, main effects are clear of 2FIs, but 2FIs are aliased with each other. In Resolution V, main effects and 2FIs are clear of each other.

| Resolution | Aliasing | Typical use | Examples |
|---|---|---|---|
| **III** | Main effects ↔ 2FIs | Screening when interactions are assumed small | 2³⁻¹ (4 runs), 2⁷⁻⁴ (8 runs), Plackett-Burman |
| **IV** | Main effects clear of 2FIs; 2FIs ↔ 2FIs | Screening with some interaction protection | 2⁴⁻¹ (8), 2⁶⁻² (16), 2⁸⁻⁴ (16) |
| **V** | Main effects and 2FIs clear; 2FIs ↔ 3FIs | Characterization | 2⁵⁻¹ (16), 2⁸⁻² (64) |
| Full factorial | No aliasing | Characterization / small k | 2³ (8), 2⁴ (16) |

**Rule:** the resolution equals the length of the shortest "word" in the defining relation. For I = ABCD, the shortest word has 4 letters, so it is Resolution IV. Notation: 2^(k−p) with a Roman-numeral subscript, for example 2⁴⁻¹_IV.

## Relationships

- **is part of**: [[DOE Fundamentals & Planning]]
- **is related to**: [[Confounding & Aliasing]], [[Fractional Factorial Design (2ᵏ⁻ᵖ)]], [[Plackett-Burman Design]]
- **is used by**: [[Fractional Factorial Design (2ᵏ⁻ᵖ)]]
- **is a prerequisite for**: [[Fractional Factorial Design (2ᵏ⁻ᵖ)]]
