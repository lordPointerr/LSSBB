---
id: response_optimization
type: Tool
domain: "Improve Phase"
aliases: ["Desirability function", "multiple response optimization", "overlaid contour plot", "optimizer"]
tags: [lssbb/Tool, domain/improve, phase/improve]
---
# Response Optimization & Desirability

> Using the fitted model(s) to find factor settings that best meet response goals (maximize, minimize or hit a target), for one or several responses at once. Tools include contour overlays and the Derringer-Suich desirability function, which combines individual desirabilities into a geometric mean.

```formula
Individual desirability dᵢ ∈ [0, 1] (0 = unacceptable, 1 = ideal)
Composite desirability D = (d₁^w₁ · d₂^w₂ · … · dₘ^wₘ)^(1/Σwᵢ)
```
**Example:** maximize tensile strength (d₁) while keeping cost below a limit (d₂) and hitting a target elongation (d₃). The optimizer finds the settings with the highest D. Then check:
- **robustness:** is the optimum on a flat plateau or a sharp peak? Prefer flat regions;
- **feasibility and cost** of the settings;
- the **prediction interval** at the optimum.

Overlaid contour plots show the "sweet spot" where all the responses meet their specifications simultaneously.

## Relationships

- **is part of**: [[Analyzing Experiments]]
- **is related to**: [[Parameter Design (Robust Parameter Design)]], [[Response Surface Methodology (RSM)]], [[Robust Design]]
- **is used in**: [[Improve Phase]]
- **follows**: [[Analyzing a Designed Experiment (Step by Step)]]
- **is used by**: [[DMADOV]]
