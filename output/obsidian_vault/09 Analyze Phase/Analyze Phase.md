---
id: analyze
type: Domain
domain: "Analyze Phase"
aliases: ["Analyze", "A in DMAIC"]
tags: [lssbb/Domain, domain/analyze]
bok: "ASQ CSSBB VI · IASSC 3.0"
---
# Analyze Phase

> Third DMAIC phase: identify potential causes of the problem and verify the vital few root causes (critical Xs) with data, using root-cause tools, hypothesis tests, regression and risk analysis.

### Purpose
Move from **opinions about causes** to **verified root causes**: find the vital few Xs in Y = f(X) and how strongly they drive Y.

### Key questions
- What are all the potential causes? (fishbone, 5 Whys, process analysis)
- Which of them show up in the data? (graphical analysis, stratification, multi-vari)
- Are the differences or relationships statistically and practically significant? (hypothesis tests, ANOVA, regression)
- How much of the variation does each X explain?
- Where are the waste, bottlenecks and failure risks? (VSM, TOC, FMEA)

### Typical steps
1. Generate candidate causes: [[Cause-and-Effect (Fishbone - Ishikawa) Diagram]], [[5 Whys]], [[Is - Is Not Analysis]], [[Fault Tree Analysis (FTA)]].
2. Prioritize them with the [[Cause-and-Effect Matrix (XY Matrix)]] and [[Failure Mode and Effects Analysis (FMEA)]].
3. Explore the data graphically: [[Box Plot (Box-and-Whisker)]], [[Scatter Diagram]], [[Multi-Vari Analysis]], [[Pareto Chart]], [[Stratification]].
4. Test the hypotheses with the [[Hypothesis Test Selection Roadmap]]: [[Two-Sample t-Test|t-tests]], [[One-Way ANOVA|ANOVA]], [[Chi-Square Test of Independence|χ²]], [[Two-Proportion Test|proportion tests]], [[Nonparametric Tests (Overview)|nonparametric tests]].
5. Model the relationships: [[Correlation (Pearson r)]], [[Simple Linear Regression]], [[Multiple Linear Regression]], [[Logistic Regression]].
6. Analyze flow and waste: [[Value Stream Map (VSM)]], [[Waste Analysis]], [[Constraint & Bottleneck|bottleneck analysis]], [[Value-Added vs Non-Value-Added Activities|VA/NVA]].
7. Verify the root causes ([[Root Cause Verification]]) and quantify their impact, then hold the Analyze [[Tollgate Review]].

### Deliverables
List of verified root causes, with the statistical evidence and the size of their effect · updated FMEA · quantified opportunity.

### Common pitfalls
- Jumping to solutions straight from the fishbone, without testing causes.
- Treating correlation as causation ([[Correlation vs Causation]]).
- Using statistical significance alone. Effects must also be [[Statistical vs Practical Significance|practically significant]].
- Running many tests without adjusting for [[Multiple Comparisons Problem|multiple comparisons]].
- Ignoring test assumptions ([[Assumptions of Statistical Tests]]).

## Relationships

- **is part of**: [[Lean Six Sigma Black Belt]]
- **is followed by**: [[Improve Phase]]
- **is related to**: [[DMAIC]]
- **follows**: [[Measure Phase]]
- **includes**: [[Analysis of Variance (ANOVA)]], [[Correlation & Regression]], [[Failure Mode & Effects Analysis]], [[Gap & Waste Analysis]], [[Goodness-of-Fit, Normality & Contingency Tables]], [[Hypothesis Testing Fundamentals]], [[Multivariate Analysis]], [[Nonparametric Tests]], [[Patterns of Variation]], [[Root Cause Analysis]], [[Tests for Means]], [[Tests for Proportions & Counts]], [[Tests for Variances]]
- **is used by**: [[DMAIC]]
- **uses**: [[5 Whys]], [[8D Problem Solving]], [[A3 Report (A3 Problem Solving)]], [[Action Priority (AP)]], [[Affinity Diagram]], [[Analysis of Means (ANOM)]], [[Anderson-Darling Test]], [[Bartlett's Test]], [[Box Plot (Box-and-Whisker)]], [[Box-Cox Transformation]], [[Brainstorming]], [[Cause-and-Effect (Fishbone - Ishikawa) Diagram]], [[Cause-and-Effect Matrix (XY Matrix)]], [[Chi-Square Goodness-of-Fit Test]], [[Chi-Square Test of Independence]], [[Cluster Analysis]], [[Coefficient of Determination (R²)]], [[Contingency Table (Cross-Tabulation)]], [[Correlation (Pearson r)]], [[Cycle Time]], [[Data Transformation]], [[Design of Experiments (DOE)]], [[Detection (D)]], [[Discrete-Event Simulation]], [[Discriminant Analysis]], [[Dot Plot - Individual Value Plot]], [[Effect Size]], [[F-Test for Two Variances]], [[FMECA (Failure Mode, Effects & Criticality Analysis)]], [[Factor Analysis]], [[Failure Mode and Effects Analysis (FMEA)]], [[Fault Tree Analysis (FTA)]], [[Fisher's Exact Test]], [[Flowchart]], [[Fractional Factorial Design (2ᵏ⁻ᵖ)]], [[Friedman Test]], [[Gap Analysis]], [[Gemba Walk]], [[Histogram]], [[Hypothesis Test Selection Roadmap]], [[Hypothesis Testing]], [[Interrelationship Digraph]], [[Is - Is Not Analysis]], [[Johnson Transformation]], [[Kruskal-Wallis Test]], [[Lead Time]], [[Levene's Test (Brown-Forsythe)]], [[Little's Law]], [[Logistic Regression]], [[MANOVA (Multivariate Analysis of Variance)]], [[Mann-Whitney U Test]], [[Matrix Diagram]], [[Mood's Median Test]], [[Multi-Vari Analysis]], [[Multiple Linear Regression]], [[Multivoting]], [[Nominal Group Technique (NGT)]], [[Normal Probability Plot]], [[Normality Tests]], [[Occurrence (O)]], [[One-Proportion Test]], [[One-Sample Sign Test]], [[One-Sample Variance (χ²) Test]], [[One-Sample Z-Test]], [[One-Sample t-Test]], [[One-Way ANOVA]], [[P-Diagram (Parameter Diagram)]], [[Paired t-Test]], [[Pareto Chart]], [[Poisson Rate Test (1- and 2-Sample)]], [[Polynomial & Nonlinear Regression]], [[Post-Hoc Multiple Comparison Tests]], [[Principal Component Analysis (PCA)]], [[Process FMEA (PFMEA)]], [[Process Mapping]], [[Residual Analysis]], [[Risk Priority Number (RPN)]], [[Root Cause Analysis (RCA)]], [[Root Cause Verification]], [[Sample Size Determination]], [[Scatter Diagram]], [[Severity (S)]], [[Shainin System (Red X)]], [[Shapiro-Wilk Test]], [[Simple Linear Regression]], [[Spaghetti Diagram]], [[Spearman Rank Correlation]], [[Statistical Power (1 − β)]], [[Stratification]], [[Swimlane Map (Cross-Functional Flowchart)]], [[TOC Thinking Processes]], [[Theory of Constraints (TOC)]], [[Throughput]], [[Time Series Plot]], [[Two-Proportion Test]], [[Two-Sample t-Test]], [[Two-Way ANOVA]], [[Value Stream Map (VSM)]], [[Variance Components Analysis]], [[Waste Analysis]], [[Welch's ANOVA]], [[Wilcoxon Signed-Rank Test]], [[Work in Queue (WIQ)]], [[p-Value]]
