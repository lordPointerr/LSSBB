---
id: principal_component_analysis
type: Tool
domain: "Analyze Phase"
aliases: ["PCA", "principal components"]
tags: [lssbb/Tool, domain/analyze, phase/analyze]
bok: "ASQ CSSBB VI.A.3"
---
# Principal Component Analysis (PCA)

> A technique that transforms many correlated variables into a smaller set of uncorrelated principal components (linear combinations) that capture most of the total variance. It is used for dimensionality reduction, visualization and handling multicollinearity.

### Mechanics
1. Standardize the variables (use the correlation matrix) when their units or scales differ.
2. Compute the eigenvalues and eigenvectors of the correlation (or covariance) matrix.
3. **PC1** is the direction of maximum variance, **PC2** the next, orthogonal to PC1, and so on. The eigenvalue is the variance explained by that component.
4. Choose how many components to keep: the **scree plot** elbow, eigenvalue > 1 (Kaiser), or a cumulative variance of about 80–90%.
5. Interpret the **loadings** (weights) and plot the **scores** for each observation.

**Uses in LSS:** compress dozens of correlated sensor readings into 2–3 indices for SPC; visualize clusters of good and bad batches; replace collinear predictors in regression (principal components regression).


> [!example] Computed worked example: Principal component analysis of six correlated part measurements

> 120 cast parts, 6 measured characteristics, from two raw-material batches (illustrative data, seed 1933). The variables are standardized, so PCA uses the correlation matrix.
>
> | Component | Eigenvalue | % variance | Cumulative % |
> | :--- | ---: | ---: | ---: |
> | PC1 | 3.608 | 60.1 | 60.1 |
> | PC2 | 1.767 | 29.5 | 89.6 |
> | PC3 | 0.215 | 3.6 | 93.2 |
> | PC4 | 0.185 | 3.1 | 96.3 |
> | PC5 | 0.137 | 2.3 | 98.5 |
> | PC6 | 0.087 | 1.5 | 100.0 |
>
> | Variable | PC1 loading | PC2 loading |
> | :--- | ---: | ---: |
> | Length | 0.500 | 0.092 |
> | Width | 0.491 | 0.082 |
> | Height | 0.481 | 0.113 |
> | Weight | 0.454 | 0.256 |
> | Hardness | −0.200 | 0.668 |
> | Tensile strength | −0.181 | 0.678 |
>
> **Interpretation:** two components (eigenvalue > 1) explain **90%** of the variation. PC1 loads on length, width, height and weight, a **'size'** factor. PC2 loads on hardness and tensile strength, a **'material'** factor. The score plot separates the two raw-material batches along PC2, which points the investigation at the material, not the casting dimensions. Six correlated charts can be monitored as two uncorrelated indices.
>
> ![[pca_example_39.svg]]


## Relationships

- **is part of**: [[Multivariate Analysis]]
- **is a type of**: [[Multivariate Analysis (Overview)]]
- **is related to**: [[Factor Analysis]], [[Hotelling T² Chart (Multivariate SPC)]], [[Multicollinearity]], [[Multivariate Analysis (Overview)]]
- **is used in**: [[Analyze Phase]]
- **contrasts with**: [[Factor Analysis]]
