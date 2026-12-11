---
id: signal_to_noise_ratio
type: Metric
domain: "Design for Six Sigma (DFSS)"
aliases: ["S/N ratio", "SN ratio", "signal to noise"]
tags: [lssbb/Metric, domain/dfss, phase/improve]
---
# Signal-to-Noise (S/N) Ratio

> Taguchi's performance statistics, measured in decibels, that combine the mean and the variability of a response into a single robustness measure to be maximized. There are nominal-the-best, smaller-the-better and larger-the-better forms, plus dynamic S/N ratios.

```formula
Nominal-the-best (type I):   S/N = 10 log₁₀( ȳ² / s² )
Smaller-the-better:          S/N = −10 log₁₀( (1/n) Σ yᵢ² )
Larger-the-better:           S/N = −10 log₁₀( (1/n) Σ 1/yᵢ² )
```
In every case, **larger S/N means better** (more robust). Compute S/N for each inner-array run across the outer-array noise conditions, then analyze S/N as the response.

**Critique:** the S/N ratio can confound location and dispersion effects, and depends on the model assumptions. Many statisticians recommend analyzing the mean and log(s) separately. The *purpose*, finding settings that minimize variation, is sound.

<!-- ======================================================= TOLERANCE DESIGN -->

## Relationships

- **is part of**: [[Robust Design & Taguchi Methods]]
- **was developed / popularized by**: [[Genichi Taguchi]]
- **is related to**: [[Parameter Design (Robust Parameter Design)]], [[Taguchi Loss Function]], [[Taguchi Orthogonal Arrays]]
- **is used in**: [[Improve Phase]]
- **is used by**: [[Parameter Design (Robust Parameter Design)]], [[Robust Design]], [[Taguchi Orthogonal Arrays]]
