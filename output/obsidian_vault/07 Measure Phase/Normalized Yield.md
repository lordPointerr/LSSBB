---
id: normalized_yield
type: Metric
domain: "Measure Phase"
aliases: ["Normalized yield", "geometric mean yield"]
tags: [lssbb/Metric, domain/measure, phase/measure, phase/control]
---
# Normalized Yield

> The average first-pass yield per step that would produce the observed rolled throughput yield, Y_norm = RTY^(1/n). It is used to compare processes with different numbers of steps.

```formula
Y_norm = RTY^(1/n)
```
**Example:** RTY = 0.755 over n = 4 steps gives Y_norm = 0.755^0.25 = **0.932**. The equivalent DPU per step is −ln(0.932) ≈ 0.070, about 3.0σ using Z = Φ⁻¹(Y_norm) + 1.5 = 1.49 + 1.5. This lets a 4-step process be compared fairly with a 12-step process.

## Relationships

- **is part of**: [[Defect, Yield & Sigma Metrics]]
- **uses**: [[Rolled Throughput Yield (RTY)]]
- **is used in**: [[Control Phase]], [[Measure Phase]]
- **is related to**: [[Rolled Throughput Yield (RTY)]]
