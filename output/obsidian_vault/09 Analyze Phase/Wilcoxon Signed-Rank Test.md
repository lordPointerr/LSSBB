---
id: wilcoxon_signed_rank_test
type: Statistical Test
domain: "Analyze Phase"
aliases: ["1-sample Wilcoxon", "Wilcoxon signed rank", "paired Wilcoxon"]
tags: [lssbb/StatisticalTest, domain/analyze, phase/analyze]
---
# Wilcoxon Signed-Rank Test

> A nonparametric test of whether the median of a symmetric distribution (or of paired differences) equals a hypothesized value. It ranks the absolute deviations and sums the ranks of the positive ones, which uses both sign and magnitude.

**Example (paired differences, new − old cycle time savings in minutes):** 1.8, −0.4, 2.6, 1.1, 0.9, 3.2, −0.7, 1.5, 2.2, 0.6.
- Wilcoxon statistic = 4 (the sum of the ranks of the negative differences).
- Exact two-sided p = **0.014**, so there is a significant improvement.
- The paired t-test gives p = 0.010 on the same data.

It assumes the differences are symmetric around their median. It is more powerful than the sign test.

## Relationships

- **is part of**: [[Nonparametric Tests]]
- **is used in**: [[Analyze Phase]]
- **is an alternative to**: [[One-Sample Sign Test]], [[One-Sample t-Test]], [[Paired t-Test]]
