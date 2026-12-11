---
id: central_composite_design
type: Methodology
domain: "Improve Phase"
aliases: ["CCD", "Box-Wilson design", "star points", "axial points", "face-centered CCD"]
tags: [lssbb/Methodology, domain/improve]
---
# Central Composite Design (CCD)

> The most common response-surface design. A two-level factorial (or fraction) is augmented with 2k axial (star) points at distance ±α and several centre points, so a full quadratic model can be fitted. It can be run sequentially after a factorial.

| Variant | α | Levels per factor | Notes |
|---|---|---|---|
| Circumscribed (CCC) | (2ᵏ)^¼ for rotatability (1.414 for k = 2; 1.682 for k = 3) | 5 | Axial points outside the factorial cube |
| Face-centred (CCF) | 1 | 3 | Stays within the factorial ranges |
| Inscribed (CCI) | Scaled inside | 5 | When the cube limits are true limits |

**Run count (k = 3):** 8 factorial + 6 axial + about 6 centre points = **20 runs**.

**Sequential advantage:** if a factorial with centre points shows curvature, just add the axial runs (as a new block) to complete the CCD.

## Relationships

- **is part of**: [[Experimental Designs]]
- **is a type of**: [[Response Surface Methodology (RSM)]]
- **is an alternative to**: [[Box-Behnken Design]]
- **is related to**: [[Centre Points]]
- **is used by**: [[Response Surface Methodology (RSM)]]
