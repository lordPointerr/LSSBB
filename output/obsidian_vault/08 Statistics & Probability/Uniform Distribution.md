---
id: uniform_distribution
type: Distribution
domain: "Statistics & Probability"
aliases: ["Rectangular distribution", "uniform"]
tags: [lssbb/Distribution, domain/statistics]
---
# Uniform Distribution

> A distribution in which all values in an interval [a, b] are equally likely, with mean (a + b)/2 and standard deviation (b − a)/√12. It models rounding and resolution error and appears in simulation and the famous Sony example.

```formula
f(x) = 1/(b − a) for a ≤ x ≤ b      μ = (a + b)/2      σ = (b − a)/√12
```
- **Rounding error:** a gage with resolution Δ has an error uniform on ±Δ/2, so σ = Δ/√12 ([[Measurement Uncertainty]]).
- **Simulation:** a uniform random number U on [0, 1] can be transformed into any distribution (the inverse-CDF method) in [[Monte Carlo Simulation|Monte Carlo]] work.
- **Quality lesson:** a process whose output is spread uniformly across the whole tolerance (every part "in spec") can be worse for customers than a normal distribution tightly centred on target with a few parts out of spec. See Taguchi and [[Sony Television Colour Density (Taguchi's Example)|the Sony TV case]].

## Relationships

- **is part of**: [[Probability Distributions]]
- **is related to**: [[Measurement Uncertainty]], [[Monte Carlo Simulation]], [[Sony Television Colour Density (Taguchi's Example)]]
- **is used by**: [[Monte Carlo Simulation]]
- **is illustrated by**: [[Sony Television Colour Density (Taguchi's Example)]]
