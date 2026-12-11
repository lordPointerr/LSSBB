---
id: correlation
type: Metric
domain: "Analyze Phase"
aliases: ["Pearson correlation", "correlation coefficient", "r", "rho"]
tags: [lssbb/Metric, domain/analyze, phase/analyze]
bok: "ASQ CSSBB VI.A.1 · IASSC 4.1"
---
# Correlation (Pearson r)

> The Pearson correlation coefficient r measures the strength and direction of the linear relationship between two continuous variables, from −1 (perfect negative) through 0 (no linear relationship) to +1 (perfect positive). It says nothing about causation or non-linear patterns.

```formula
r = Σ(xᵢ − x̄)(yᵢ − ȳ) / √[ Σ(xᵢ − x̄)² · Σ(yᵢ − ȳ)² ]
Test H₀: ρ = 0:   t = r √(n − 2) / √(1 − r²),   df = n − 2
```
**Rough guide** (it depends on the field): |r| < 0.3 weak · 0.3–0.7 moderate · > 0.7 strong.

### Always plot first: Anscombe's quartet
In 1973 the statistician Francis Anscombe published four small datasets with nearly identical summary statistics: the same means and variances of x and y, the same regression line (ŷ ≈ 3 + 0.5x) and the same r ≈ 0.816. Plotted, they look completely different: one linear with scatter, one perfectly curved, one linear with a single outlier, and one vertical cluster with a single high-leverage point. **r alone can be badly misleading.**

### Cautions
- r measures only **linear** association. A perfect U-shape can give r ≈ 0.
- It is sensitive to outliers ([[Outliers, Leverage & Influence (Regression)]]). Consider [[Spearman Rank Correlation|Spearman]] instead.
- A restricted range of X reduces r.
- Correlation ≠ causation ([[Correlation vs Causation]]).

## Relationships

- **is part of**: [[Correlation & Regression]]
- **uses**: [[Scatter Diagram]]
- **is related to**: [[Bivariate Normal Distribution]], [[Coefficient of Determination (R²)]], [[Correlation vs Causation]], [[Scatter Diagram]], [[Simple Linear Regression]], [[Spearman Rank Correlation]]
- **requires (prerequisite)**: [[Scatter Diagram]], [[Standard Deviation]]
- **is used in**: [[Analyze Phase]]
- **is an alternative to**: [[Spearman Rank Correlation]]
- **is a prerequisite for**: [[Simple Linear Regression]]
