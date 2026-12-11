---
id: p_value
type: Metric
domain: "Analyze Phase"
aliases: ["P-value", "observed significance level", "probability value"]
tags: [lssbb/Metric, domain/analyze, phase/analyze, phase/improve]
bok: "ASQ CSSBB VI.B.1"
---
# p-Value

> The probability, assuming the null hypothesis is true, of obtaining a test statistic at least as extreme as the one observed. Small p-values (below α) indicate the data are inconsistent with H₀. It is not the probability that H₀ is true.

**Decision rule:** p < α → reject H₀ ("if p is low, the null must go").

### Common misinterpretations (from the American Statistical Association's 2016 statement on p-values)
- ✗ "p = 0.03 means a 3% chance that H₀ is true." No: it is computed *assuming* H₀ is true.
- ✗ "p = 0.20 proves there is no effect." It only means insufficient evidence; check power.
- ✗ "A smaller p means a bigger effect." With a huge n, tiny effects give tiny p-values.
- ✓ A p-value alone is not a good measure of evidence. Report the **effect size and confidence interval**, and use context and subject-matter knowledge.

## Relationships

- **is part of**: [[Hypothesis Testing Fundamentals]]
- **is related to**: [[Significance Level (α)]], [[Statistical vs Practical Significance]], [[Test Statistic & Critical Value]]
- **requires (prerequisite)**: [[Null & Alternative Hypotheses]], [[Test Statistic & Critical Value]]
- **is used in**: [[Analyze Phase]], [[Improve Phase]]
- **is used by**: [[Hypothesis Testing]]
