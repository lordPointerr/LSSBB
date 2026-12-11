---
id: normal_probability_plot
type: Chart
domain: "Statistics & Probability"
aliases: ["Normal plot", "probability plot", "Q-Q plot", "NPP"]
tags: [lssbb/Chart, domain/statistics, phase/measure, phase/analyze]
bok: "ASQ CSSBB V.D.3"
---
# Normal Probability Plot

> A plot of ordered data against the quantiles expected under a normal distribution. Normal data fall on a straight line; curvature reveals skew, S-shapes reveal heavy or light tails, and kinks reveal mixtures. It is also used to spot active effects in DOE.

### Reading it
| Pattern | Meaning |
|---|---|
| Points close to a straight line | Consistent with normal |
| Concave curve (bending upward) | Right skew |
| Convex curve | Left skew |
| S-shape (ends flare away from the line) | Heavy tails |
| Reverse S | Light tails (uniform-like) |
| Two straight segments / a kink | Mixture of two populations |
| Isolated points at the ends | Outliers |
| Stair-steps | Low resolution (rounded data) |

**Bonus:** the 50th percentile on the plot estimates μ, and the distance from the 50th to the 84th percentile estimates σ. Software adds a formal test, usually [[Anderson-Darling Test|Anderson-Darling]]. Other distributions (Weibull, lognormal) have their own probability plots for [[Capability for Non-Normal Data]] and [[Weibull Analysis (Life Data Analysis)]].

## Relationships

- **is part of**: [[Graphical Methods]]
- **is related to**: [[Anderson-Darling Test]], [[Histogram]], [[Normal & Pareto Plots of Effects (Lenth's Method)]], [[Normal Distribution]], [[Normality Tests]]
- **is used in**: [[Analyze Phase]], [[Measure Phase]]
- **is used by**: [[Normal & Pareto Plots of Effects (Lenth's Method)]], [[Normality Tests]]
