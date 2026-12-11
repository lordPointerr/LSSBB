---
id: tolerance_design
type: Methodology
domain: "Design for Six Sigma (DFSS)"
aliases: ["Tolerance allocation", "economic tolerancing", "setting tolerances"]
tags: [lssbb/Methodology, domain/dfss, phase/improve]
bok: "ASQ CSSBB IX.C"
---
# Tolerance Design

> Setting and allocating tolerances economically, as tight as function requires and no tighter, considering process capability, the cost of tighter tolerances and the loss to the customer. It includes Taguchi's economic tolerance formula and statistical tolerancing.

### Taguchi's economic tolerance
```formula
Δ = √(A / A₀) × Δ₀
Δ₀ = functional (customer) limit,  A₀ = loss when the product fails at Δ₀ in the customer's hands
A  = cost of correcting the item in the factory (adjust, rework, scrap)
```
**Example:** a power-supply output voltage causes customer failure at ±10 V from target (Δ₀), with a loss A₀ = $100 (repair, goodwill). Adjusting a unit in the factory costs A = $1. Then Δ = √(1/100) × 10 = **±1 V**. The factory should adjust any unit more than 1 V off target, because doing so costs less than the expected customer loss.

### Good practice
- Derive tolerances from **function** (and stack-up analysis), not from habit or "standard title-block tolerances".
- Check them against **process capability**. A tolerance the process cannot hold (Cpk < 1.33) needs a process or design change, not just inspection.
- Identify the few tolerances that drive the assembly variation (**sensitivity / contribution analysis**), and tighten only those.

## Relationships

- **is part of**: [[Tolerance Design]]
- **uses**: [[Process Capability]], [[Statistical Tolerancing]], [[Taguchi Loss Function]], [[Tolerance Stack-Up (Worst Case vs RSS)]]
- **is used in**: [[Improve Phase]]
- **is related to**: [[Confidence vs Prediction Intervals (Regression)]], [[Design for Manufacturability (DFM)]], [[Robust Design]], [[Specification Limits (USL, LSL, Target)]], [[Taguchi Loss Function]], [[Tolerance Stack-Up (Worst Case vs RSS)]], [[Waste of Overprocessing (Extra Processing)]]
- **is used by**: [[DMADOV]], [[DMADV]]
