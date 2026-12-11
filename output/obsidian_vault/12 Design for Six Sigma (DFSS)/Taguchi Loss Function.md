---
id: taguchi_loss_function
type: Concept
domain: "Design for Six Sigma (DFSS)"
aliases: ["Quadratic loss function", "quality loss function", "loss to society"]
tags: [lssbb/Concept, domain/dfss]
bok: "ASQ CSSBB IX.C"
---
# Taguchi Loss Function

> Taguchi's quadratic model of the economic loss to society caused by deviation from target, L(y) = k(y − T)². Any deviation, even within specifications, causes loss, so quality means minimizing variation around the target, not just conforming to specifications ("goalpost" thinking).

```formula
Nominal-the-best:  L(y) = k (y − T)²,   k = A / Δ²   (A = loss at the functional limit T ± Δ)
Expected loss per unit:  E[L] = k [ σ² + (μ − T)² ]
Smaller-the-better: L = k y²        Larger-the-better: L = k / y²
```
### Goalpost vs loss-function thinking
- **Goalpost view:** every part inside the specification is equally good, and loss jumps from 0 to the full scrap cost at the limit.
- **Loss-function view:** loss grows continuously with the distance from target. A part just inside the limit is nearly as bad as one just outside.

**Consequences:** reducing variation around the target pays even when everything is already in specification. Cpm captures this ([[Cpm (Taguchi Capability Index)]]). The [[Sony Television Colour Density (Taguchi's Example)|Sony colour-density case]] is the classic real-world illustration.


> [!example] Computed worked example: Taguchi loss: why 'in spec' is not good enough

> Target T = 100, functional limits ±5. A unit at the limit costs the customer A = $20 (repair, complaint), so k = A/Δ² = 20/25 = **0.8**. Expected loss per unit E[L] = k[σ² + (μ − T)²], on 100,000 units a year:
>
> | Process | σ | % out of spec | Expected loss / unit | Annual loss |
> | :--- | ---: | ---: | ---: | ---: |
> | A: off-centre (μ 101, σ 2.0) | 2.00 | 2.41% | $4.00 | $400,000 |
> | B: uniform across spec (goalpost) | 2.89 | 0.00% | $6.67 | $666,667 |
> | C: centred & capable (μ 100, σ 1.2) | 1.20 | 0.00% | $1.15 | $115,200 |
>
> **Lessons:** process B ships **zero** out-of-spec units, yet causes more loss than A, because its output is spread evenly up to the limits. Process C, centred and with low variation, cuts the loss by about **3.5×** compared with A and **5.8×** compared with B. Reducing variation around the target keeps paying long after 100% conformance is reached.
>
> ![[taguchi_loss_example_47.svg]]


## Relationships

- **is part of**: [[Robust Design & Taguchi Methods]]
- **was developed / popularized by**: [[Genichi Taguchi]]
- **is related to**: [[Cpm (Taguchi Capability Index)]], [[Definitions of Quality]], [[Robust Design]], [[Signal-to-Noise (S-N) Ratio]], [[Sony Television Colour Density (Taguchi's Example)]], [[Tolerance Design (tolerance_design)]]
- **is a prerequisite for**: [[Cpm (Taguchi Capability Index)]]
- **is used by**: [[Tolerance Design (tolerance_design)]]
- **is illustrated by**: [[Sony Television Colour Density (Taguchi's Example)]]
