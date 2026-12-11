---
id: reliability_block_diagram
type: Tool
domain: "Design for Six Sigma (DFSS)"
aliases: ["RBD", "series parallel reliability", "redundancy calculation"]
tags: [lssbb/Tool, domain/dfss, phase/measure, phase/improve]
---
# Reliability Block Diagram (RBD)

> A diagram representing how component reliabilities combine into system reliability through series (all must work), parallel (redundant) and k-out-of-n arrangements, used to calculate system reliability and identify weak links.

```formula
Series:    R_sys = R₁ × R₂ × … × Rₙ
Parallel:  R_sys = 1 − (1 − R₁)(1 − R₂)…(1 − Rₙ)
```
**Example:** a pump (R = 0.95) in series with a controller (R = 0.99) and a power supply (R = 0.98) gives R_sys = 0.95 × 0.99 × 0.98 = **0.922**. Adding a redundant parallel pump makes the pump block 1 − 0.05² = 0.9975, so R_sys = 0.9975 × 0.99 × 0.98 = **0.968**. The weakest series link, the pump, was the best place for redundancy.

## Relationships

- **is part of**: [[Reliability Engineering Basics]]
- **uses**: [[Multiplication Rule & Independence]]
- **is related to**: [[Design for Reliability (DfR)]], [[Fault Tree Analysis (FTA)]], [[Multiplication Rule & Independence]]
- **is used in**: [[Improve Phase]], [[Measure Phase]]
