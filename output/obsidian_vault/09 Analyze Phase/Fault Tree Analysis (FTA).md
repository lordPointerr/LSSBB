---
id: fault_tree_analysis
type: Tool
domain: "Analyze Phase"
aliases: ["FTA", "fault tree"]
tags: [lssbb/Tool, domain/analyze, phase/analyze, phase/improve]
bok: "ASQ CSSBB VI.D.2"
---
# Fault Tree Analysis (FTA)

> A top-down, deductive analysis that starts from an undesired top event and uses logic gates (AND, OR) to model the combinations of lower-level faults and basic events that can cause it. It identifies minimal cut sets and allows the probability of the top event to be calculated.

### Building blocks
- **Top event:** the undesired outcome (for example "patient receives wrong medication").
- **OR gate:** the output occurs if *any* input occurs. For independent rare events, P ≈ Σ pᵢ (exactly 1 − Π(1 − pᵢ)).
- **AND gate:** the output occurs only if *all* inputs occur. For independent events, P = Π pᵢ.
- **Basic events:** component failures and human errors with probabilities.
- **Minimal cut set:** the smallest combination of basic events that causes the top event. Single-event cut sets are single points of failure.

### Example
Top event: "pump system delivers no flow" = OR(power failure p = 0.001, controller failure p = 0.002, AND(pump A fails 0.02, pump B fails 0.02)).
- P(both pumps) = 0.02 × 0.02 = 0.0004.
- P(top) ≈ 0.001 + 0.002 + 0.0004 = **0.0034**.

The redundant pumps contribute little. The single-point controller and power supply dominate, so that is where to add redundancy.

**History:** fault tree analysis was developed at Bell Telephone Laboratories in the early 1960s for the US Air Force's Minuteman missile launch-control system. It was later adopted widely in aerospace and nuclear safety.

**FTA vs FMEA:** FTA is **top-down** (one effect → many causes, including combinations). FMEA is **bottom-up** (each component or step → its effects). They complement each other ([[Failure Mode and Effects Analysis (FMEA)]]).

## Relationships

- **is part of**: [[Root Cause Analysis]]
- **is a type of**: [[Tree Diagram]]
- **is related to**: [[Addition Rule of Probability]], [[FMECA (Failure Mode, Effects & Criticality Analysis)]], [[Failure Mode and Effects Analysis (FMEA)]], [[Multiplication Rule & Independence]], [[Reliability Block Diagram (RBD)]], [[Tree Diagram]]
- **is used in**: [[Analyze Phase]], [[Improve Phase]]
- **is used by**: [[Design for Reliability (DfR)]], [[Root Cause Analysis (RCA)]]
- **is illustrated by**: [[Boeing 737 MAX and MCAS (2018–2019)]]
