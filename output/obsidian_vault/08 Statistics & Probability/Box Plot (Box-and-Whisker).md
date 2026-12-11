---
id: box_plot
type: Chart
domain: "Statistics & Probability"
aliases: ["Box and whisker plot", "boxplot", "Tukey box plot"]
tags: [lssbb/Chart, domain/statistics, phase/measure, phase/analyze]
bok: "ASQ CSSBB V.D.3"
---
# Box Plot (Box-and-Whisker)

> A compact graphic of the five-number summary: the box spans Q1–Q3 with a line at the median, whiskers extend to the most extreme points within 1.5 × IQR, and points beyond are plotted as potential outliers. It is excellent for comparing groups.

Introduced by John Tukey in exploratory data analysis (1970s).

**Strengths:** side-by-side comparison of many groups (by shift, machine, supplier), showing differences in centre, spread, skew and outliers at a glance. This is the natural graph before [[One-Way ANOVA|ANOVA]] or [[Kruskal-Wallis Test|Kruskal-Wallis]].

**Limitations:** it hides multimodality and sample size. Add the individual points ([[Dot Plot - Individual Value Plot]]) when n is small (< 20 per group).

## Relationships

- **is part of**: [[Graphical Methods]]
- **uses**: [[Quartiles, Percentiles & Interquartile Range]]
- **is related to**: [[Dot Plot - Individual Value Plot]], [[Histogram]], [[One-Way ANOVA]], [[Outliers]], [[Quartiles, Percentiles & Interquartile Range]], [[Stratification]]
- **is used in**: [[Analyze Phase]], [[Measure Phase]]
