---
id: replication
type: Concept
domain: "Improve Phase"
aliases: ["Replicates", "replicate runs", "pure error"]
tags: [lssbb/Concept, domain/improve]
bok: "ASQ CSSBB VII.A.2"
---
# Replication

> Running the same treatment combination more than once, as fully independent runs (each with its own setup), to estimate pure experimental error and increase the precision of effect estimates. It is distinct from repetition (repeated measurements of the same run).

- **Replication** captures all the run-to-run variation (setup, material, environment), so it gives a valid error estimate for significance tests.
- **Repetition** (measuring the same part 3 times, or 3 consecutive parts from one setup) underestimates the error, which leads to false significance.
- **How many replicates?** Use power analysis. The standard error of an effect = 2σ/√N, where N is the total number of runs. Doubling N shrinks it by about 30%.
- Unreplicated designs rely on [[Effect Sparsity, Hierarchy & Heredity|effect sparsity]] and [[Normal & Pareto Plots of Effects (Lenth's Method)|normal or Lenth plots]], or on centre points, to judge effects.

## Relationships

- **is part of**: [[DOE Fundamentals & Planning]]
- **was developed / popularized by**: [[Sir Ronald A. Fisher]]
- **contrasts with**: [[Randomization]]
- **is related to**: [[Centre Points]], [[Randomization]], [[Sample Size Determination]], [[Statistical Power (1 − β)]]
- **is used by**: [[Design of Experiments (DOE)]], [[Full Factorial Design (2ᵏ)]]
- **is a prerequisite for**: [[Design of Experiments (DOE)]]
