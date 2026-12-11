---
id: nonparametric_tests
type: Concept
domain: "Analyze Phase"
aliases: ["Distribution-free tests", "rank tests", "non-parametric statistics"]
tags: [lssbb/Concept, domain/analyze]
bok: "ASQ CSSBB VI.B.8 · IASSC 3.5"
---
# Nonparametric Tests (Overview)

> Distribution-free tests that use ranks or signs instead of raw values, and so make weaker assumptions about the population's shape. They test medians or distributions and are useful for skewed data, ordinal data, outliers and small samples.

| Parametric test | Nonparametric counterpart |
|---|---|
| 1-sample t | [[One-Sample Sign Test|Sign test]], [[Wilcoxon Signed-Rank Test|Wilcoxon signed-rank]] |
| Paired t | Wilcoxon signed-rank on the differences |
| 2-sample t | [[Mann-Whitney U Test|Mann-Whitney]], [[Mood's Median Test|Mood's median]] |
| One-way ANOVA | [[Kruskal-Wallis Test|Kruskal-Wallis]], Mood's median |
| Randomized block ANOVA | [[Friedman Test|Friedman]] |
| Pearson correlation | [[Spearman Rank Correlation|Spearman]] |
| F / Bartlett | [[Levene's Test (Brown-Forsythe)|Levene]] (robust) |

**Trade-offs:** if the data really are normal, nonparametric tests lose some power (the Mann-Whitney test is about 95% as efficient as t). For heavy-tailed or skewed data they can be **more** powerful. Many still assume similar distribution shapes across groups when interpreted as tests of medians.


> [!example] Computed worked example: Parametric vs nonparametric tests on skewed loan-processing times

> Loan processing times (days) from three branches, 18 applications each. Times are right-skewed (illustrative lognormal data, seed 404).
>
> | Branch | n | Median | Mean | Skewness |
> | :--- | ---: | ---: | ---: | ---: |
> | Branch A | 18 | 4.70 | 4.64 | 1.16 |
> | Branch B | 18 | 4.95 | 5.04 | −0.02 |
> | Branch C | 18 | 6.25 | 7.81 | 1.84 |
>
> | Question | Parametric test | Nonparametric test |
> | :--- | :--- | :--- |
> | Do the 3 branches differ? | One-way ANOVA: F = 4.79, p = 0.0124 | Kruskal-Wallis: H = 7.96, p = 0.0187<br>Mood's median: χ² = 9.33, p = 0.0094 |
> | Do A and C differ? | Welch t: t = −2.50, p = 0.0201 | Mann-Whitney: U = 75, p = 0.0062 |
>
> **Reading the results:** the rank-based tests use only the order of the observations, so the long right tails do not dominate them. When the parametric and nonparametric conclusions agree, you can be confident. When they disagree on skewed data, trust the nonparametric test (or transform the data). Report **medians** for skewed time data.
>
> ![[nonparametric_suite_35.svg]]


## Relationships

- **is part of**: [[Nonparametric Tests]]
- **is related to**: [[Assumptions of Statistical Tests]], [[Hypothesis Test Selection Roadmap]], [[Measurement Scales (NOIR)]], [[Spearman Rank Correlation]]
- **requires (prerequisite)**: [[Hypothesis Testing]], [[Median]]
- **is a prerequisite for**: [[Mann-Whitney U Test]]
