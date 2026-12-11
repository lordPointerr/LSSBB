---
id: pareto_priority_index
type: Metric
domain: "Enterprise-Wide Deployment & Leadership"
aliases: ["PPI"]
tags: [lssbb/Metric, domain/deployment, phase/define]
---
# Pareto Priority Index (PPI)

> A project ranking metric: PPI = (Savings × Probability of success) ÷ (Cost × Time to completion in years). Higher values indicate better projects; values above 1 are usually worth pursuing.

```formula
PPI = (Savings × P(success)) / (Cost × Time to completion [years])
```

### Example
| Project | Savings | P(success) | Cost | Time (yr) | PPI |
|---|---|---|---|---|---|
| A: reduce scrap on line 2 | $200,000 | 0.8 | $50,000 | 0.5 | (200,000 × 0.8) / (50,000 × 0.5) = **6.4** |
| B: redesign warranty process | $500,000 | 0.5 | $100,000 | 1.0 | (500,000 × 0.5) / (100,000 × 1.0) = **2.5** |
| C: automate data collection | $60,000 | 0.9 | $40,000 | 1.5 | (60,000 × 0.9) / (40,000 × 1.5) = **0.9** |

A ranks first and B second. C is below 1 and probably not worth doing as specified.

**Notes:** PPI ignores the time value of money ([[Net Present Value (NPV)|NPV]] is better for long projects). P(success) is a subjective estimate. It is useful for comparing projects of similar type.

## Relationships

- **is part of**: [[Project Identification & Selection]]
- **is related to**: [[Net Present Value (NPV)]], [[Project Prioritization Matrix]], [[Return on Investment (ROI)]]
- **is used in**: [[Define Phase]]
- **is used by**: [[Project Selection Criteria]]
