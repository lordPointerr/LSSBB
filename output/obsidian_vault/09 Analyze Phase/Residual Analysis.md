---
id: residual_analysis
type: Tool
domain: "Analyze Phase"
aliases: ["Residual plots", "four-in-one plot", "model diagnostics", "Durbin-Watson"]
tags: [lssbb/Tool, domain/analyze, phase/analyze, phase/improve]
bok: "IASSC 4.1–4.2"
---
# Residual Analysis

> Examining residuals (observed − fitted values) to check regression and ANOVA assumptions: plots versus fitted values, versus order and versus each X, plus a normal probability plot and histogram. Patterns reveal non-linearity, unequal variance, autocorrelation, outliers or missing variables.

| Plot | Good pattern | Problem pattern → meaning → fix |
|---|---|---|
| Residuals vs fitted | Random band around 0 | **Funnel** → variance grows with level → transform Y (log); **curve** → missing quadratic term |
| Normal probability plot | Straight line | S-shape / curve → non-normal errors → transform or check outliers |
| Histogram | Roughly bell-shaped | Skew or bimodal → missing categorical X (mixture) |
| Residuals vs order | Random | Trend or cycles → time effect, drift, autocorrelation → add a time variable or block |
| Residuals vs each X (also omitted Xs) | Random | Pattern → a missing or mis-specified term |

**Standardized residuals** beyond ±2 to ±3 flag outliers. The **Durbin-Watson** statistic (≈ 2 means no autocorrelation; well below 2 means positive autocorrelation) tests serially correlated errors in time-ordered data.

## Relationships

- **is part of**: [[Correlation & Regression]]
- **is related to**: [[Analyzing a Designed Experiment (Step by Step)]], [[Assumptions of Statistical Tests]], [[Data Transformation]], [[Outliers, Leverage & Influence (Regression)]]
- **requires (prerequisite)**: [[Simple Linear Regression]]
- **is used in**: [[Analyze Phase]], [[Improve Phase]]
- **is used by**: [[Analyzing a Designed Experiment (Step by Step)]], [[Multiple Linear Regression]], [[Simple Linear Regression]]
- **is a prerequisite for**: [[Multiple Linear Regression]]
