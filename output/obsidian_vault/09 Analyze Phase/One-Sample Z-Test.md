---
id: one_sample_z_test
type: Statistical Test
domain: "Analyze Phase"
aliases: ["Z test", "1-sample Z"]
tags: [lssbb/StatisticalTest, domain/analyze, phase/analyze]
bok: "ASQ CSSBB VI.B.4"
---
# One-Sample Z-Test

> Tests whether a population mean equals a hypothesized value when the population standard deviation σ is known (for example from extensive history), using Z = (x̄ − μ₀)/(σ/√n).

```formula
Z = (x̄ − μ₀) / (σ / √n)
```
**Example:** a filler has a long-established σ = 1.5 g. A sample of n = 25 gives x̄ = 501.2 g. Test H₀: μ = 502 g.
- Z = (501.2 − 502)/(1.5/5) = −2.67.
- Two-sided p = **0.0077**, so reject: the filler is running low and should be re-centred.

**When to use it:** rarely in practice, since σ is seldom truly known. Use the t-test unless σ comes from a large, stable history. It is also used for proportions with large samples.

## Relationships

- **is part of**: [[Tests for Means]]
- **uses**: [[Standard Normal Distribution & Z-Scores]]
- **is an alternative to**: [[One-Sample t-Test]]
- **is used in**: [[Analyze Phase]]
- **is related to**: [[Standard Normal Distribution & Z-Scores]]
