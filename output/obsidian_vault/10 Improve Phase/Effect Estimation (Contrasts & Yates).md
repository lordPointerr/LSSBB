---
id: effect_estimation
type: Tool
domain: "Improve Phase"
aliases: ["Contrast", "Yates algorithm", "effect calculation", "sum of squares of effect"]
tags: [lssbb/Tool, domain/improve, phase/improve]
---
# Effect Estimation (Contrasts & Yates)

> Calculating factorial effects from the design matrix: each effect's contrast is the sum of responses at + minus the sum at −; effect = contrast ÷ (N/2); coefficient = effect ÷ 2; SS = contrast² ÷ N. Yates' algorithm organizes the calculation by hand.

```formula
Contrast = Σ (sign · y)        Effect = Contrast / (N/2)        Coefficient = Effect / 2
SS_effect = Contrast² / N       SE(effect) = 2σ / √N      (N = total runs)
```
**Worked 2² example** (y = 60, 72, 54, 68 in standard order):
- Contrast_A = −60 + 72 − 54 + 68 = 26, so effect A = 26/2 = **13** and SS_A = 26²/4 = 169.
- Contrast_B = −60 − 72 + 54 + 68 = −10, so effect B = **−5**.
- Contrast_AB = +60 − 72 − 54 + 68 = 2, so effect AB = **1**.

## Relationships

- **is part of**: [[Analyzing Experiments]]
- **is related to**: [[Full Factorial Design (2ᵏ)]], [[Interaction Effect]], [[Main Effect]]
- **is used in**: [[Improve Phase]]
- **is used by**: [[Analyzing a Designed Experiment (Step by Step)]], [[Full Factorial Design (2ᵏ)]]
