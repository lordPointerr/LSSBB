---
id: z_bench
type: Metric
domain: "Measure Phase"
aliases: ["Z.bench", "benchmark Z", "Z.USL", "Z.LSL", "Z score capability"]
tags: [lssbb/Metric, domain/measure, phase/measure, phase/control]
---
# Z-Bench (Benchmark Z)

> A capability measure that converts the total probability of nonconformance (both tails) into a single equivalent one-sided Z value, Z_bench = Φ⁻¹(1 − P_total). It enables comparison with the sigma-level scale.

```formula
Z_USL = (USL − μ)/σ     Z_LSL = (μ − LSL)/σ
P_total = Φ(−Z_USL) + Φ(−Z_LSL)
Z_bench = Φ⁻¹(1 − P_total)
```
**Example:** Z_USL = 3.33 and Z_LSL = 5.00 give P_total = 0.000434 + 0.0000003 ≈ 0.000434, so Z_bench ≈ **3.33** (≈ 434 PPM).

Z_bench (within) ≈ "short-term Z". Z_bench (overall) ≈ "long-term Z". The difference estimates the real shift (compare with the conventional 1.5, see [[1.5 Sigma Shift]]).

## Relationships

- **is part of**: [[Process Capability & Performance]]
- **measures**: [[Process Capability]]
- **uses**: [[Standard Normal Distribution & Z-Scores]]
- **is used in**: [[Control Phase]], [[Measure Phase]]
- **is related to**: [[Cpk (Process Capability Index)]], [[Sigma Level (Process Sigma)]], [[Standard Normal Distribution & Z-Scores]]
- **is used by**: [[Process Capability]]
