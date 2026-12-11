---
id: normality_tests
type: Statistical Test
domain: "Analyze Phase"
aliases: ["Normality test", "test for normality", "Kolmogorov-Smirnov", "Lilliefors", "Ryan-Joiner"]
tags: [lssbb/StatisticalTest, domain/analyze, phase/measure, phase/analyze]
bok: "IASSC 2.2"
---
# Normality Tests

> Tests of whether data plausibly come from a normal distribution: Anderson-Darling (sensitive in the tails), Shapiro-Wilk (powerful for small samples), Ryan-Joiner (correlation-based), Kolmogorov-Smirnov and Lilliefors. H₀ is normality, so a small p-value indicates non-normal data.

| Test | Notes |
|---|---|
| [[Anderson-Darling Test|Anderson-Darling]] | Default in many quality packages; weights the tails, which is important for capability |
| [[Shapiro-Wilk Test|Shapiro-Wilk]] | Very powerful, especially for n < 50 |
| Ryan-Joiner | Correlation of the data with normal scores; similar to Shapiro-Wilk |
| Kolmogorov-Smirnov / Lilliefors | Based on the maximum CDF distance; less powerful; Lilliefors corrects for estimated parameters |

### Interpreting them sensibly
- **Small samples:** tests have little power, so "p > 0.05" does not prove normality. Look at the plot.
- **Large samples:** tests flag trivial departures. Judge whether the departure matters for your purpose (means are robust; tail-based capability is not).
- Non-normality often has a process cause (mixtures, special causes, bounds). Investigate before transforming.

## Relationships

- **is part of**: [[Goodness-of-Fit, Normality & Contingency Tables]]
- **uses**: [[Normal Probability Plot]]
- **is related to**: [[Anderson-Darling Test]], [[Assumptions of Statistical Tests]], [[Capability for Non-Normal Data]], [[Chi-Square Goodness-of-Fit Test]], [[Kurtosis]], [[Normal Distribution]], [[Normal Probability Plot]], [[Shapiro-Wilk Test]]
- **is used in**: [[Analyze Phase]], [[Measure Phase]]
- **is used by**: [[Conducting a Capability Study]]
- **has subtype**: [[Anderson-Darling Test]], [[Shapiro-Wilk Test]]
