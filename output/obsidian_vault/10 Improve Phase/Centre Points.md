---
id: center_points
type: Concept
domain: "Improve Phase"
aliases: ["Center points", "centre runs", "curvature test"]
tags: [lssbb/Concept, domain/improve]
bok: "IASSC 4.4"
---
# Centre Points

> Runs at the midpoint (coded 0) of all numeric factors, added to two-level designs to test for curvature (whether the response at the centre differs from the average of the corners) and to estimate pure error without replicating every corner.

```formula
Curvature = ȳ_factorial − ȳ_center ;   SS_curvature = n_F·n_C·(ȳ_F − ȳ_C)² / (n_F + n_C)
```
- **No significant curvature:** the linear (first-order plus interaction) model is adequate in this region.
- **Significant curvature:** the optimum may lie inside the region. Add axial points to build a [[Central Composite Design (CCD)]].

**Practical tips:** 3–5 centre points spread through the run order also monitor drift during the experiment. They cannot be run for categorical factors (instead run centres at each category level).

## Relationships

- **is part of**: [[DOE Fundamentals & Planning]]
- **is related to**: [[Central Composite Design (CCD)]], [[Full Factorial Design (2ᵏ)]], [[Replication]], [[Response Surface Methodology (RSM)]]
- **is used by**: [[Full Factorial Design (2ᵏ)]]
