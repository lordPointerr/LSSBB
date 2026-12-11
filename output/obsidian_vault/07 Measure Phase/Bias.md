---
id: bias
type: Metric
domain: "Measure Phase"
aliases: ["Measurement bias", "systematic error", "offset"]
tags: [lssbb/Metric, domain/measure, phase/measure]
bok: "ASQ CSSBB V.C"
---
# Bias

> The difference between the observed average of repeated measurements of a part and its reference (true) value. It is a systematic error, assessed with a bias study and a one-sample t-test.

### Bias study
1. Obtain a reference part with a known value (measured in a metrology lab).
2. One appraiser measures it n ≥ 10 times (more is better), under normal conditions.
3. Compute bias = x̄ − reference. Test H₀: bias = 0 with t = bias ÷ (s ÷ √n), df = n − 1.
4. Judge practical size: %bias = |bias| ÷ process variation (6σ) or ÷ tolerance.

### Example
Reference = 6.000 mm. 15 measurements give x̄ = 6.012 mm and s = 0.008 mm.

- Bias = +0.012 mm, t = 0.012 ÷ (0.008/√15) = 5.81, p < 0.001: statistically significant.
- With a tolerance of 0.20 mm, %bias = 6%.
- Action: recalibrate or correct by −0.012 mm. Investigate the cause (worn anvil, zero setting).

## Relationships

- **is part of**: [[Measurement System Analysis]]
- **is a type of**: [[Accuracy vs Precision]]
- **is related to**: [[Accuracy vs Precision]], [[Calibration]], [[Hubble Space Telescope Mirror Flaw (1990)]], [[Linearity]], [[Measurement Stability (Drift)]], [[One-Sample t-Test]], [[Type 1 Gage Study (Cg, Cgk)]]
- **is used in**: [[Measure Phase]]
- **is used by**: [[Measurement System Analysis (MSA)]]
- **is illustrated by**: [[Hubble Space Telescope Mirror Flaw (1990)]]
