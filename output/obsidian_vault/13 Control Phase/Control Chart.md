---
id: control_chart
type: Chart
domain: "Control Phase"
aliases: ["Shewhart chart", "process behaviour chart", "control chart"]
tags: [lssbb/Chart, domain/control, phase/measure, phase/control]
bok: "ASQ CSSBB VIII.A.3 · IASSC 5.2"
---
# Control Chart

> A time-ordered plot of a process statistic (individual values, subgroup averages, ranges, proportions, counts) with a centre line and upper and lower control limits set at about ±3 standard errors of the plotted statistic. Points beyond the limits or non-random patterns signal special causes.

### Anatomy
- **Centre line (CL):** the process average of the plotted statistic.
- **UCL / LCL:** CL ± 3σ of the plotted statistic (computed from the data, not the specifications).
- **Zones** (for run rules): A = 2–3σ, B = 1–2σ, C = 0–1σ on each side.
- **Time axis:** subgroups or individual observations in production order.
- Annotations: process changes, phase lines, notes on investigated signals.

### Two mistakes a control chart helps you avoid (Deming)
1. Reacting to a common-cause outcome as if it were special ([[Tampering (Over-adjustment)]]).
2. Failing to react to a special cause.

Three-sigma limits balance the economic costs of these two mistakes for most processes. Donald Wheeler calls control charts **process behaviour charts** to emphasize that they characterize the process.

## Relationships

- **is part of**: [[SPC Fundamentals]]
- **was developed / popularized by**: [[Walter A. Shewhart]]
- **uses**: [[Control Limits]]
- **detects**: [[Special Cause Variation]]
- **is a type of**: [[Seven Basic Quality Tools]]
- **is related to**: [[1924 · Shewhart's first control chart]], [[1956 · Western Electric SQC Handbook]], [[Analysis of Means (ANOM)]], [[Common Cause Variation]], [[Control Chart Selection]], [[Performance Dashboard]], [[Run Chart]], [[Runs Test]], [[Special Cause Variation]], [[Time Series Plot]], [[Western Electric Rules]]
- **requires (prerequisite)**: [[Common Cause Variation]], [[Control Limits]], [[Special Cause Variation]], [[Variation]]
- **is used in**: [[Control Phase]], [[Measure Phase]]
- **is used by**: [[Conducting a Capability Study]], [[Measurement Stability (Drift)]], [[Pilot Study]], [[Process Stability (Statistical Control)]], [[Statistical Process Control (SPC)]]
- **is a prerequisite for**: [[CUSUM Chart (Cumulative Sum)]], [[EWMA Chart (Exponentially Weighted Moving Average)]], [[Individuals & Moving Range (I-MR) Chart]], [[Process Stability (Statistical Control)]], [[X̄-R Chart (Average and Range Chart)]], [[c Chart (Count of Defects)]], [[p Chart (Proportion Defective)]]
- **has subtype**: [[CUSUM Chart (Cumulative Sum)]], [[EWMA Chart (Exponentially Weighted Moving Average)]], [[Hotelling T² Chart (Multivariate SPC)]], [[Individuals & Moving Range (I-MR) Chart]], [[Median Chart]], [[Moving Average Chart]], [[Short-Run SPC (DNOM, Z-MR Charts)]], [[Three-Way Chart (I-MR-R-S)]], [[X̄-R Chart (Average and Range Chart)]], [[X̄-S Chart (Average and Standard Deviation Chart)]], [[c Chart (Count of Defects)]], [[g Chart & t Chart (Rare Events)]], [[np Chart (Number Defective)]], [[p Chart (Proportion Defective)]], [[u Chart (Defects per Unit)]]
