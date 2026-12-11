---
id: response_surface_methodology
type: Methodology
domain: "Improve Phase"
aliases: ["RSM", "response surface", "quadratic model", "contour plot"]
tags: [lssbb/Methodology, domain/improve, phase/improve]
bok: "ASQ CSSBB VII.A · IASSC 4.4"
---
# Response Surface Methodology (RSM)

> A collection of sequential design and modelling techniques for finding optimal settings when the response is curved. It moves toward the optimum with first-order designs and steepest ascent, then fits a second-order (quadratic) model with central composite or Box-Behnken designs and analyzes the surface.

```formula
Second-order model:  ŷ = b₀ + Σ bᵢxᵢ + Σ bᵢᵢxᵢ² + ΣΣ bᵢⱼxᵢxⱼ
Stationary point:    x* = −½ B⁻¹ b     (B = matrix of quadratic/interaction coefficients)
```
### Sequence
1. A first-order design (factorial + centre points) far from the optimum shows a large linear effect and no curvature.
2. **[[Method of Steepest Ascent|Steepest ascent]]:** move along the gradient until the response stops improving.
3. Near the optimum, curvature appears. Run a **CCD or Box-Behnken** design and fit the quadratic model.
4. **Analyze:** contour and surface plots; canonical analysis (maximum, minimum or saddle); ridge analysis.
5. **Optimize and confirm** ([[Response Optimization & Desirability]], [[Confirmation Runs]]).

Introduced by Box and Wilson (1951) for chemical process optimization.


> [!example] Computed worked example: Response surface: rotatable central composite design for reaction yield

> Factors: x₁ = temperature, coded (T − 160)/10 °C; x₂ = time, coded (t − 40)/10 min. Rotatable CCD: 4 factorial + 4 axial (α = √2 ≈ 1.414) + 5 centre points = **13 runs** (illustrative data, seed 1951).
>
> | Run | x₁ | x₂ | Yield % |
> | ---: | ---: | ---: | ---: |
> | 1 | −1.000 | −1.000 | 71.30 |
> | 2 | 1.000 | −1.000 | 77.01 |
> | 3 | −1.000 | 1.000 | 76.46 |
> | 4 | 1.000 | 1.000 | 78.00 |
> | 5 | −1.414 | 0.000 | 72.73 |
> | 6 | 1.414 | 0.000 | 78.25 |
> | 7 | 0.000 | −1.414 | 74.38 |
> | 8 | 0.000 | 1.414 | 78.54 |
> | 9 | 0.000 | 0.000 | 79.78 |
> | 10 | 0.000 | 0.000 | 80.03 |
> | 11 | 0.000 | 0.000 | 80.57 |
> | 12 | 0.000 | 0.000 | 80.11 |
> | 13 | 0.000 | 0.000 | 80.09 |
>
> **Fitted second-order model:**
>
> | Term | Coefficient | SE | p |
> | :--- | ---: | ---: | ---: |
> | Intercept | 80.116 | 0.124 | < 0.0001 |
> | x1 | 1.882 | 0.098 | < 0.0001 |
> | x2 | 1.504 | 0.098 | < 0.0001 |
> | x1² | −2.384 | 0.105 | < 0.0001 |
> | x2² | −1.899 | 0.105 | < 0.0001 |
> | x1·x2 | −1.042 | 0.138 | 0.0001 |
>
> R² = 0.995, adjusted R² = 0.992, lack-of-fit judged by the centre-point replicates.
>
> **Stationary point:** x* = −½·B⁻¹·b = (0.328, 0.306) coded, that is **T ≈ 163.3 °C, t ≈ 43.1 min**, with predicted yield **80.65%**. The eigenvalues of B are −2.716 and −1.566. Both are negative, so this is a **maximum** (not a saddle). Confirm with 3–5 runs at these settings.
>
> ![[rsm_ccd_42.svg]]


## Relationships

- **is part of**: [[Experimental Designs]]
- **uses**: [[Box-Behnken Design]], [[Central Composite Design (CCD)]], [[Method of Steepest Ascent]], [[Polynomial & Nonlinear Regression]]
- **was developed / popularized by**: [[George E. P. Box]]
- **is related to**: [[Centre Points]], [[Definitive Screening Design (DSD)]], [[Design of Experiments (DOE)]], [[Evolutionary Operation (EVOP)]], [[Mixture Designs]], [[Polynomial & Nonlinear Regression]], [[Response Optimization & Desirability]]
- **requires (prerequisite)**: [[Full Factorial Design (2ᵏ)]], [[Polynomial & Nonlinear Regression]]
- **is used in**: [[Improve Phase]]
- **has subtype**: [[Box-Behnken Design]], [[Central Composite Design (CCD)]], [[Method of Steepest Ascent]]
