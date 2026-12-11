---
id: discriminant_analysis
type: Tool
domain: "Analyze Phase"
aliases: ["LDA", "linear discriminant analysis", "Fisher discriminant"]
tags: [lssbb/Tool, domain/analyze, phase/analyze]
bok: "ASQ CSSBB VI.A.3"
---
# Discriminant Analysis

> A method that finds linear (or quadratic) combinations of measured variables that best separate observations into predefined groups, then uses them to classify new observations. Fisher introduced linear discriminant analysis in 1936.

**Historical note:** Fisher's 1936 paper on discriminant analysis used measurements of iris flowers (sepal and petal length and width) to separate three species. The "iris dataset" is still a standard teaching example.

**LSS uses:** classify parts as good or bad from several in-line measurements; assign incoming material lots to suppliers; predict which loan applications will default.

**Output:** discriminant functions, a classification (confusion) table with the % correctly classified (validate on new data), and posterior probabilities.

**Discriminant vs logistic regression:** LDA assumes multivariate normal predictors with equal covariance matrices. Logistic regression makes fewer assumptions and is often preferred in practice.

## Relationships

- **is part of**: [[Multivariate Analysis]]
- **is a type of**: [[Multivariate Analysis (Overview)]]
- **was developed / popularized by**: [[Sir Ronald A. Fisher]]
- **is an alternative to**: [[Logistic Regression]]
- **is used in**: [[Analyze Phase]]
- **is related to**: [[Multivariate Analysis (Overview)]]
