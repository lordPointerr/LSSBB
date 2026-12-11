---
id: y_equals_f_x
type: Concept
domain: "Foundations & Philosophy"
aliases: ["Y=f(x)", "transfer function", "big Y little y", "vital few Xs", "KPOV KPIV"]
tags: [lssbb/Concept, domain/foundations]
---
# Y = f(X) (Transfer Function)

> The central model of Six Sigma: an output (Y) is a function of its inputs and process variables (Xs) plus noise. Controlling the vital few Xs controls Y.

### The idea
**Y = f(X₁, X₂, …, Xₖ) + ε**

- **Y** is the output, also called the dependent variable, response, effect, symptom, or **KPOV** (key process output variable). Examples: cycle time, defect rate, diameter, customer satisfaction.
- **Xs** are the inputs, also called independent variables, causes, factors, or **KPIVs** (key process input variables). Examples: temperature, operator, supplier, form design.
- **ε** is noise: unexplained, uncontrolled variation.

Instead of inspecting Y (reactive), you find and control the **vital few Xs** (proactive). If the Xs are controlled, Y follows.

### Big Y → little y → X (the Y-to-X tree)
- **Big Y:** a business or customer metric, for example "customer satisfaction" or "on-time delivery".
- **Little y:** the project metric that drives the Big Y, for example "order entry cycle time".
- **Xs:** process variables that drive the little y, for example "order completeness", "staffing level", "system downtime".

### How each phase uses it
| Phase | Role of Y = f(X) |
|---|---|
| Define | Define Y (CTQ, operational definition, target) |
| Measure | Measure Y and list potential Xs ([[Cause-and-Effect Matrix (XY Matrix)]], [[Failure Mode and Effects Analysis (FMEA)]]) |
| Analyze | Find which Xs matter, using data ([[Hypothesis Testing]], [[Simple Linear Regression|regression]]) |
| Improve | Quantify f with [[Design of Experiments (DOE)|DOE]] and set the optimal X levels |
| Control | Control the critical Xs ([[Control Plan]], [[Statistical Process Control (SPC)|SPC]] on Xs) |

### Example
Y = coating thickness (µm). Candidate Xs: line speed, bath temperature, viscosity, operator, shift.

A regression finds Thickness = 42.1 − 0.85·Speed + 0.31·Temp, with R² = 0.81. Speed and temperature are the vital few. Operator and shift are not significant. So the control plan focuses on speed and temperature, not on retraining operators.

## Relationships

- **is part of**: [[Six Sigma & Lean Fundamentals]]
- **is related to**: [[CTQ Tree]], [[Cause-and-Effect Matrix (XY Matrix)]], [[Critical to Quality (CTQ)]], [[Design of Experiments (DOE)]], [[Leading vs Lagging Indicators]], [[Process]], [[Project Metrics (Primary, Secondary, Consequential)]], [[Simple Linear Regression]]
- **is used by**: [[Cause-and-Effect Matrix (XY Matrix)]], [[Six Sigma]]
