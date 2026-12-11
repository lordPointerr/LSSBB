---
id: fishers_exact_test
type: Statistical Test
domain: "Analyze Phase"
aliases: ["Fisher exact test", "exact test 2x2"]
tags: [lssbb/StatisticalTest, domain/analyze, phase/analyze]
---
# Fisher's Exact Test

> An exact test of association in a 2×2 contingency table based on the hypergeometric distribution. It is the right choice when expected cell counts are small (below about 5), where the χ² approximation fails.

**Example:** a new sealing method had 1 leaker in 12 trials, versus 6 leakers in 12 for the old method.
- Fisher's exact two-sided p = **0.069**, so not significant at 0.05, despite 8% vs 50% leakers.
- With such small samples, more trials are needed. Power is low.
- The χ² test would be unreliable here (expected counts < 5).

Fisher devised the test with the famous [[The Lady Tasting Tea (Fisher's Experiment)|lady tasting tea]] experiment in mind.

<!-- ================================================================= ANOVA -->

## Relationships

- **is part of**: [[Goodness-of-Fit, Normality & Contingency Tables]]
- **was developed / popularized by**: [[Sir Ronald A. Fisher]]
- **is an alternative to**: [[Chi-Square Test of Independence]], [[Two-Proportion Test]]
- **uses**: [[Hypergeometric Distribution]]
- **is related to**: [[The Lady Tasting Tea (Fisher's Experiment)]]
- **is used in**: [[Analyze Phase]]
- **is illustrated by**: [[The Lady Tasting Tea (Fisher's Experiment)]]
