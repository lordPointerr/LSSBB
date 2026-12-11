---
id: bathtub_curve
type: Concept
domain: "Design for Six Sigma (DFSS)"
aliases: ["Bathtub curve", "hazard curve", "life cycle failure pattern"]
tags: [lssbb/Concept, domain/dfss]
---
# Bathtub Curve

> The typical shape of the failure rate over a product population's life: a decreasing rate during infant mortality (early failures), a roughly constant rate during the useful life (random failures), and an increasing rate during wear-out.

| Region | Hazard | Weibull β | Typical causes | Countermeasures |
|---|---|---|---|---|
| Infant mortality | Decreasing | < 1 | Manufacturing defects, weak components, assembly errors | Process control, burn-in or screening (ESS), better supplier quality |
| Useful life | ≈ constant | ≈ 1 | Random overstress events | Design margins (derating), redundancy |
| Wear-out | Increasing | > 1 | Fatigue, corrosion, wear | Preventive replacement before wear-out, design for longer life |

Many real products, especially electronics and software, do not show all three regions clearly. Analyze field data with [[Weibull Analysis (Life Data Analysis)]] rather than assuming the shape.


> [!example] Computed worked example: The bathtub curve built from three failure modes

> The total hazard (blue) is the sum of three competing failure mechanisms, each with its own Weibull shape:
>
> ![[bathtub_figure_49.svg]]
>
> **Use it to choose countermeasures:** burn-in and better process control for early life; design margin and redundancy for random failures; preventive replacement before wear-out.


## Relationships

- **is part of**: [[Reliability Engineering Basics]]
- **uses**: [[Weibull Distribution]]
- **is related to**: [[Burn-In & Environmental Stress Screening]], [[Exponential Distribution]], [[Failure Rate (Hazard Rate)]], [[Planned (Preventive & Predictive) Maintenance]], [[Reliability]], [[Weibull Analysis (Life Data Analysis)]], [[Weibull Distribution]]
