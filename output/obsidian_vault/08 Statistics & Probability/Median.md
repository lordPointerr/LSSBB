---
id: median
type: Metric
domain: "Statistics & Probability"
aliases: ["50th percentile", "Q2", "middle value"]
tags: [lssbb/Metric, domain/statistics, phase/measure]
---
# Median

> The middle value of ordered data (the 50th percentile). It is robust to outliers and skew, which makes it the preferred centre for skewed data such as cycle times, waiting times and incomes.

**Computing it:** sort the data. If n is odd, the median is the middle value. If n is even, it is the average of the two middle values.

**Example:** 4.1, 5.0, 5.3, 6.2, 21.0 gives a median of **5.3**.

**Mean vs median as a skew indicator:** right-skewed data (long upper tail) have mean > median. Left-skewed data have mean < median.

**Used in:** [[Run Chart|run charts]] (centre line), [[Box Plot (Box-and-Whisker)|box plots]], nonparametric tests ([[Mood's Median Test]], [[Wilcoxon Signed-Rank Test]]), and service-level reporting ("median wait 12 minutes").

## Relationships

- **is part of**: [[Descriptive Statistics]]
- **is related to**: [[Mood's Median Test]], [[Quartiles, Percentiles & Interquartile Range]], [[Run Chart]], [[Skewness]]
- **is used in**: [[Measure Phase]]
- **contrasts with**: [[Mean (Arithmetic Average)]]
- **is used by**: [[Mood's Median Test]], [[Run Chart]]
- **is a prerequisite for**: [[Nonparametric Tests (Overview)]]
