---
id: measurement_stability
type: Metric
domain: "Measure Phase"
aliases: ["Stability", "gage drift", "gage stability"]
tags: [lssbb/Metric, domain/measure, phase/measure]
---
# Measurement Stability (Drift)

> The change in a measurement system's bias over time. It is assessed by periodically measuring a master (reference) part and plotting the results on a control chart; an in-control chart indicates a stable measurement system.

**Study:** measure the same master part (for example 3–5 readings) at regular intervals (each shift or day) for 20+ periods. Plot an [[X̄-R Chart (Average and Range Chart)|X̄-R chart]] (or I-MR).

- Points beyond the limits or trends mean drift (wear, temperature, contamination). Find the cause and set the calibration interval accordingly.
- The R chart also monitors repeatability over time.

Often combined with the [[Control Plan]] as a daily "gage check".

## Relationships

- **is part of**: [[Measurement System Analysis]]
- **uses**: [[Control Chart]], [[X̄-R Chart (Average and Range Chart)]]
- **is related to**: [[Bias]], [[Calibration]]
- **is used in**: [[Measure Phase]]
- **is used by**: [[Measurement System Analysis (MSA)]]
