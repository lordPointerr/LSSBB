---
id: rational_subgrouping
type: Concept
domain: "Control Phase"
aliases: ["Rational subgroups", "subgroup selection", "subgrouping strategy"]
tags: [lssbb/Concept, domain/control]
bok: "ASQ CSSBB VIII.A.2 · IASSC 5.2"
---
# Rational Subgrouping

> Organizing samples into subgroups so that variation within a subgroup reflects only common causes (for example consecutive units produced under the same conditions), while special causes appear as differences between subgroups. It determines what a control chart can detect.

### Guidelines
- Take **consecutive** units (for example 5 in a row) at intervals. Within-subgroup variation is then short-term noise, and the chart detects shifts between intervals.
- Do **not** mix different streams (cavities, spindles, heads, operators) inside one subgroup. Chart them separately, or use stratification-aware charts.
- Choose the **frequency** to catch shifts before much bad product is made (more often when the process changes often).
- Subgroup size: **4–5** is typical for X̄-R. Larger subgroups detect smaller shifts.

### What goes wrong with irrational subgroups
| Mistake | Effect on the chart |
|---|---|
| One part from each of 4 cavities in each subgroup | Within-subgroup range includes cavity differences → limits too wide → points **hug the centre line** (stratification pattern); real shifts are missed |
| Subgroup collected over a whole shift | Within variation includes drift → limits too wide → insensitive |
| Subgroups that differ by design (different products) | False signals |

Every chart answers the question "is the variation **between** subgroups larger than the variation **within** them?" Rational subgrouping decides which sources of variation go where.

## Relationships

- **is part of**: [[SPC Fundamentals]]
- **is related to**: [[Families of Variation (Positional, Cyclical, Temporal)]], [[Sampling Methods]], [[Three-Way Chart (I-MR-R-S)]], [[Within vs Overall Standard Deviation (Short- vs Long-Term)]], [[X̄-R Chart (Average and Range Chart)]]
- **is used by**: [[Statistical Process Control (SPC)]], [[Within vs Overall Standard Deviation (Short- vs Long-Term)]], [[X̄-R Chart (Average and Range Chart)]]
- **is a prerequisite for**: [[Within vs Overall Standard Deviation (Short- vs Long-Term)]], [[X̄-R Chart (Average and Range Chart)]]
