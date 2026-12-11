---
id: johnson_transformation
type: Tool
domain: "Measure Phase"
aliases: ["Johnson system", "Johnson SB SL SU"]
tags: [lssbb/Tool, domain/measure, phase/measure, phase/analyze]
---
# Johnson Transformation

> A transformation based on Johnson's system of distributions (S_B bounded, S_L lognormal, S_U unbounded) that maps a wide variety of data shapes, including negative values, to the standard normal. It is used in software for non-normal capability analysis.

```formula
z = γ + δ · f( (x − ξ) / λ )
S_L: f(u) = ln(u)     S_B: f(u) = ln( u / (1 − u) )     S_U: f(u) = sinh⁻¹(u)
```
Software (for example Minitab) searches over the families and parameters and chooses the transformation whose output passes a normality test best (highest AD p-value).

**Pros:** very flexible, handles negative data and bounded data. **Cons:** hard to explain, and with small samples it can over-fit. Fitting a known distribution is often more transparent.

## Relationships

- **is part of**: [[Process Capability & Performance]]
- **is an alternative to**: [[Box-Cox Transformation]]
- **is related to**: [[Box-Cox Transformation]], [[Capability for Non-Normal Data]]
- **is used in**: [[Analyze Phase]], [[Measure Phase]]
- **is used by**: [[Capability for Non-Normal Data]]
