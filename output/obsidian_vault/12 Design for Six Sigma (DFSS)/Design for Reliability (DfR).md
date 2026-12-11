---
id: design_for_reliability
type: Methodology
domain: "Design for Six Sigma (DFSS)"
aliases: ["DfR", "reliability by design", "design for reliability"]
tags: [lssbb/Methodology, domain/dfss]
---
# Design for Reliability (DfR)

> Building reliability into a design through reliability requirements and allocation, derating, redundancy, physics-of-failure analysis, DFMEA and FTA, robust design, and reliability testing (ALT, HALT) and growth, instead of discovering reliability problems in the field.

### Key practices
- Quantitative **reliability targets** (for example B10 life ≥ 100,000 km), allocated to subsystems.
- **Derating:** operate components well below their rated stress (for example capacitors at ≤ 50% of rated voltage).
- **Redundancy** for critical functions ([[Reliability Block Diagram (RBD)]]).
- **Physics of failure:** understand the mechanisms (fatigue, corrosion, electromigration) and design margins against them.
- DFMEA / FTA to find weak points. Design reviews focused on reliability.
- **Testing:** ALT for life prediction, HALT to find weaknesses fast, reliability growth (test-analyze-fix).
- Field data feedback (warranty Weibull analysis).

## Relationships

- **is part of**: [[Design for X (DFX)]]
- **is a type of**: [[Design for X (DFX) (dfx)]]
- **uses**: [[Accelerated Life Testing (ALT) & HALT]], [[Design FMEA (DFMEA)]], [[Fault Tree Analysis (FTA)]], [[Weibull Analysis (Life Data Analysis)]]
- **is related to**: [[Accelerated Life Testing (ALT) & HALT]], [[Reliability Block Diagram (RBD)]], [[Reliability]], [[Robust Design]]
