---
id: short_run_spc
type: Chart
domain: "Control Phase"
aliases: ["Short run SPC", "DNOM chart", "deviation from nominal", "Z-MR chart", "standardized chart"]
tags: [lssbb/Chart, domain/control, phase/measure, phase/control]
---
# Short-Run SPC (DNOM, Z-MR Charts)

> Techniques for applying SPC when production runs are short and many different part numbers share a process: plotting deviations from nominal (DNOM) or standardized values (Z = (x − target)/σ) so that different parts can share one chart.

| Method | Plot | Assumption |
|---|---|---|
| **DNOM** (deviation from nominal) | x − nominal of each part | All parts have similar σ |
| **Standardized (Z-MR)** | Z = (x − target_part)/σ_part | σ known for each part (or each part family) |
| **Standardized X̄-R** | Standardized subgroup statistics | Same, for subgrouped data |

**Example:** a CNC lathe makes 30 different shafts, each in runs of 20–50 pieces. Plotting the deviation from nominal for every part on one chart shows **machine** behaviour (drift, setup errors) across all runs, which part-by-part charts with only 20 points each could never show.

## Relationships

- **is part of**: [[Advanced & Special-Purpose Control Charts]]
- **is a type of**: [[Control Chart]]
- **is related to**: [[Individuals & Moving Range (I-MR) Chart]], [[X̄-R Chart (Average and Range Chart)]]
- **is used in**: [[Control Phase]], [[Measure Phase]]
