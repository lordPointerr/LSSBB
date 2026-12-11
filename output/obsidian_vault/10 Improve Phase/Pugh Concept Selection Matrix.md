---
id: pugh_matrix
type: Tool
domain: "Improve Phase"
aliases: ["Pugh matrix", "concept selection", "datum method", "Pugh analysis"]
tags: [lssbb/Tool, domain/improve, phase/improve]
bok: "ASQ CSSBB IX"
---
# Pugh Concept Selection Matrix

> Stuart Pugh's method for comparing alternative concepts against a reference concept (the datum), criterion by criterion, as better (+), worse (−) or same (S). Totals are used to eliminate weak concepts and to combine the strengths of others into hybrids.

### Example: new order-entry concepts vs the current process (datum)
| Criterion | Datum (current) | A: web portal | B: EDI integration | C: smart form + validation |
|---|---|---|---|---|
| Error reduction | S | + | + | + |
| Implementation cost | S | − | − | + |
| Time to implement | S | − | − | + |
| Customer effort | S | + | + | S |
| IT dependency | S | − | − | S |
| Scalability | S | + | + | S |
| **Σ+ / Σ− / ΣS** | | 3 / 3 / 0 | 3 / 3 / 0 | **3 / 0 / 3** |

C is attractive (no negatives). The team might create a **hybrid**: C now, B later for large accounts.

**Method tips:** iterate. Remove weak concepts, combine the strengths of others, and re-run against a new datum (often the leading concept). Pugh is qualitative and fast, which makes it ideal early in design ([[Design for Six Sigma (DFSS)|DFSS]]) when numbers are uncertain.

## Relationships

- **is part of**: [[Selecting Solutions]]
- **is a type of**: [[Prioritization Matrix]]
- **is related to**: [[Design for Six Sigma (DFSS)]], [[Prioritization Matrix]], [[Quality Function Deployment (QFD) - House of Quality]], [[Weighted Criteria Selection Matrix]]
- **is used in**: [[Improve Phase]]
- **is used by**: [[DMADV]], [[Solution Selection]]
