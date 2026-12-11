---
id: root_cause_verification
type: Tool
domain: "Analyze Phase"
aliases: ["Cause verification", "validate root cause", "verify X"]
tags: [lssbb/Tool, domain/analyze, phase/analyze]
bok: "ASQ CSSBB VI.D.2"
---
# Root Cause Verification

> Confirming with evidence that a suspected cause actually drives the problem: statistical tests on stratified data, correlation over time, designed experiments, and switching the problem on and off by removing and reintroducing the cause. Without verification, "root causes" are opinions.

### Levels of evidence (weakest → strongest)
1. Team opinion or vote. This is a hypothesis only.
2. **Graphical association:** stratified box plots, a scatter plot, a Pareto by X.
3. **Statistical test** on observational data (t-test, ANOVA, χ², regression), significant and practically large.
4. **Temporal association:** the problem started when X changed, and varies with X over time.
5. **Designed experiment / on-off test:** deliberately change X while holding the rest constant. The problem appears and disappears with X. This is the strongest evidence of causation.

### Checklist
- Does the cause explain the **magnitude** of the problem (for example 70% of the defects)?
- Does it explain **all the facts** (the Is/Is Not)?
- Is there a plausible **mechanism** (physics, process knowledge)?
- Has confounding been excluded (a third variable driving both)?

### Example
The suspected cause is resin moisture, which leads to splay defects. Data show splay at 8.1% for lots with moisture > 0.02% vs 0.9% below it (χ² p < 0.001). An on/off test follows: drying a wet lot to < 0.02% drops splay to 1.0%, and running deliberately undried resin brings it back to 7.5%. The cause is **verified**.

<!-- ================================================================ FMEA -->

## Relationships

- **is part of**: [[Root Cause Analysis]]
- **uses**: [[Design of Experiments (DOE)]], [[Hypothesis Testing]], [[Scatter Diagram]], [[Stratification]]
- **is related to**: [[Correlation vs Causation]], [[Hypothesis Testing]], [[Is - Is Not Analysis]], [[Root Cause Analysis (RCA)]]
- **is used in**: [[Analyze Phase]]
- **is used by**: [[Root Cause Analysis (RCA)]]
- **receives input from**: [[Cause-and-Effect (Fishbone - Ishikawa) Diagram]]
- **is illustrated by**: [[John Snow and the Broad Street Pump (London, 1854)]], [[Samsung Galaxy Note 7 Battery Fires (2016)]], [[Semmelweis and Hand-Washing (Vienna, 1847)]]
