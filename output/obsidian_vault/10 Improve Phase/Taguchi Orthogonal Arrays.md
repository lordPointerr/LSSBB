---
id: taguchi_orthogonal_arrays
type: Methodology
domain: "Improve Phase"
aliases: ["Orthogonal arrays", "L8 array", "L9 array", "L18", "inner and outer array", "Taguchi design"]
tags: [lssbb/Methodology, domain/improve]
bok: "ASQ CSSBB IX.C"
---
# Taguchi Orthogonal Arrays

> Genichi Taguchi's catalogue of standard orthogonal designs (L4, L8, L9, L12, L16, L18, L27…) used with an inner array of control factors crossed with an outer array of noise factors. Results are analyzed with signal-to-noise ratios to find robust settings.

| Array | Runs | Factors × levels |
|---|---|---|
| L4 | 4 | 3 × 2 |
| L8 | 8 | 7 × 2 |
| L9 | 9 | 4 × 3 |
| L12 | 12 | 11 × 2 (Plackett-Burman type) |
| L16 | 16 | 15 × 2 |
| L18 | 18 | 1 × 2 + 7 × 3 |
| L27 | 27 | 13 × 3 |

**Crossed arrays:** each inner-array run (control settings) is repeated under each outer-array condition (noise settings), for example an L8 inner × L4 outer = 32 runs. The S/N ratio of each inner run measures its robustness to noise.

**Critique and modern view:** many arrays are saturated Resolution III designs (interactions confounded). Statisticians prefer modelling the mean and variance separately, or combined-array designs with control × noise interactions. Taguchi's **robust design philosophy** is still widely valued ([[Robust Design]]).

## Relationships

- **is part of**: [[Experimental Designs]]
- **was developed / popularized by**: [[Genichi Taguchi]]
- **uses**: [[Signal-to-Noise (S-N) Ratio]]
- **is related to**: [[Fractional Factorial Design (2ᵏ⁻ᵖ)]], [[Parameter Design (Robust Parameter Design)]], [[Robust Design]], [[Signal-to-Noise (S-N) Ratio]]
- **is used by**: [[Parameter Design (Robust Parameter Design)]], [[Robust Design]]
