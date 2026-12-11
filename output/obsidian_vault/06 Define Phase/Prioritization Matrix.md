---
id: prioritization_matrix
type: Tool
domain: "Define Phase"
aliases: ["Criteria matrix", "weighted decision matrix", "full analytical criteria method", "AHP"]
tags: [lssbb/Tool, domain/define, phase/define, phase/improve]
bok: "ASQ CSSBB IV.D"
---
# Prioritization Matrix

> A matrix that ranks options (projects, causes, solutions) against weighted criteria. Weights may come from consensus or from pairwise comparisons, as in the full analytical criteria method or AHP.

### Three approaches
1. **Full analytical criteria method:** compare the criteria pairwise to derive weights (similar to the Analytic Hierarchy Process), then compare the options pairwise under each criterion. Rigorous but slow.
2. **Consensus criteria method:** the team agrees weights (for example by distributing 100 points), then ranks or scores the options per criterion. The weighted sum gives the priority.
3. **Combination ID/matrix method:** combines an interrelationship digraph with a matrix to find drivers.

### Example (consensus method): choosing a solution for invoice errors
| Option | Effectiveness (0.4) | Cost (0.2) | Speed to implement (0.2) | Risk (0.2) | Score |
|---|---|---|---|---|---|
| PO-matching validation in ERP | 5 | 3 | 2 | 4 | 3.8 |
| Mistake-proofed order form | 4 | 5 | 5 | 5 | **4.6** |
| Extra review step | 2 | 3 | 5 | 4 | 3.2 |

The mistake-proofed form ranks first. Note that the "extra review" (inspection) option scores lowest, as expected.

## Relationships

- **is part of**: [[Management & Planning Tools (7 M&P)]]
- **is a type of**: [[Seven Management & Planning Tools]]
- **is related to**: [[Cause-and-Effect Matrix (XY Matrix)]], [[Multivoting]], [[Project Prioritization Matrix]], [[Pugh Concept Selection Matrix]], [[Weighted Criteria Selection Matrix]]
- **is used in**: [[Define Phase]], [[Improve Phase]]
- **has subtype**: [[Project Prioritization Matrix]], [[Pugh Concept Selection Matrix]], [[Weighted Criteria Selection Matrix]]
