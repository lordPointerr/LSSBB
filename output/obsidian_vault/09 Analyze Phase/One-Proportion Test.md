---
id: one_proportion_test
type: Statistical Test
domain: "Analyze Phase"
aliases: ["1-proportion test", "binomial test", "exact binomial test"]
tags: [lssbb/StatisticalTest, domain/analyze, phase/analyze, phase/improve]
bok: "ASQ CSSBB VI.B.4 · IASSC 3.5"
---
# One-Proportion Test

> Tests whether a population proportion (for example the defect rate) equals a specified value, using the exact binomial distribution or, for large samples, the normal approximation Z = (p̂ − p₀)/√(p₀(1 − p₀)/n).

```formula
Exact: p-value from Binomial(n, p₀)       Approx.: Z = (p̂ − p₀) / √(p₀(1 − p₀)/n)
```
**Example:** a supplier claims ≤ 2% defective. Incoming inspection finds 14 defectives in 400 (3.5%). H₀: p ≤ 0.02 vs H₁: p > 0.02.
- **Exact binomial:** P(X ≥ 14 | n = 400, p = 0.02) = **0.033**, so reject at α = 0.05.
- The normal approximation gives Z = 2.14 and p = 0.016. It is noticeably different, because np₀ = 8 is small. **Prefer the exact test** when np₀ or n(1 − p₀) is below about 10.
- 95% Wilson CI for p: 2.1% to 5.8%.

## Relationships

- **is part of**: [[Tests for Proportions & Counts]]
- **uses**: [[Binomial Distribution]]
- **requires (prerequisite)**: [[Binomial Distribution]], [[Hypothesis Testing]]
- **is used in**: [[Analyze Phase]], [[Improve Phase]]
- **is related to**: [[Binomial Distribution]]
