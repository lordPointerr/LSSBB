---
id: model_selection
type: Concept
domain: "Analyze Phase"
aliases: ["Stepwise regression", "best subsets", "Mallows Cp", "AIC", "BIC", "model reduction"]
tags: [lssbb/Concept, domain/analyze]
---
# Model Selection & Reduction

> Choosing which terms to keep in a regression or DOE model, balancing fit and simplicity with criteria such as adjusted R², predicted R², Mallows' Cp, AIC/BIC and p-values, using stepwise or best-subsets methods guided by subject-matter knowledge and the hierarchy principle.

| Method / criterion | Idea |
|---|---|
| Backward elimination | Start with all the terms; remove the least significant one at a time |
| Forward selection / stepwise | Add the most significant term at each step (stepwise can also remove terms) |
| Best subsets | Evaluate all combinations; compare by criteria |
| Adjusted R² / predicted R² | Higher is better; predicted R² guards against over-fitting |
| Mallows' Cp | Good models have Cp ≈ p (number of terms + 1) with a small value |
| AIC / BIC | Lower is better; BIC penalizes complexity more strongly |

**Principles:** **parsimony** (the simplest adequate model); **hierarchy** (keep main effects that appear in significant interactions); validate on new data (hold-out or cross-validation); don't let automated stepwise selection replace process knowledge.

## Relationships

- **is part of**: [[Correlation & Regression]]
- **is related to**: [[Analyzing a Designed Experiment (Step by Step)]], [[Coefficient of Determination (R²)]], [[Effect Sparsity, Hierarchy & Heredity]], [[Multiple Linear Regression]]
- **is used by**: [[Analyzing a Designed Experiment (Step by Step)]], [[Multiple Linear Regression]]
