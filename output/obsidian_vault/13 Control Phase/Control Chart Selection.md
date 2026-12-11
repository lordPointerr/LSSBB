---
id: control_chart_selection
type: Tool
domain: "Control Phase"
aliases: ["Which control chart", "control chart decision tree", "chart selection flowchart"]
tags: [lssbb/Tool, domain/control, phase/measure, phase/control]
bok: "ASQ CSSBB VIII.A.3 · IASSC 5.2"
---
# Control Chart Selection

> Choosing the right control chart from the data type (continuous vs attribute), the subgroup size, whether defectives or defects are counted, constant vs variable sample sizes, and special situations (small shifts, short runs, rare events, correlated variables, overdispersion).

| Data | Situation | Chart |
|---|---|---|
| Continuous | Individual values (n = 1): slow processes, transactions, batches | [[Individuals & Moving Range (I-MR) Chart|I-MR]] |
| Continuous | Subgroups n = 2–9 | [[X̄-R Chart (Average and Range Chart)|X̄-R]] |
| Continuous | Subgroups n ≥ 10, or variable n | [[X̄-S Chart (Average and Standard Deviation Chart)|X̄-S]] |
| Continuous | Operators plotting by hand, no calculation | [[Median Chart|Median chart]] |
| Continuous | Small sustained shifts matter | [[EWMA Chart (Exponentially Weighted Moving Average)|EWMA]], [[CUSUM Chart (Cumulative Sum)|CUSUM]] |
| Continuous | Many part numbers, short runs | [[Short-Run SPC (DNOM, Z-MR Charts)|DNOM / Z-MR]] |
| Continuous | Within-subgroup variation not representative (batch processes) | [[Three-Way Chart (I-MR-R-S)|I-MR-R/S (three-way)]] |
| Continuous | Several correlated characteristics | [[Hotelling T² Chart (Multivariate SPC)|Hotelling T²]] |
| Attribute: defectives (binomial) | Constant n | [[np Chart (Number Defective)|np]] |
| Attribute: defectives (binomial) | Variable n | [[p Chart (Proportion Defective)|p]] |
| Attribute: defects (Poisson) | Constant area of opportunity | [[c Chart (Count of Defects)|c]] |
| Attribute: defects (Poisson) | Variable area of opportunity | [[u Chart (Defects per Unit)|u]] |
| Attribute | Very large n, overdispersion (too many signals) | [[Laney p′ - u′ Charts (Overdispersion)|Laney p′ / u′]] |
| Rare events | Counts or time between events | [[g Chart & t Chart (Rare Events)|g / t charts]] |

## Relationships

- **is part of**: [[SPC Fundamentals]]
- **uses**: [[Data Types (Continuous vs Discrete)]]
- **is related to**: [[Control Chart]], [[Data Types (Continuous vs Discrete)]], [[Hypothesis Test Selection Roadmap]]
- **is used in**: [[Control Phase]], [[Measure Phase]]
- **is used by**: [[Statistical Process Control (SPC)]]
