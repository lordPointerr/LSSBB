---
id: fmeca
type: Tool
domain: "Analyze Phase"
aliases: ["FMECA", "criticality analysis", "MIL-STD-1629A"]
tags: [lssbb/Tool, domain/analyze, phase/analyze, phase/improve, phase/control]
---
# FMECA (Failure Mode, Effects & Criticality Analysis)

> An extension of FMEA, standardized in military and aerospace practice (MIL-STD-1629A), that adds a criticality analysis ranking failure modes by the combination of severity and probability of occurrence, either qualitatively (a criticality matrix) or quantitatively (failure-rate-based criticality numbers).

- **Qualitative:** plot each failure mode on a **criticality matrix** (severity class I–IV vs probability level A–E). The upper-right items are critical.
- **Quantitative:** failure mode criticality C_m = β · α · λ_p · t, where β is the probability of the effect given the failure mode, α is the failure-mode ratio, λ_p is the part failure rate, and t is the operating time.
- **Used** where reliability data exist and consequences are severe: aerospace, defence, nuclear, medical devices.

## Relationships

- **is part of**: [[Failure Mode & Effects Analysis]]
- **extends / generalizes**: [[Failure Mode and Effects Analysis (FMEA)]]
- **is related to**: [[Fault Tree Analysis (FTA)]], [[Reliability]]
- **is used in**: [[Analyze Phase]], [[Control Phase]], [[Improve Phase]]
