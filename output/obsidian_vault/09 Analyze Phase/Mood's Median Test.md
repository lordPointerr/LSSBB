---
id: moods_median_test
type: Statistical Test
domain: "Analyze Phase"
aliases: ["Mood's median", "median test"]
tags: [lssbb/StatisticalTest, domain/analyze, phase/analyze]
bok: "ASQ CSSBB VI.B.8 · IASSC 3.5"
---
# Mood's Median Test

> A nonparametric test of whether two or more groups have equal medians. It classifies each observation as above or below the overall median and applies a χ² test to the resulting contingency table. It is very robust to outliers but less powerful.

**When to use it:** data with extreme outliers, or very different distribution shapes, where Kruskal-Wallis might mislead. It is also simple to explain: "what fraction of each group is above the overall median?"

## Relationships

- **is part of**: [[Nonparametric Tests]]
- **uses**: [[Chi-Square Test of Independence]], [[Median]]
- **is used in**: [[Analyze Phase]]
- **is related to**: [[Median]]
- **is an alternative to**: [[Kruskal-Wallis Test]], [[Mann-Whitney U Test]]
