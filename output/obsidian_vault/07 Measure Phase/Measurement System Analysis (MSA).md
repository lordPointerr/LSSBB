---
id: measurement_system_analysis
type: Methodology
domain: "Measure Phase"
aliases: ["MSA", "gauge study", "measurement systems analysis"]
tags: [lssbb/Methodology, domain/measure, phase/measure, phase/control]
bok: "ASQ CSSBB V.C · IASSC 2.3"
---
# Measurement System Analysis (MSA)

> A set of studies that quantify how much of the observed variation comes from the measurement system itself (gage, people, method, environment), checking its accuracy (bias, linearity, stability) and precision (repeatability, reproducibility) before its data are trusted for decisions.

### Why MSA comes first
```formula
σ²_observed = σ²_process + σ²_measurement
```
If the measurement variation is large, you can wrongly reject good parts and accept bad ones, misjudge capability, miss real improvements, or "see" effects that are only measurement noise. **Every decision in DMAIC rests on data**, so validate the measurement system *before* the baseline.

### What a measurement system includes
The gage or instrument, the people (appraisers), the method or procedure, the parts and fixtures, the environment (temperature, vibration, lighting), the software, and the reference standards. It is a *process* that produces measurements.

### Properties
| Location (accuracy) | Width (precision) |
|---|---|
| [[Bias|Bias]]: average offset from the reference | [[Repeatability (Equipment Variation)|Repeatability]] (EV): same person, same part, repeated |
| [[Linearity|Linearity]]: bias changes across the range | [[Reproducibility (Appraiser Variation)|Reproducibility]] (AV): differences between people / setups |
| [[Measurement Stability (Drift)|Stability]]: bias changes over time | Combined in [[Gage Repeatability & Reproducibility (GR&R)|Gage R&R]] |

### Choosing the study
| Situation | Study |
|---|---|
| Continuous data, non-destructive | Crossed [[Gage Repeatability & Reproducibility (GR&R)]] (+ [[Bias]], [[Linearity]], [[Measurement Stability (Drift)|stability]]) |
| Destructive test | [[Nested Gage R&R (Destructive Testing)|Nested GR&R]] |
| Quick check of gage capability on one reference | [[Type 1 Gage Study (Cg, Cgk)]] |
| Pass/fail or categorical judgments (visual inspection, call coding) | [[Attribute Agreement Analysis]] |
| Transactional data (system timestamps, codes) | Audit samples against source records; check [[Operational Definition|definitions]] |

### When to do MSA
Before collecting baseline data · with new or repaired gages · when a new operator or method is introduced · in Control, to re-verify ([[Measurement System Re-Analysis]]) · periodically, per the [[Control Plan]].

## Relationships

- **is part of**: [[Measurement System Analysis]]
- **uses**: [[Attribute Agreement Analysis]], [[Bias]], [[Gage Repeatability & Reproducibility (GR&R)]], [[Linearity]], [[Measurement Stability (Drift)]], [[Type 1 Gage Study (Cg, Cgk)]]
- **is related to**: [[AIAG MSA Reference Manual]], [[Data Collection Plan]], [[Data Integrity & Accuracy]], [[Hubble Space Telescope Mirror Flaw (1990)]], [[Impact of Measurement Error]], [[Measurement System Re-Analysis]]
- **requires (prerequisite)**: [[Standard Deviation]], [[Variance]]
- **is used in**: [[Control Phase]], [[Measure Phase]]
- **is a prerequisite for**: [[Control Plan]], [[Gage Repeatability & Reproducibility (GR&R)]], [[Process Capability]]
- **is used by**: [[Conducting a Capability Study]], [[Example Project 1- Reducing Shaft Diameter Variation (Manufacturing DMAIC)]], [[Planning a Designed Experiment]]
- **is illustrated by**: [[Hubble Space Telescope Mirror Flaw (1990)]]
