---
id: full_factorial_design
type: Methodology
domain: "Improve Phase"
aliases: ["2^k factorial", "two-level factorial", "full factorial", "general full factorial"]
tags: [lssbb/Methodology, domain/improve, phase/improve]
bok: "ASQ CSSBB VII.A.5 · IASSC 4.4"
---
# Full Factorial Design (2ᵏ)

> An experiment that runs every combination of factor levels. The two-level 2ᵏ design needs 2ᵏ runs per replicate and estimates all main effects and interactions without aliasing; it is the workhorse for characterizing 2–5 factors.

| k factors | Runs (1 replicate) | Effects estimable |
|---|---|---|
| 2 | 4 | A, B, AB |
| 3 | 8 | 3 main, 3 2FI, 1 3FI |
| 4 | 16 | 4 + 6 + 4 + 1 = 15 |
| 5 | 32 | 31 |

**Design matrix 2³ (standard order):** A = − + − + − + − +; B = − − + + − − + +; C = − − − − + + + +. The interaction columns are products of these (AB = A×B).

**Properties:** orthogonal and balanced, so each effect is estimated independently with the same precision. With centre points it checks curvature, and with replication it gives a pure error estimate.


> [!example] Computed worked example: 2³ full factorial with replication: injection-molded part strength

> Factors and levels: **A** = barrel temperature (220 / 250 °C), **B** = injection pressure (80 / 120 bar), **C** = hold time (5 / 10 s). Response: tensile strength (MPa). 8 runs × 2 replicates = 16 runs in random order (illustrative data, seed 1935).
>
> Design matrix (coded units, standard order) and responses:
>
> | A | B | C | y (rep 1) | y (rep 2) |
> | ---: | ---: | ---: | ---: | ---: |
> | −1 | −1 | −1 | 44.91 | 44.99 |
> | 1 | −1 | −1 | 48.19 | 49.77 |
> | −1 | 1 | −1 | 45.96 | 46.78 |
> | 1 | 1 | −1 | 60.39 | 56.69 |
> | −1 | −1 | 1 | 46.34 | 46.32 |
> | 1 | −1 | 1 | 50.94 | 51.05 |
> | −1 | 1 | 1 | 45.58 | 46.14 |
> | 1 | 1 | 1 | 57.71 | 59.09 |
>
> Effect = 2 × coefficient (coded). The standard error comes from the 8 df of replication; t-critical = 2.306:
>
> | Term | Effect | Coefficient | SE coef | t | p | Significant |
> | :--- | ---: | ---: | ---: | ---: | ---: | :--- |
> | A | 8.351 | 4.176 | 0.273 | 15.29 | < 0.0001 | **yes** |
> | B | 4.479 | 2.239 | 0.273 | 8.20 | < 0.0001 | **yes** |
> | C | 0.686 | 0.343 | 0.273 | 1.26 | 0.2444 |  |
> | AB | 4.004 | 2.002 | 0.273 | 7.33 | < 0.0001 | **yes** |
> | AC | 0.251 | 0.126 | 0.273 | 0.46 | 0.6578 |  |
> | BC | −1.011 | −0.506 | 0.273 | −1.85 | 0.1013 |  |
> | ABC | −0.066 | −0.033 | 0.273 | −0.12 | 0.9065 |  |
>
> **Reduced model** (A, B, AB; hierarchy respected): R² = 0.964, adjusted R² = 0.955.
>
> - Coded: **ŷ = 50.05 + 4.18·A + 2.24·B + 2.00·A·B**
> - Uncoded: **ŷ = 130.25 + (−0.3889)·Temp + (−1.4562)·Press + 0.006673·Temp·Press**
>
> **Interpretation:** temperature has the largest effect, and the **positive AB interaction** means pressure helps much more at high temperature. Hold time (C) does not matter in this range, so use the shorter, cheaper 5 s. Best setting: A = 250 °C, B = 120 bar, predicted strength ≈ **58.5 MPa**. Next steps: confirmation runs, and centre points to check for curvature.
>
> ![[doe_2k_full_40.svg]]


## Relationships

- **is part of**: [[Experimental Designs]]
- **uses**: [[Centre Points]], [[Effect Estimation (Contrasts & Yates)]], [[Randomization]], [[Replication]]
- **is related to**: [[Centre Points]], [[Effect Estimation (Contrasts & Yates)]], [[Fractional Factorial Design (2ᵏ⁻ᵖ)]], [[Interaction Effect]], [[Main Effect]], [[Split-Plot Design]], [[Two-Way ANOVA]]
- **requires (prerequisite)**: [[Design of Experiments (DOE)]], [[Interaction Effect]], [[Main Effect]]
- **is used in**: [[Improve Phase]]
- **is used by**: [[Design of Experiments (DOE)]]
- **is extended by**: [[Fractional Factorial Design (2ᵏ⁻ᵖ)]]
- **is a prerequisite for**: [[Fractional Factorial Design (2ᵏ⁻ᵖ)]], [[Response Surface Methodology (RSM)]]
- **is illustrated by**: [[Example Project 1- Reducing Shaft Diameter Variation (Manufacturing DMAIC)]]
