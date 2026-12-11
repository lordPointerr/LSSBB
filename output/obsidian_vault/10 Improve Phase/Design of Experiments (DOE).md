---
id: design_of_experiments
type: Methodology
domain: "Improve Phase"
aliases: ["DOE", "designed experiments", "experimental design", "DoE", "factorial experiments"]
tags: [lssbb/Methodology, domain/improve, phase/improve, phase/analyze]
bok: "ASQ CSSBB VII.A · IASSC 4.3"
---
# Design of Experiments (DOE)

> A structured method for deliberately changing several input factors at once, according to a planned design, to determine their effects and interactions on one or more responses with minimal runs. It establishes cause and effect and finds optimal, robust settings.

### Why DOE beats trial and error
- **Causation:** you control the Xs, so the effects are causal (with randomization).
- **Efficiency:** every run informs every factor estimate. A 2⁴ design (16 runs) estimates 4 main effects, 6 two-factor interactions and more, with each effect estimated from all 16 runs.
- **Interactions:** only multi-factor designs reveal when the effect of one X depends on another, which [[One-Factor-at-a-Time (OFAT)|OFAT]] misses.
- **Prediction:** it gives an equation Y = f(X) for optimizing and setting tolerances.

### Sequential experimentation (Box)
1. **Screening:** many factors (6–15), find the vital few ([[Fractional Factorial Design (2ᵏ⁻ᵖ)]], [[Plackett-Burman Design]], [[Definitive Screening Design (DSD)]]).
2. **Characterization:** quantify the main effects and interactions of 2–5 factors ([[Full Factorial Design (2ᵏ)]]), with centre points to check curvature.
3. **Optimization:** a curved response surface ([[Response Surface Methodology (RSM)]], [[Central Composite Design (CCD)]]).
4. **Robustness:** settings insensitive to noise ([[Robust Design]], [[Parameter Design (Robust Parameter Design)]]).
5. **Confirmation** ([[Confirmation Runs]]).

### Classic teaching exercises
Box's paper helicopter (maximize flight time), catapults (hit a distance target) and "statapults" teach DOE hands-on with cheap materials.

## Relationships

- **is part of**: [[DOE Fundamentals & Planning]]
- **uses**: [[Blocking]], [[DOE Terminology]], [[Fractional Factorial Design (2ᵏ⁻ᵖ)]], [[Full Factorial Design (2ᵏ)]], [[Randomization]], [[Replication]]
- **was developed / popularized by**: [[Genichi Taguchi]], [[George E. P. Box]], [[Sir Ronald A. Fisher]]
- **is related to**: [[1935 · Fisher's The Design of Experiments]], [[Correlation vs Causation]], [[DOE Terminology]], [[Multicollinearity]], [[Multiple Linear Regression]], [[One-Factor-at-a-Time (OFAT)]], [[Planning a Designed Experiment]], [[Response Surface Methodology (RSM)]], [[Robust Design]], [[Shainin System (Red X)]], [[Y = f(X) (Transfer Function)]]
- **requires (prerequisite)**: [[Blocking]], [[One-Way ANOVA]], [[Randomization]], [[Replication]]
- **is used in**: [[Analyze Phase]], [[Improve Phase]]
- **was influenced by**: [[Sir Ronald A. Fisher]]
- **is used by**: [[DMADV]], [[Example Project 1- Reducing Shaft Diameter Variation (Manufacturing DMAIC)]], [[Parameter Design (Robust Parameter Design)]], [[Root Cause Verification]]
- **contrasts with**: [[One-Factor-at-a-Time (OFAT)]]
- **is a prerequisite for**: [[Full Factorial Design (2ᵏ)]]
- **is illustrated by**: [[The Lady Tasting Tea (Fisher's Experiment)]]
