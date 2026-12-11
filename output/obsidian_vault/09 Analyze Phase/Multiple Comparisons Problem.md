---
id: multiple_comparisons_problem
type: Concept
domain: "Analyze Phase"
aliases: ["Family-wise error rate", "FWER", "Bonferroni correction", "data dredging", "p-hacking"]
tags: [lssbb/Concept, domain/analyze]
---
# Multiple Comparisons Problem

> When many hypothesis tests are performed, the chance of at least one false positive (family-wise error rate) grows quickly: 1 − (1 − α)^m, about 40% for 10 tests at α = 0.05. Corrections include Bonferroni, Holm, Tukey's HSD and false-discovery-rate control.

```formula
FWER = 1 − (1 − α)^m          m = 10 → 40%;   m = 20 → 64%   (α = 0.05)
Bonferroni: test each at α/m
```
**Remedies**
- Plan a few key comparisons in advance.
- Use **Tukey's HSD** for all pairwise comparisons after ANOVA, and **Dunnett** for comparisons against a control ([[Post-Hoc Multiple Comparison Tests]]).
- Use Bonferroni or Holm for a handful of planned tests.
- Use Benjamini-Hochberg false discovery rate control when screening many variables.
- **Confirm surprises with new data** (a confirmation run).

**Black Belt trap:** testing 25 possible Xs at α = 0.05 will flag about 1 "significant" X by chance even if none matter.

## Relationships

- **is part of**: [[Hypothesis Testing Fundamentals]]
- **is related to**: [[Post-Hoc Multiple Comparison Tests]], [[Type I Error (α, False Positive)]]
- **is used by**: [[Post-Hoc Multiple Comparison Tests]]
- **is a prerequisite for**: [[Post-Hoc Multiple Comparison Tests]]
