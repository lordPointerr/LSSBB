---
id: project_prioritization_matrix
type: Tool
domain: "Enterprise-Wide Deployment & Leadership"
aliases: ["Project selection matrix", "project scoring matrix"]
tags: [lssbb/Tool, domain/deployment, phase/define]
---
# Project Prioritization Matrix

> A weighted scoring matrix that rates candidate projects against agreed criteria (impact, alignment, effort, risk, time) to produce a ranked list for the project pipeline.

### How to build it
1. Agree the criteria and their weights with the steering committee (weights summing to 100% or 10).
2. Score each project on each criterion (for example 1/3/9, or 1–5). For "cost" or "risk", score so that **higher = better** (low effort scores high).
3. Weighted score = Σ(weight × score). Rank the projects.
4. Sanity-check the result, balance the portfolio, then decide.

### Example
| Criterion (weight) | A: invoice errors | B: press changeover | C: new ERP module |
|---|---|---|---|
| Strategic alignment (0.30) | 9 | 3 | 9 |
| Financial benefit (0.25) | 3 | 9 | 9 |
| Customer impact (0.20) | 9 | 3 | 3 |
| Ease / low effort (0.15) | 3 | 9 | 1 |
| Time to benefit (0.10) | 9 | 9 | 1 |
| **Weighted total** | **6.6** | **6.0** | **5.8** |

A ranks first (2.7 + 0.75 + 1.8 + 0.45 + 0.9 = 6.6). C's high benefit is offset by its effort and time; it is also more of an IT implementation than a DMAIC project.

## Relationships

- **is part of**: [[Project Identification & Selection]]
- **is a type of**: [[Prioritization Matrix]]
- **is related to**: [[Pareto Priority Index (PPI)]], [[Prioritization Matrix]], [[Project Pipeline (Portfolio)]], [[Weighted Criteria Selection Matrix]]
- **is used in**: [[Define Phase]]
- **is used by**: [[Project Selection Criteria]]
