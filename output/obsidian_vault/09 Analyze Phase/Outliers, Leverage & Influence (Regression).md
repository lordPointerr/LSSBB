---
id: influential_points
type: Concept
domain: "Analyze Phase"
aliases: ["Leverage", "Cook's distance", "DFITS", "influential observations", "hat values"]
tags: [lssbb/Concept, domain/analyze]
---
# Outliers, Leverage & Influence (Regression)

> Regression diagnostics for unusual observations. Outliers have large residuals; high-leverage points have unusual X values; influential points (high Cook's distance or DFITS) change the fitted model substantially when removed.

| Diagnostic | Flag if (rule of thumb) |
|---|---|
| Standardized / studentized residual | \|r\| > 2 (investigate), > 3 (strong) |
| Leverage hᵢᵢ | > 2p/n or 3p/n (p = number of coefficients) |
| Cook's distance Dᵢ | > 4/n (screening) or > 1 (strong) |
| DFITS | \|DFITS\| > 2√(p/n) |

**Handling:** check for data errors first. If the point is real, report fits with and without it, consider whether it belongs to the population being modelled, use robust regression, or collect more data in that region of X. One extreme point can create or destroy an apparent relationship (see the fourth dataset of [[Correlation (Pearson r)|Anscombe's quartet]]).

<!-- ======================================================== MULTIVARIATE -->

## Relationships

- **is part of**: [[Correlation & Regression]]
- **is related to**: [[Method of Least Squares]], [[Outliers]], [[Residual Analysis]]
