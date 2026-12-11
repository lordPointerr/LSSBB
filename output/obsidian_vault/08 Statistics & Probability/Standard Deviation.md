---
id: standard_deviation
type: Metric
domain: "Statistics & Probability"
aliases: ["SD", "s", "sigma", "σ", "standard deviation"]
tags: [lssbb/Metric, domain/statistics, phase/measure]
bok: "ASQ CSSBB V.D.2 · IASSC 2.2"
---
# Standard Deviation

> The square root of the variance. It measures typical distance from the mean in the original units, and is the fundamental unit of spread in Six Sigma (σ, "sigma").

```formula
s = √[ Σ (xᵢ − x̄)² / (n − 1) ]
```
- Same units as the data (minutes, mm).
- For roughly normal data, about 68% of values lie within ±1s, 95% within ±2s and 99.7% within ±3s ([[Empirical Rule (68-95-99.7)]]).
- In SPC and capability work, distinguish σ estimated **within subgroups** (short-term) from the **overall** sample s (long-term) ([[Within vs Overall Standard Deviation (Short- vs Long-Term)]]).


> [!example] Computed worked example: Descriptive statistics of call handle times, step by step

> Twelve call handle times (minutes), illustrative data:
>
> ```text
> 4.2  5.1  6.3  5.8  4.9  7.4  5.5  6.1  12.6  5.2  4.7  6.0
> ```
>
> **Step 1: the mean.** x̄ = Σx / n = 73.8 / 12 = **6.150** min. **Step 2: deviations and squared deviations:**
>
> | i | xᵢ | xᵢ − x̄ | (xᵢ − x̄)² |
> | ---: | ---: | ---: | ---: |
> | 1 | 4.2 | −1.950 | 3.802 |
> | 2 | 5.1 | −1.050 | 1.102 |
> | 3 | 6.3 | 0.150 | 0.023 |
> | 4 | 5.8 | −0.350 | 0.122 |
> | 5 | 4.9 | −1.250 | 1.562 |
> | 6 | 7.4 | 1.250 | 1.563 |
> | 7 | 5.5 | −0.650 | 0.422 |
> | 8 | 6.1 | −0.050 | 0.002 |
> | 9 | 12.6 | 6.450 | 41.602 |
> | 10 | 5.2 | −0.950 | 0.902 |
> | 11 | 4.7 | −1.450 | 2.102 |
> | 12 | 6.0 | −0.150 | 0.022 |
> | **Σ** | 73.8 | 0.000 | **53.230** |
>
> **Step 3: summary statistics:**
>
> | Statistic | Value |
> | :--- | ---: |
> | Mean x̄ | 6.150 |
> | Median | 5.650 |
> | Mode | none (all values distinct) |
> | Range (max − min) | 12.6 − 4.2 = 8.4 |
> | Variance s² = Σ(x − x̄)²/(n − 1) | 53.230/11 = 4.839 |
> | Standard deviation s | 2.200 |
> | Coefficient of variation | 35.8% |
> | Q1 / Q3 (linear interpolation) | 5.050 / 6.150 |
> | IQR | 1.100 |
> | Upper fence Q3 + 1.5·IQR | 7.800 |
> | Skewness (sample, bias-corrected) | 2.62 |
> | Excess kurtosis (sample) | 7.79 |
> | Standard error of the mean s/√n | 0.635 |
> | 95% CI for μ: x̄ ± t(0.975, 11)·SE | 6.15 ± 2.201 × 0.635 = [4.75, 7.55] |
>
> **Interpretation:** the 12.6-minute call lies above the upper fence (7.80), so it is a potential outlier. It pulls the mean (6.15) well above the median (5.65) and creates strong right skew. Without it, the mean is 5.56 and s is 0.89. **Investigate it before deleting it.** For example, was it an escalated complaint call? For skewed time data, report the median and percentiles alongside the mean.


## Relationships

- **is part of**: [[Descriptive Statistics]]
- **is related to**: [[Coefficient of Variation (CV)]], [[Empirical Rule (68-95-99.7)]], [[Mean (Arithmetic Average)]], [[Range]], [[Variance]], [[Variation]], [[Within vs Overall Standard Deviation (Short- vs Long-Term)]]
- **requires (prerequisite)**: [[Mean (Arithmetic Average)]], [[Variance]]
- **is used in**: [[Measure Phase]]
- **is a prerequisite for**: [[Coefficient of Variation (CV)]], [[Control Limits]], [[Correlation (Pearson r)]], [[Measurement System Analysis (MSA)]], [[Normal Distribution]], [[Standard Error (SE)]], [[Within vs Overall Standard Deviation (Short- vs Long-Term)]]
- **is used by**: [[Coefficient of Variation (CV)]]
