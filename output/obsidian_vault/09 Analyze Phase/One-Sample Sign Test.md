---
id: one_sample_sign_test
type: Statistical Test
domain: "Analyze Phase"
aliases: ["Sign test"]
tags: [lssbb/StatisticalTest, domain/analyze, phase/analyze]
---
# One-Sample Sign Test

> The simplest nonparametric test of a median. It counts the observations above and below the hypothesized median and uses the binomial distribution with p = 0.5. It assumes only independence.

**Example:** the median response time target is ≤ 4 h. Of 15 tickets, 12 took more than 4 h. Under H₀ (median = 4 h), X ~ Binomial(15, 0.5), and P(X ≥ 12) = **0.018**, so reject: the median exceeds 4 h.

It is robust to any shape and to outliers, but uses only the direction of each value, so it has low power. Values equal to the median are dropped.

## Relationships

- **is part of**: [[Nonparametric Tests]]
- **is an alternative to**: [[One-Sample t-Test]], [[Wilcoxon Signed-Rank Test]]
- **uses**: [[Binomial Distribution]]
- **is used in**: [[Analyze Phase]]
