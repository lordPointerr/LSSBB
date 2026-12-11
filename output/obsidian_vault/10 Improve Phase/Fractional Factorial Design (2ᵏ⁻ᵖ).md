---
id: fractional_factorial_design
type: Methodology
domain: "Improve Phase"
aliases: ["Fractional factorial", "2^(k-p)", "half fraction", "screening design"]
tags: [lssbb/Methodology, domain/improve, phase/improve, phase/analyze]
bok: "ASQ CSSBB VII.A.4 · IASSC 4.5"
---
# Fractional Factorial Design (2ᵏ⁻ᵖ)

> A carefully chosen fraction (1/2, 1/4, …) of a full two-level factorial. It needs 2ᵏ⁻ᵖ runs, uses generators to assign extra factors to interaction columns, and trades some aliasing for large savings in runs. It is ideal for screening many factors.

**Construction:** write a full factorial in k − p "base" factors, then define each extra factor as a product of base columns (the **generators**, for example E = ABCD).

| Design | Runs | Resolution | Use |
|---|---|---|---|
| 2⁴⁻¹ (D = ABC) | 8 | IV | 4 factors, cheap |
| 2⁵⁻¹ (E = ABCD) | 16 | V | 5 factors, full 2FI information |
| 2⁶⁻² | 16 | IV | 6-factor screening |
| 2⁷⁻⁴ | 8 | III | 7-factor rough screening (saturated) |

**Follow-up strategies:** **fold-over** (rerun with all signs reversed) de-aliases main effects from 2FIs in Resolution III designs. A semi-fold, or added runs, can resolve specific aliases. Keep the experiment sequential: screen, then augment.


> [!example] Computed worked example: 2⁵⁻¹ fractional factorial (Resolution V) screening with Lenth's method

> Five factors screened in **16 runs** instead of 32. The design is a full 2⁴ in A, B, C, D, with generator **E = ABCD**, so the defining relation is **I = ABCDE** (Resolution V). Unreplicated; illustrative data, seed 1959.
>
> Effects (sorted by size) and their aliases. In Resolution V, each main effect is aliased with a 4-factor interaction and each 2FI with a 3FI, all assumed negligible:
>
> | Effect | Estimate | Aliased with | Lenth |
> | :--- | ---: | :--- | :--- |
> | A | 3.244 | BCDE | **clearly active** (> SME) |
> | E | −2.161 | ABCD | **clearly active** (> SME) |
> | C | 2.070 | ABDE | **clearly active** (> SME) |
> | AC | 1.493 | BDE | **clearly active** (> SME) |
> | AB | 0.444 | CDE | borderline (ME–SME) |
> | CE | 0.297 | ABD |  |
> | B | 0.237 | ACDE |  |
> | D | 0.179 | ABCE |  |
> | BD | 0.124 | ACE |  |
> | AE | −0.115 | BCD |  |
> | DE | 0.087 | ABC |  |
> | BE | −0.077 | ACD |  |
> | AD | −0.063 | BCE |  |
> | CD | −0.035 | ABE |  |
> | BC | 0.004 | ADE |  |
>
> **Lenth's method:** s₀ = 1.5 × median|effect| = 0.268; PSE = 0.172; margin of error ME = t(0.975, 5) × PSE = **0.443**; simultaneous ME (SME) = 0.900.
>
> **Clearly active (beyond SME):** A, C, E, AC. **Borderline (between ME and SME):** AB. Treat it as a hypothesis to confirm, because with 15 effects tested some fall past the individual ME by chance. A, C and E are the vital few, and the **AC interaction** is real (heredity: both parents are active). B and D can be set for cost and convenience. Next step: a follow-up design in A, C and E with centre points (or an RSM if curvature appears).
>
> ![[doe_fractional_41.svg]]


## Relationships

- **is part of**: [[Experimental Designs]]
- **uses**: [[Confounding & Aliasing]], [[Design Resolution]], [[Effect Sparsity, Hierarchy & Heredity]]
- **extends / generalizes**: [[Full Factorial Design (2ᵏ)]]
- **is related to**: [[Confounding & Aliasing]], [[Definitive Screening Design (DSD)]], [[Design Resolution]], [[Effect Sparsity, Hierarchy & Heredity]], [[Full Factorial Design (2ᵏ)]], [[Plackett-Burman Design]], [[Taguchi Orthogonal Arrays]]
- **requires (prerequisite)**: [[Confounding & Aliasing]], [[Design Resolution]], [[Full Factorial Design (2ᵏ)]]
- **is used in**: [[Analyze Phase]], [[Improve Phase]]
- **is used by**: [[Design of Experiments (DOE)]]
- **has subtype**: [[Plackett-Burman Design]]
- **is an alternative to**: [[Definitive Screening Design (DSD)]]
