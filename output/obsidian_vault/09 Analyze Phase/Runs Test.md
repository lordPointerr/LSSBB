---
id: runs_test
type: Statistical Test
domain: "Analyze Phase"
aliases: ["Wald-Wolfowitz runs test", "runs about the median", "test for randomness"]
tags: [lssbb/StatisticalTest, domain/analyze, phase/measure, phase/control]
---
# Runs Test

> A test of randomness for time-ordered data. It counts runs (consecutive points on the same side of the median) and checks for too few runs (clustering, shifts, trends) or too many (oscillation, mixtures).

```formula
Expected runs μ_r = 2n₁n₂/(n₁ + n₂) + 1        σ_r² = 2n₁n₂(2n₁n₂ − n₁ − n₂) / ((n₁ + n₂)²(n₁ + n₂ − 1))
Z = (r − μ_r)/σ_r     (n₁, n₂ = points above / below the median)
```
**Uses:** checking independence and randomness before applying tests that assume it, and as the statistical engine of [[Run Chart|run charts]] (clustering vs mixtures). See the computed run chart example.

## Relationships

- **is part of**: [[Nonparametric Tests]]
- **is related to**: [[Assumptions of Statistical Tests]], [[Control Chart]], [[Run Chart]]
- **is used in**: [[Control Phase]], [[Measure Phase]]
- **is used by**: [[Run Chart]]
