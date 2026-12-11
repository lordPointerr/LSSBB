---
id: pert
type: Tool
domain: "Define Phase"
aliases: ["PERT", "three-point estimate", "beta distribution estimate"]
tags: [lssbb/Tool, domain/define, phase/define]
bok: "ASQ CSSBB IV.C"
---
# PERT (Program Evaluation and Review Technique)

> A network scheduling technique that uses three time estimates per task (optimistic a, most likely m, pessimistic b) to compute expected durations te = (a + 4m + b)/6 and variances ((b − a)/6)², so the probability of finishing by a deadline can be estimated.

```formula
tₑ = (a + 4m + b) / 6          σ_task = (b − a) / 6          σ²_path = Σ σ²_task (critical path)
P(finish ≤ D) ≈ Φ( (D − Σtₑ) / σ_path )
```
Developed in 1958 for the US Navy's Polaris missile programme. **Assumptions:** task times follow a beta distribution, and the critical path dominates. Near-critical paths can make PERT optimistic; [[Monte Carlo Simulation|Monte Carlo]] scheduling fixes this. See the computed example under [[Critical Path Method (CPM)]].

## Relationships

- **is part of**: [[Project Management Tools]]
- **extends / generalizes**: [[Critical Path Method (CPM)]]
- **is related to**: [[Activity Network Diagram]], [[Critical Chain Project Management (CCPM)]], [[Critical Path Method (CPM)]], [[Gantt Chart]], [[Monte Carlo Simulation]]
- **is used in**: [[Define Phase]]
- **receives input from**: [[Activity Network Diagram]]
