---
id: linearity
type: Metric
domain: "Measure Phase"
aliases: ["Gage linearity", "linearity and bias study"]
tags: [lssbb/Metric, domain/measure, phase/measure]
bok: "ASQ CSSBB V.C"
---
# Linearity

> The change in measurement bias across the operating range of a gage. It is assessed by measuring several reference parts spanning the range and regressing bias on reference value; a non-zero slope indicates a linearity problem.

### Study design (AIAG)
At least 5 reference parts covering the gage's operating range, each measured at least 10 times, in random order. Compute the bias for each measurement and regress bias on the reference value:

```formula
bias = a + b × reference
Linearity = |b| × (process variation)      %Linearity = |b| × 100
```
If the slope b is significantly different from 0 (t-test on the slope), the gage has a linearity problem: it reads differently at the low and high ends. Fix it by recalibrating across the range or by restricting use to a sub-range.


> [!example] Computed worked example: Gage linearity and bias study

> Five reference parts (2–10 mm, certified by the metrology lab) were each measured 12 times in random order. Bias = measurement − reference value (illustrative data, seed 55).
>
> | Reference (mm) | Mean bias | s | t | p (bias = 0) |
> | ---: | ---: | ---: | ---: | ---: |
> | 2.0 | 0.0214 | 0.0146 | 5.10 | 0.0003 |
> | 4.0 | 0.0096 | 0.0084 | 3.97 | 0.0022 |
> | 6.0 | 0.0064 | 0.0117 | 1.90 | 0.0844 |
> | 8.0 | −0.0047 | 0.0141 | −1.16 | 0.2707 |
> | 10.0 | −0.0185 | 0.0092 | −6.99 | < 0.0001 |
>
> **Regression of bias on reference:** bias = 0.0311 + (−0.00471) × reference; slope p-value < 0.0001; R² = 0.57.
>
> - The slope is significantly non-zero, so the gage has a **linearity problem**: it reads high on small parts and low on large ones.
> - Linearity = |slope| × process variation = 0.00471 × 0.9 = **0.0042 mm**; %Linearity = |slope| × 100 = **0.47%**.
> - Average bias across the range = 0.0029 mm. Bias is significant at the ends of the range, not in the middle.
> - **Action:** recalibrate at several points across the range (or apply a correction curve), then repeat the study.
>
> ![[linearity_bias_9.svg]]


## Relationships

- **is part of**: [[Measurement System Analysis]]
- **is a type of**: [[Accuracy vs Precision]]
- **uses**: [[Simple Linear Regression]]
- **is related to**: [[Bias]], [[Calibration]]
- **is used in**: [[Measure Phase]]
- **is used by**: [[Measurement System Analysis (MSA)]]
