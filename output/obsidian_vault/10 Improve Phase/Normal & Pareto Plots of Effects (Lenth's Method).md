---
id: normal_plot_of_effects
type: Chart
domain: "Improve Phase"
aliases: ["Normal plot of effects", "half-normal plot", "Pareto chart of effects", "Lenth PSE", "Daniel plot"]
tags: [lssbb/Chart, domain/improve, phase/improve]
---
# Normal & Pareto Plots of Effects (Lenth's Method)

> Graphical tools for identifying active effects, especially in unreplicated factorials. Inactive effects behave like noise and fall on a straight line through zero on a normal (or half-normal) probability plot; active effects fall off the line. Lenth's pseudo standard error gives a reference margin for Pareto charts.

```formula
s₀ = 1.5 × median|effects|      PSE = 1.5 × median{ |effects| : |effect| < 2.5 s₀ }
Margin of error ME = t_{0.975, m/3} × PSE     (m = number of effects)
```
Cuthbert Daniel (1959) proposed normal plots of effects. Russell Lenth (1989) proposed the PSE. In a Pareto chart of standardized effects, bars crossing the reference line (based on the t critical value) are considered significant. Both methods rely on [[Effect Sparsity, Hierarchy & Heredity|effect sparsity]].

## Relationships

- **is part of**: [[Analyzing Experiments]]
- **uses**: [[Effect Sparsity, Hierarchy & Heredity]], [[Normal Probability Plot]]
- **is related to**: [[Analyzing a Designed Experiment (Step by Step)]], [[Effect Sparsity, Hierarchy & Heredity]], [[Normal Probability Plot]]
- **is used in**: [[Improve Phase]]
- **is used by**: [[Analyzing a Designed Experiment (Step by Step)]]
