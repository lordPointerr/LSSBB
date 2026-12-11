---
id: doe_planning_steps
type: Methodology
domain: "Improve Phase"
aliases: ["DOE planning", "experimental planning", "pre-experiment checklist"]
tags: [lssbb/Methodology, domain/improve]
bok: "ASQ CSSBB VII.A.3 · IASSC 4.3"
---
# Planning a Designed Experiment

> The pre-experimental steps that decide success: define the objective, choose and validate the response measurements, select the factors and bold-but-safe levels, pick a design that matches the objective and the run budget, plan replication, blocking and randomization, prepare run sheets, and plan the analysis and confirmation.

1. **Objective:** screening, characterization, optimization or robustness? What decision will the result support?
2. **Responses:** which Ys, and are they measured with an adequate gage ([[Gage Repeatability & Reproducibility (GR&R)|MSA]])? Prefer continuous responses.
3. **Factors:** brainstorm candidates (fishbone, C&E matrix, prior data). Classify them as control, noise or nuisance factors.
4. **Levels:** **bold** enough to produce detectable effects, but safe and feasible. Avoid settings that cannot be run together (or use constrained designs).
5. **Design selection:** number of factors and runs affordable, resolution needed, curvature expected (centre points), hard-to-change factors (split-plot).
6. **Replication / power:** how big an effect must be detected? ([[Sample Size Determination]])
7. **Blocking and randomization:** identify nuisance sources; randomize the run order.
8. **Logistics:** run sheets, materials, people, time, data recording (record all conditions, including surprises).
9. **Dry run / pilot runs** to check feasibility.
10. **Analysis plan:** model, significance level, how to choose settings; plan **confirmation runs**.

**Most DOE failures are planning failures:** ranges too narrow, a noisy measurement system, factors changed incorrectly, or no randomization.

## Relationships

- **is part of**: [[DOE Fundamentals & Planning]]
- **uses**: [[Measurement System Analysis (MSA)]], [[Sample Size Determination]]
- **is related to**: [[Analyzing a Designed Experiment (Step by Step)]], [[Design of Experiments (DOE)]]
