---
id: doe_terminology
type: Concept
domain: "Improve Phase"
aliases: ["DOE vocabulary", "factor", "level", "response", "treatment", "run"]
tags: [lssbb/Concept, domain/improve]
bok: "ASQ CSSBB VII.A.1 · IASSC 4.3"
---
# DOE Terminology

> The vocabulary of designed experiments: factors, levels, responses, runs, treatments, replication vs repetition, randomization, blocking, main effects, interactions, aliasing, resolution, orthogonality, balance, centre points, coded units, and noise and nuisance factors.

| Term | Meaning |
|---|---|
| **Factor** | A controlled input (X): temperature, supplier, speed. Quantitative or categorical |
| **Level** | A setting of a factor: low/high (−1/+1 in coded units), or 3+ levels |
| **Response** | The measured output (Y) |
| **Treatment / run** | One combination of factor levels that is executed |
| **Design matrix** | Table of all runs with coded levels |
| **Replicate** | Independent repeat of a run, including setup (estimates pure error) |
| **Repetition** | Repeated measurement without resetting (estimates only measurement and short-term noise) |
| **Randomization** | Random run order, which protects against lurking variables |
| **Block** | A group of runs under homogeneous conditions (day, batch), used to remove nuisance variation |
| **Main effect** | Average change in Y from low to high of one factor |
| **Interaction** | When one factor's effect depends on another's level |
| **Alias / confounding** | Effects that cannot be separated in a fractional design |
| **Resolution** | Degree of aliasing (III, IV, V) |
| **Orthogonal** | Factor columns uncorrelated, so effects are estimated independently |
| **Balanced** | Each level appears equally often |
| **Centre point** | Run at the middle level of all numeric factors (checks curvature) |
| **Noise factor** | Uncontrollable variable in normal operation (humidity, wear) |
| **Nuisance factor** | Known source of variation not of interest, blocked out (batch, day) |
| **Covariate** | Measured but uncontrolled variable, included in the analysis |
| **Standard (Yates) order** | Systematic listing of runs (−,+ alternating in column A, pairs in B, …) |

## Relationships

- **is part of**: [[DOE Fundamentals & Planning]]
- **is related to**: [[Data Coding]], [[Design of Experiments (DOE)]], [[Noise Factors]]
- **is used by**: [[Design of Experiments (DOE)]]
