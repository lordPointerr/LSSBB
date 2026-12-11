---
id: criteria_selection_matrix
type: Tool
domain: "Improve Phase"
aliases: ["Solution selection matrix", "weighted decision matrix", "criteria matrix"]
tags: [lssbb/Tool, domain/improve, phase/improve]
---
# Weighted Criteria Selection Matrix

> A decision matrix in which candidate solutions are scored against weighted criteria (impact, cost, time, risk), and the weighted sums are used to rank them. It is quantitative and transparent, and builds team consensus.

### Example: reducing night-shift scrap (weights sum to 1.0; scores 1–5)
| Solution | Effectiveness 0.35 | Cost 0.20 | Speed 0.15 | Risk 0.15 | Sustainability 0.15 | Total |
|---|---|---|---|---|---|---|
| Poka-yoke fixture | 5 | 3 | 3 | 5 | 5 | **4.30** |
| Extra inspector | 3 | 2 | 5 | 4 | 2 | 3.10 |
| Retraining | 2 | 5 | 5 | 4 | 2 | 3.35 |
| Automated vision | 5 | 1 | 2 | 3 | 5 | 3.45 |

Check: 0.35×5 + 0.20×3 + 0.15×3 + 0.15×5 + 0.15×5 = 1.75 + 0.60 + 0.45 + 0.75 + 0.75 = 4.30.

**Sensitivity check:** if the ranking flips with small weight changes, the decision is fragile. Gather more data before deciding.

## Relationships

- **is part of**: [[Selecting Solutions]]
- **is a type of**: [[Prioritization Matrix]]
- **is related to**: [[Impact-Effort Matrix (PICK Chart)]], [[Prioritization Matrix]], [[Project Prioritization Matrix]], [[Pugh Concept Selection Matrix]]
- **is used in**: [[Improve Phase]]
- **is used by**: [[Solution Selection]]
