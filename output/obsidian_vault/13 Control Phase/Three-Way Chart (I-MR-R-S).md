---
id: three_way_chart
type: Chart
domain: "Control Phase"
aliases: ["I-MR-R", "I-MR-S", "between/within chart", "three way control chart"]
tags: [lssbb/Chart, domain/control, phase/measure, phase/control]
---
# Three-Way Chart (I-MR-R/S)

> A set of three charts for processes in which within-subgroup variation does not represent the between-subgroup common-cause variation (for example batch processes, or several positions on one part): an individuals chart and a moving-range chart of the subgroup means, plus a range or standard deviation chart of the within-subgroup variation.

**Problem it solves:** if you measure 5 positions on each sheet, the within-sheet variation is small, and X̄-chart limits based on it are far too tight for the natural sheet-to-sheet variation. Every point then appears out of control.

**Solution:**
- **Chart 1:** subgroup means on an I chart with limits from the moving range of the means (between variation).
- **Chart 2:** the MR chart of the means.
- **Chart 3:** an R or S chart of the within-subgroup variation.

Each family of variation is monitored against its own appropriate limits.

## Relationships

- **is part of**: [[Advanced & Special-Purpose Control Charts]]
- **is a type of**: [[Control Chart]]
- **is related to**: [[Families of Variation (Positional, Cyclical, Temporal)]], [[Rational Subgrouping]], [[X̄-R Chart (Average and Range Chart)]]
- **is used in**: [[Control Phase]], [[Measure Phase]]
