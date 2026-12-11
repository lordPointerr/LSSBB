---
id: nelson_rules
type: Concept
domain: "Control Phase"
aliases: ["Nelson tests", "8 tests for special causes"]
tags: [lssbb/Concept, domain/control]
---
# Nelson Rules

> Lloyd Nelson's (1984) eight tests for special causes, used by many SPC software packages. They extend the Western Electric rules with tests for trends (6 points rising or falling), oscillation (14 alternating), stratification (15 in Zone C) and mixtures (8 beyond Zone C on either side).

| Test | Pattern | Suggests |
|---|---|---|
| 1 | 1 point beyond 3σ | Special cause |
| 2 | 9 points in a row on the same side of the centre line | Shift |
| 3 | 6 points in a row steadily increasing or decreasing | Trend (wear, drift) |
| 4 | 14 points in a row alternating up and down | Over-control, two alternating streams |
| 5 | 2 of 3 points beyond 2σ (same side) | Shift |
| 6 | 4 of 5 points beyond 1σ (same side) | Smaller shift |
| 7 | 15 points in a row within 1σ (either side) | Stratification: limits too wide (mixed streams in subgroups) |
| 8 | 8 points in a row beyond 1σ (either side) | Mixture of two distributions |

## Relationships

- **is part of**: [[SPC Fundamentals]]
- **detects**: [[Special Cause Variation]]
- **is related to**: [[Western Electric Rules]]
