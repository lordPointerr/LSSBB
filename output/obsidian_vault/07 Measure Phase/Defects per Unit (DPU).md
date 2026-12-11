---
id: dpu
type: Metric
domain: "Measure Phase"
aliases: ["DPU", "defects per unit", "Poisson yield"]
tags: [lssbb/Metric, domain/measure, phase/measure, phase/control]
bok: "IASSC 1.2"
---
# Defects per Unit (DPU)

> Average number of defects per unit produced, DPU = total defects ÷ total units. With Poisson-distributed defects, the probability of a defect-free unit is Y = e^(−DPU).

```formula
DPU = Total defects ÷ Total units
Y (probability of zero defects) = e^(−DPU)          (Poisson assumption)
```
**Example:** inspection of 500 assembled boards finds 125 defects, so DPU = 0.25 and Y = e^(−0.25) = **0.779**. Only about 78% of boards are expected to be completely defect-free, even though "only" 0.25 defects per board were found.

DPU is additive across steps, so total DPU = Σ DPU of each step, and RTY ≈ e^(−total DPU). Chart DPU over time with a [[u Chart (Defects per Unit)|u chart]].

## Relationships

- **is part of**: [[Defect, Yield & Sigma Metrics]]
- **measures**: [[Defect]]
- **is related to**: [[Defect]], [[Defects per Million Opportunities (DPMO)]], [[Defects per Opportunity (DPO)]], [[First Pass Yield (FPY)]], [[Poisson Distribution]], [[Poisson Rate Test (1- and 2-Sample)]], [[Rolled Throughput Yield (RTY)]], [[u Chart (Defects per Unit)]]
- **is used in**: [[Control Phase]], [[Measure Phase]]
- **is used by**: [[Rolled Throughput Yield (RTY)]], [[u Chart (Defects per Unit)]]
- **is a prerequisite for**: [[Rolled Throughput Yield (RTY)]]
