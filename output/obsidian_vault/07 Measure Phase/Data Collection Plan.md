---
id: data_collection_plan
type: Tool
domain: "Measure Phase"
aliases: ["Data plan", "measurement plan"]
tags: [lssbb/Tool, domain/measure, phase/measure]
bok: "ASQ CSSBB V.B.2"
---
# Data Collection Plan

> A plan specifying, for each metric and potential X, the operational definition, data type, measurement method, sample size and frequency, stratification factors, who collects it, how it is recorded and how it will be analyzed.

### Template
| Metric / X | Operational definition | Type | Measurement method | Sample & frequency | Stratify by | Who | Record in | Use |
|---|---|---|---|---|---|---|---|---|
| Y: Invoice error | ≥1 field ≠ PO (6 CTQ fields) | Binary | Audit vs PO in ERP | 50 invoices/day, random, 4 weeks | Customer, clerk, product, day | 2 trained auditors | Check sheet → Excel | Baseline p, Pareto, p chart |
| X: PO received complete? | All 6 fields present on PO | Binary | Check PO at entry | All POs, 4 weeks | Customer, channel | Order entry | Same sheet | χ² vs error |
| X: Entry time | Minutes from PO receipt to entry | Continuous | System timestamps | All | Clerk, hour | IT extract | Database | Regression |

### Steps
1. Clarify the questions the data must answer (what will you do with it?).
2. Define each metric operationally; decide the stratification factors **now**.
3. Choose the sampling ([[Sampling Methods]]) and the sample size ([[Sample Size Determination]]).
4. Validate the measurement system ([[Measurement System Analysis (MSA)|MSA]]).
5. Train the collectors, pilot the plan, fix problems.
6. Collect, monitor data quality ([[Data Integrity & Accuracy]]), and analyze.

## Relationships

- **is part of**: [[Data Types & Data Collection]]
- **uses**: [[Check Sheet]], [[Operational Definition]], [[Sampling Methods]]
- **is related to**: [[Check Sheet]], [[Data Integrity & Accuracy]], [[Measurement System Analysis (MSA)]], [[Operational Definition]], [[Sample Size Determination]], [[Stratification]]
- **is used in**: [[Measure Phase]]
- **receives input from**: [[Cause-and-Effect Matrix (XY Matrix)]]
- **is used by**: [[Example Project 2- Reducing Invoice Errors (Transactional DMAIC)]]
