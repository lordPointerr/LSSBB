---
id: critical_path_method
type: Tool
domain: "Define Phase"
aliases: ["CPM", "critical path", "forward pass", "backward pass", "slack", "float"]
tags: [lssbb/Tool, domain/define, phase/define]
bok: "ASQ CSSBB IV.C"
---
# Critical Path Method (CPM)

> A scheduling method that models tasks and dependencies as a network, computes earliest and latest start and finish times with forward and backward passes, and identifies the critical path: the longest path, whose zero-slack tasks determine the project duration.

### Calculations
```formula
Forward pass:  ES = max(EF of predecessors);  EF = ES + duration
Backward pass: LF = min(LS of successors);    LS = LF − duration
Total float (slack) = LS − ES = LF − EF       Critical tasks: float = 0
```
### Schedule compression
- **Crashing:** add resources to critical tasks (costs money).
- **Fast-tracking:** overlap critical tasks (adds risk).

Shortening a non-critical task does not shorten the project.


> [!example] Computed worked example: Critical path and PERT probability for a DMAIC project plan

> Durations in working days (optimistic a / most likely m / pessimistic b); tₑ = (a + 4m + b)/6.
>
> | ID | Task | Pred. | a/m/b | tₑ | ES | EF | LS | LF | Slack | Critical |
> | :--- | :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
> | A | Charter & SIPOC | – | 2/3/5 | 3.17 | 0.00 | 3.17 | 0.00 | 3.17 | 0.00 | **yes** |
> | B | VOC interviews | A | 3/5/9 | 5.33 | 3.17 | 8.50 | 8.50 | 13.83 | 5.33 |  |
> | C | Data collection plan | A | 1/2/3 | 2.00 | 3.17 | 5.17 | 3.17 | 5.17 | 0.00 | **yes** |
> | F | Detailed process map | A | 2/3/4 | 3.00 | 3.17 | 6.17 | 10.83 | 13.83 | 7.67 |  |
> | D | MSA (Gage R&R) | C | 2/3/6 | 3.33 | 5.17 | 8.50 | 5.17 | 8.50 | 0.00 | **yes** |
> | E | Baseline data collection | D | 4/5/8 | 5.33 | 8.50 | 13.83 | 8.50 | 13.83 | 0.00 | **yes** |
> | G | Root-cause analysis | B, E, F | 3/5/9 | 5.33 | 13.83 | 19.17 | 13.83 | 19.17 | 0.00 | **yes** |
> | H | Analyze tollgate report | G | 1/1/2 | 1.17 | 19.17 | 20.33 | 19.17 | 20.33 | 0.00 | **yes** |
>
> - **Critical path:** A → C → D → E → G → H, expected duration **20.33 days**.
> - σ_path = √Σσ² (critical tasks) = **1.51 days**.
> - P(finish within 22 days) = Φ((22 − 20.33) / 1.51) = **87%**.
> - Tasks B and F have slack: delaying them by less than their slack does not delay the project. Speeding them up does not help either.
>
> ![[cpm_pert_example_5.svg]]


## Relationships

- **is part of**: [[Project Management Tools]]
- **uses**: [[Activity Network Diagram]], [[Work Breakdown Structure (WBS)]]
- **is related to**: [[Critical Chain Project Management (CCPM)]], [[Gantt Chart]], [[PERT (Program Evaluation and Review Technique)]]
- **is used in**: [[Define Phase]]
- **receives input from**: [[Activity Network Diagram]], [[Work Breakdown Structure (WBS)]]
- **is extended by**: [[PERT (Program Evaluation and Review Technique)]]
- **contrasts with**: [[Critical Chain Project Management (CCPM)]]
