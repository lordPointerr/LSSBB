---
id: cause_effect_matrix
type: Tool
domain: "Analyze Phase"
aliases: ["C&E matrix", "XY matrix", "X-Y diagram", "cause and effect matrix"]
tags: [lssbb/Tool, domain/analyze, phase/measure, phase/analyze]
bok: "IASSC 2.1"
---
# Cause-and-Effect Matrix (XY Matrix)

> A prioritization matrix that rates how strongly each process input (X) relates to each customer-weighted output (Y). The weighted totals rank the inputs, so the team knows which Xs to analyze, measure or include in the FMEA first.

### How to build it
1. List the key outputs (Ys / CTQs) across the top and give each an importance weight (1–10).
2. List the process inputs (Xs) down the side, from the process map and fishbone.
3. Rate each X–Y relationship: 0 none, 1 weak, 3 moderate, 9 strong.
4. Score(X) = Σ (importance(Y) × rating(X,Y)). Sort descending (a Pareto of the Xs).

### Example: injection molding
| Input X | Dimension (10) | Flash (7) | Short shot (8) | Score |
|---|---|---|---|---|
| Melt temperature | 9 | 3 | 9 | 90 + 21 + 72 = **183** |
| Hold pressure | 9 | 9 | 3 | 90 + 63 + 24 = **177** |
| Mold temperature | 3 | 1 | 3 | 30 + 7 + 24 = 61 |
| Resin moisture | 1 | 0 | 3 | 10 + 0 + 24 = 34 |
| Operator | 1 | 0 | 0 | 10 |

Melt temperature and hold pressure go first into the FMEA, the data collection plan and the DOE.

## Relationships

- **is part of**: [[Root Cause Analysis]]
- **is a type of**: [[Matrix Diagram]]
- **uses**: [[Y = f(X) (Transfer Function)]]
- **feeds into**: [[Data Collection Plan]], [[Failure Mode and Effects Analysis (FMEA)]]
- **is related to**: [[Cause-and-Effect (Fishbone - Ishikawa) Diagram]], [[Failure Mode and Effects Analysis (FMEA)]], [[Matrix Diagram]], [[Prioritization Matrix]], [[Y = f(X) (Transfer Function)]]
- **is used in**: [[Analyze Phase]], [[Measure Phase]]
- **receives input from**: [[Cause-and-Effect (Fishbone - Ishikawa) Diagram]]
