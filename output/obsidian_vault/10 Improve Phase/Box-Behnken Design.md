---
id: box_behnken_design
type: Methodology
domain: "Improve Phase"
aliases: ["BBD", "Box Behnken"]
tags: [lssbb/Methodology, domain/improve]
---
# Box-Behnken Design

> A three-level response-surface design that places runs at the midpoints of the edges of the design space plus centre points, with no corner points. It fits quadratic models with fewer runs than a CCD for 3–4 factors and avoids extreme factor combinations.

- **k = 3:** 12 edge-midpoint runs + 3 centre points = **15 runs**. **k = 4:** 24 + 3 = 27 runs.
- **Advantages:** only 3 levels per factor; avoids running all factors at extremes simultaneously, which matters when corners are unsafe or impossible.
- **Disadvantages:** not sequential (it cannot reuse an existing factorial); poorer prediction at the corners.

Published by Box and Behnken (1960).

## Relationships

- **is part of**: [[Experimental Designs]]
- **is a type of**: [[Response Surface Methodology (RSM)]]
- **was developed / popularized by**: [[George E. P. Box]]
- **is used by**: [[Response Surface Methodology (RSM)]]
- **is an alternative to**: [[Central Composite Design (CCD)]]
