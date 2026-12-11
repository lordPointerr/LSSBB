---
id: contingency_table
type: Tool
domain: "Analyze Phase"
aliases: ["Cross-tab", "crosstabulation", "two-way table"]
tags: [lssbb/Tool, domain/analyze, phase/analyze]
---
# Contingency Table (Cross-Tabulation)

> A table showing the frequency counts for combinations of two (or more) categorical variables, with row and column totals. It is used to compute conditional proportions and as the input for χ² tests of independence.

| | Scratch | Dent | Stain | Total |
|---|---|---|---|---|
| Shift A | 45 | 12 | 23 | 80 |
| Shift B | 52 | 28 | 20 | 100 |
| Shift C | 33 | 41 | 26 | 100 |
| Total | 130 | 81 | 69 | 280 |

Read it by converting the counts to **row percentages**. Shift C has 41% dents vs 15% for shift A, which is a clue. Then test it ([[Chi-Square Test of Independence]]). Watch for [[Stratification|Simpson's paradox]] when a third variable is aggregated away.

## Relationships

- **is part of**: [[Goodness-of-Fit, Normality & Contingency Tables]]
- **is related to**: [[Chi-Square Test of Independence]], [[Conditional Probability]]
- **is used in**: [[Analyze Phase]]
- **is used by**: [[Chi-Square Test of Independence]]
- **is a prerequisite for**: [[Chi-Square Test of Independence]]
