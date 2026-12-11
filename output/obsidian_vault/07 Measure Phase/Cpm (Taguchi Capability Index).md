---
id: cpm
type: Metric
domain: "Measure Phase"
aliases: ["Cpm", "Taguchi index", "Chan-Cheng-Spiring index"]
tags: [lssbb/Metric, domain/measure, phase/measure, phase/control]
---
# Cpm (Taguchi Capability Index)

> A capability index that penalizes deviation of the process mean from the target value T, Cpm = (USL − LSL) ÷ 6√(σ² + (μ − T)²). It is consistent with Taguchi's quadratic loss philosophy.

```formula
Cpm = (USL − LSL) / ( 6 √( σ² + (μ − T)² ) )  =  Cp / √( 1 + ((μ − T)/σ)² )
```
**Example:** Cp = 1.39 (σ = 0.012) with the mean 0.010 above target T = 25.000 gives Cpm = 1.39 ÷ √(1 + (0.010/0.012)²) = 1.39 ÷ 1.30 = **1.07**.

**Use it** when being on target matters (fit, appearance, performance), not just being inside the specifications. See the Sony example in [[Sony Television Colour Density (Taguchi's Example)]].

## Relationships

- **is part of**: [[Process Capability & Performance]]
- **measures**: [[Process Capability]]
- **is related to**: [[Cpk (Process Capability Index)]], [[Sony Television Colour Density (Taguchi's Example)]], [[Taguchi Loss Function]]
- **requires (prerequisite)**: [[Cpk (Process Capability Index)]], [[Taguchi Loss Function]]
- **is used in**: [[Control Phase]], [[Measure Phase]]
- **is used by**: [[Process Capability]]
- **is illustrated by**: [[Sony Television Colour Density (Taguchi's Example)]]
