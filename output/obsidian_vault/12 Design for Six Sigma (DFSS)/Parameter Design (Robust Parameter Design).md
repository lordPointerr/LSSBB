---
id: parameter_design
type: Methodology
domain: "Design for Six Sigma (DFSS)"
aliases: ["Robust parameter design", "RPD", "two-step optimization"]
tags: [lssbb/Methodology, domain/dfss]
---
# Parameter Design (Robust Parameter Design)

> Taguchi's second design stage: choose the nominal levels of control factors to minimize the response's sensitivity to noise (often using crossed arrays or control × noise interaction models), then use an adjustment factor to bring the mean to target. This is known as two-step optimization.

### Two-step optimization
1. **Reduce the variability:** choose the settings of the factors that affect variation (maximize S/N, or minimize the modelled variance from control × noise interactions).
2. **Adjust to target:** use a factor that shifts the mean without affecting the variation (an "adjustment" or scaling factor).

### Modern (response-model) approach
Run a combined array including both control and noise factors and fit y = f(control, noise, control × noise). Then derive the mean and variance models (the variance transmitted from the noise through the interactions) and optimize both. This is more efficient and more informative than crossed arrays with S/N ratios.

## Relationships

- **is part of**: [[Robust Design & Taguchi Methods]]
- **is a type of**: [[Robust Design]]
- **uses**: [[Design of Experiments (DOE)]], [[Signal-to-Noise (S-N) Ratio]], [[Taguchi Orthogonal Arrays]]
- **is related to**: [[Response Optimization & Desirability]], [[Signal-to-Noise (S-N) Ratio]], [[Taguchi Orthogonal Arrays]]
- **is used by**: [[Robust Design]]
