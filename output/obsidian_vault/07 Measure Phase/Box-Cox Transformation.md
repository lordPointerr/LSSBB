---
id: box_cox_transformation
type: Tool
domain: "Measure Phase"
aliases: ["Box Cox", "power transformation", "lambda transformation"]
tags: [lssbb/Tool, domain/measure, phase/measure, phase/analyze]
---
# Box-Cox Transformation

> A family of power transformations of positive data, y(λ) = (y^λ − 1)/λ (or ln y when λ = 0), with λ chosen by maximum likelihood to make the data as close to normal (and of constant variance) as possible. It is used in capability analysis and regression.

```formula
y(λ) = (y^λ − 1) / λ   for λ ≠ 0;      y(0) = ln(y)        (requires y > 0)
```
| λ | Transformation |
|---|---|
| 2 | Square |
| 1 | None |
| 0.5 | Square root |
| 0 | Natural log |
| −0.5 | Reciprocal square root |
| −1 | Reciprocal |

**Practice:** estimate λ, round it to a convenient value within its confidence interval (for example 0 or 0.5), transform the **data and the specification limits**, check normality on the transformed scale, then compute the capability. Results are reported in the original units through the PPM. Box & Cox published it in 1964.


> [!example] Computed worked example: Non-normal capability: Box-Cox transformation of skewed cycle times

> Cycle times of 120 orders (minutes), with a customer upper limit of **30 min** (one-sided). The data are right-skewed (illustrative lognormal data, seed 1964).
>
> | Step | Result |
> | :--- | :--- |
> | Anderson-Darling on raw data | A² = 2.427, p < 0.0001: **not normal** |
> | Box-Cox λ (maximum likelihood) | λ̂ = 0.058, 95% CI [−0.264, 0.377] |
> | λ used (rounded within the CI) | 0 → natural log |
> | Anderson-Darling on transformed data | A² = 0.329, p = 0.5122: consistent with normal |
> | Transformed USL | ln(30) = 3.4012 |
> | Ppk on the transformed scale (correct) | **0.66**, expected PPM above USL ≈ **23,269** |
> | Ppk assuming normality (wrong) | 0.87, 'expected' PPM ≈ 4,349 |
> | Observed beyond USL in the sample | 2 of 120 |
>
> **Why it matters:** the normal model mis-describes the long right tail. Here it predicts the wrong number of late orders. Transforming both the data **and the specification limit** (or fitting a lognormal distribution) gives a credible tail estimate. Report the results in the original units (minutes, PPM).
>
> ![[box_cox_example_13.svg]]


## Relationships

- **is part of**: [[Process Capability & Performance]]
- **was developed / popularized by**: [[George E. P. Box]]
- **is related to**: [[Capability for Non-Normal Data]], [[Data Transformation]], [[Johnson Transformation]], [[Lognormal Distribution]]
- **is used in**: [[Analyze Phase]], [[Measure Phase]]
- **is used by**: [[Capability for Non-Normal Data]], [[Data Transformation]]
- **is an alternative to**: [[Johnson Transformation]]
