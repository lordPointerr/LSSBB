---
id: kurtosis
type: Metric
domain: "Statistics & Probability"
aliases: ["Excess kurtosis", "tailedness", "leptokurtic", "platykurtic"]
tags: [lssbb/Metric, domain/statistics, phase/measure]
---
# Kurtosis

> A measure of the tailedness of a distribution relative to the normal. Excess kurtosis > 0 means heavy tails and more extreme values (leptokurtic); < 0 means light tails (platykurtic, such as the uniform distribution at −1.2).

- **Normal:** kurtosis 3, excess 0. **Uniform:** excess −1.2. **Laplace:** excess +3. **t with 5 df:** excess +6.
- **Process meaning:** heavy tails (positive excess) mean more extreme values than a normal model predicts, so PPM beyond specifications is underestimated. Light tails, a flat top and negative excess may indicate a mixture of shifted processes, or data that were sorted or truncated.

## Relationships

- **is part of**: [[Descriptive Statistics]]
- **is related to**: [[Normality Tests]], [[Skewness]]
- **is used in**: [[Measure Phase]]
