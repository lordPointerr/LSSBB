---
id: stratification
type: Tool
domain: "Foundations & Philosophy"
aliases: ["Data stratification", "slicing the data", "disaggregation"]
tags: [lssbb/Tool, domain/foundations, phase/measure, phase/analyze]
---
# Stratification

> Separating data into meaningful subgroups (strata), such as by machine, shift, operator, supplier, product or location, to reveal differences and patterns that the aggregated data hide.

### How to stratify
1. Plan the stratification **before collecting data**: record the potential stratifying factors (who, what, where, when, which) in the [[Data Collection Plan]] and on the [[Check Sheet]].
2. Plot the data by stratum: side-by-side [[Box Plot (Box-and-Whisker)|box plots]], stratified [[Pareto Chart|Pareto charts]], colour-coded [[Scatter Diagram|scatter plots]], [[Multi-Vari Analysis|multi-vari charts]].
3. Look for strata that differ in centre, spread or shape. Confirm with [[Hypothesis Testing|hypothesis tests]] ([[One-Way ANOVA|ANOVA]], [[Chi-Square Test of Independence|χ²]]).

### Simpson's paradox: why stratification matters
Aggregated data can show the **opposite** of what is true within every stratum.

**Real example: UC Berkeley graduate admissions, fall 1973** (Bickel, Hammel & O'Connell, *Science*, 1975).
- Overall, men were admitted at a noticeably higher rate (about 44%) than women (about 35%), which suggested bias.
- Stratified by department, most departments showed no significant bias against women, and several favoured women.
- The aggregate gap arose because women applied more often to highly competitive departments with low admission rates for everyone. The department was a *lurking variable*.

### Manufacturing example
The overall scrap rate is 3%, but a check sheet stratified by machine shows Machine C at 9% and the others at 1.5%. The project scope narrows immediately.

!!! tip "Black Belt insight"
    Before running sophisticated statistics, ask: *"Did we stratify by every factor we recorded?"* Many root causes are found right here.

## Relationships

- **is part of**: [[Classic Quality Toolkits]]
- **is related to**: [[Box Plot (Box-and-Whisker)]], [[Check Sheet]], [[Correlation vs Causation]], [[Customer Segmentation]], [[Data Collection Plan]], [[Multi-Vari Analysis]], [[Pareto Chart]], [[Scatter Diagram]]
- **illustrates**: [[Correlation vs Causation]]
- **is used in**: [[Analyze Phase]], [[Measure Phase]]
- **is used by**: [[Root Cause Verification]]
- **is illustrated by**: [[Example Project 2- Reducing Invoice Errors (Transactional DMAIC)]], [[John Snow and the Broad Street Pump (London, 1854)]], [[Semmelweis and Hand-Washing (Vienna, 1847)]]
