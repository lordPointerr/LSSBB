---
id: first_pass_yield
type: Metric
domain: "Measure Phase"
aliases: ["FPY", "first time yield", "first time right", "FTY", "throughput yield"]
tags: [lssbb/Metric, domain/measure, phase/measure, phase/control]
bok: "IASSC 1.2"
---
# First Pass Yield (FPY)

> The fraction of units that pass a process step correctly the first time, without rework, repair or scrap. Unlike final yield, it exposes the hidden factory of rework.

```formula
FPY = Units passing first time (no rework, no scrap) ÷ Units entering the step
Final yield = Units eventually shipped ÷ Units started   (includes reworked units)
```
**Example:** 1,000 units enter a step. 880 pass first time, 100 are reworked and pass, 20 are scrapped. FPY = 88%. Final yield = 98%. The 10-point gap is the [[Hidden Factory]].

## Relationships

- **is part of**: [[Defect, Yield & Sigma Metrics]]
- **contrasts with**: [[Rolled Throughput Yield (RTY)]]
- **is related to**: [[Defective]], [[Defects per Unit (DPU)]], [[Hidden Factory]], [[Internal Failure Costs]]
- **is used in**: [[Control Phase]], [[Measure Phase]]
- **is used by**: [[Rolled Throughput Yield (RTY)]]
- **is a prerequisite for**: [[Rolled Throughput Yield (RTY)]]
