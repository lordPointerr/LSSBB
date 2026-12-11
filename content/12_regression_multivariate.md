<!-- domain: analyze -->
# Correlation, Regression & Multivariate Analysis

<!-- ======================================================== CORRELATION -->
::: node correlation
name: Correlation (Pearson r)
type: Metric
summary: The Pearson correlation coefficient r measures the strength and direction of the linear relationship between two continuous variables, from −1 (perfect negative) through 0 (no linear relationship) to +1 (perfect positive). It says nothing about causation or non-linear patterns.
aliases: Pearson correlation, correlation coefficient, r, rho
part_of: topic_correlation_regression
phase: Analyze
uses: scatter_diagram
related: coefficient_of_determination, simple_linear_regression, spearman_rank_correlation, correlation_vs_causation
bok: ASQ CSSBB VI.A.1 · IASSC 4.1
requires: scatter_diagram, standard_deviation
:::
```formula
r = Σ(xᵢ − x̄)(yᵢ − ȳ) / √[ Σ(xᵢ − x̄)² · Σ(yᵢ − ȳ)² ]
Test H₀: ρ = 0:   t = r √(n − 2) / √(1 − r²),   df = n − 2
```
**Rough guide** (it depends on the field): |r| < 0.3 weak · 0.3–0.7 moderate · > 0.7 strong.

### Always plot first: Anscombe's quartet
In 1973 the statistician Francis Anscombe published four small datasets with nearly identical summary statistics: the same means and variances of x and y, the same regression line (ŷ ≈ 3 + 0.5x) and the same r ≈ 0.816. Plotted, they look completely different: one linear with scatter, one perfectly curved, one linear with a single outlier, and one vertical cluster with a single high-leverage point. **r alone can be badly misleading.**

### Cautions
- r measures only **linear** association. A perfect U-shape can give r ≈ 0.
- It is sensitive to outliers ([[influential_points]]). Consider [[spearman_rank_correlation|Spearman]] instead.
- A restricted range of X reduces r.
- Correlation ≠ causation ([[correlation_vs_causation]]).

::: node coefficient_of_determination
name: Coefficient of Determination (R²)
type: Metric
summary: The proportion of the total variation in Y explained by the regression model, R² = SSR/SST = 1 − SSE/SST. In simple linear regression R² = r². Adjusted R² penalizes added predictors, and predicted R² estimates predictive power on new data.
aliases: R squared, R², R-sq, adjusted R squared, predicted R squared
part_of: topic_correlation_regression
related: correlation, multiple_linear_regression, model_selection
bok: ASQ CSSBB VI.A.2 · IASSC 4.1
phase: Analyze
:::
```formula
R² = 1 − SSE/SST          R²_adj = 1 − (1 − R²)(n − 1)/(n − p − 1)          R²_pred = 1 − PRESS/SST
```
### Interpreting it
- R² = 0.81: 81% of the variation in Y is associated with the model's Xs, and 19% is unexplained (other Xs plus noise).
- A **high R² does not mean** the model is correct, causal, or good outside the data range. Adding any variable raises R², which is why adjusted R² exists.
- A **low R²** can still contain a significant and important X (a real effect amid lots of noise). Whether R² is "good enough" depends on the purpose: prediction needs high R², while identifying a driver may not.
- If predicted R² is much lower than R², the model is over-fitted.

::: node correlation_vs_causation
name: Correlation vs Causation
type: Concept
summary: An observed association between two variables does not prove that one causes the other. It may come from confounding (a lurking third variable), reverse causation, coincidence, selection effects or shared trends. Causation is best established by designed experiments.
aliases: Spurious correlation, confounding, lurking variable, Bradford Hill criteria
part_of: topic_correlation_regression
related: correlation, design_of_experiments, root_cause_verification, stratification
bok: ASQ CSSBB VI.A.1
:::
### Why correlations mislead
| Mechanism | Example |
|---|---|
| **Confounding / lurking variable** | Ice-cream sales and drownings both rise in summer, driven by temperature |
| **Reverse causation** | Hospitals with more doctors per patient have higher death rates, because sicker patients go to bigger hospitals |
| **Coincidence / data dredging** | Test enough variables and some will correlate by chance ([[multiple_comparisons_problem]]) |
| **Common trend over time** | Any two series that grow over the years correlate |
| **Selection effects** | Studying only survivors ([[case_wald_survivorship]]) |

**Real published curiosity:** in 2012 the *New England Journal of Medicine* published a tongue-in-cheek note by Franz Messerli showing a strong correlation (r ≈ 0.79) between countries' chocolate consumption and their Nobel laureates per capita. It is a vivid lesson in confounding (national wealth).

### Building a causal case
- **Experiment:** randomized, controlled changes of X ([[design_of_experiments|DOE]], on/off tests). This is the gold standard.
- **Bradford Hill considerations** (1965, epidemiology): strength, consistency, specificity, temporality (cause precedes effect), dose-response gradient, plausibility, coherence, experimental evidence, analogy.
- **Mechanism:** physics, chemistry or process knowledge explaining *how* X affects Y.

::: node spearman_rank_correlation
name: Spearman Rank Correlation
type: Metric
summary: A nonparametric correlation coefficient computed on the ranks of the data. It measures the strength of a monotonic (consistently increasing or decreasing, not necessarily linear) relationship and is robust to outliers and suitable for ordinal data.
aliases: Spearman's rho, rank correlation, rs
part_of: topic_correlation_regression
alternative_to: correlation
related: nonparametric_tests
phase: Analyze
:::
```formula
r_s = 1 − 6 Σ dᵢ² / ( n(n² − 1) )        (dᵢ = difference in ranks; no ties)
```
**Example:** ranking 8 suppliers by audit score and by complaint rate. If the rankings are almost reversed, r_s ≈ −0.9, meaning a strong monotonic negative association, even if the relationship is curved.

Use it for ordinal survey data, skewed data with outliers, and monotonic but non-linear relationships. Kendall's τ is a related rank measure.

<!-- ========================================================== REGRESSION -->
::: node simple_linear_regression
name: Simple Linear Regression
type: Tool
summary: Fitting a straight line ŷ = b₀ + b₁x to paired data by least squares, to quantify how a continuous response Y changes with one predictor X, test whether the slope differs from zero, and predict Y with stated uncertainty.
aliases: Linear regression, regression line, line of best fit, OLS
part_of: topic_correlation_regression
phase: Analyze, Improve
uses: least_squares_method, residual_analysis, coefficient_of_determination
related: correlation, multiple_linear_regression, y_equals_f_x, confidence_vs_prediction_intervals
bok: ASQ CSSBB VI.A.2 · IASSC 4.1
requires: correlation, least_squares_method
:::
```formula
Model: Y = β₀ + β₁X + ε,   ε ~ N(0, σ²) independent
b₁ = Sxy / Sxx = Σ(x − x̄)(y − ȳ) / Σ(x − x̄)²       b₀ = ȳ − b₁x̄
s = √( SSE / (n − 2) )        t(b₁) = b₁ / SE(b₁),   SE(b₁) = s / √Sxx
```
### Reading the output
- **Slope b₁:** the change in Y per unit increase in X. This is the effect size in natural units.
- **p-value of the slope:** is the relationship statistically significant?
- **R²:** the share of the variation explained. **s:** the typical prediction error (in Y units).
- **Residual plots:** are the assumptions OK? ([[residual_analysis]])

### Assumptions (LINE)
**L**inear relationship · **I**ndependent errors · **N**ormal errors · **E**qual variance of the errors.

### Pitfalls
Extrapolating beyond the range of X; treating correlation as causation; fitting a line to curved data (use [[nonlinear_regression|polynomial terms]]); influential outliers ([[influential_points]]).

{{example:correlation_regression}}

::: node least_squares_method
name: Method of Least Squares
type: Concept
summary: The estimation method that chooses regression coefficients to minimize the sum of squared residuals, SSE = Σ(yᵢ − ŷᵢ)². In matrix form b = (XᵀX)⁻¹Xᵀy. Under the Gauss-Markov conditions it gives the best linear unbiased estimates.
aliases: Ordinary least squares, OLS, normal equations
part_of: topic_correlation_regression
related: simple_linear_regression, multiple_linear_regression
:::
```formula
minimize  SSE = Σ (yᵢ − b₀ − b₁x₁ᵢ − … − bₖxₖᵢ)²       ⇒   b = (XᵀX)⁻¹ Xᵀ y
```
- Published by Legendre (1805) and developed by Gauss.
- **Gauss-Markov theorem:** if the errors have mean zero, constant variance and are uncorrelated, OLS gives the minimum-variance linear unbiased estimators (BLUE). Normality is needed only for exact t and F inference.
- Squaring gives large errors heavy weight, so **outliers have a strong pull**. Robust regression methods reduce this.

::: node residual_analysis
name: Residual Analysis
type: Tool
summary: Examining residuals (observed − fitted values) to check regression and ANOVA assumptions: plots versus fitted values, versus order and versus each X, plus a normal probability plot and histogram. Patterns reveal non-linearity, unequal variance, autocorrelation, outliers or missing variables.
aliases: Residual plots, four-in-one plot, model diagnostics, Durbin-Watson
part_of: topic_correlation_regression
phase: Analyze, Improve
related: test_assumptions, influential_points, data_transformation, doe_analysis_steps
bok: IASSC 4.1–4.2
requires: simple_linear_regression
:::
| Plot | Good pattern | Problem pattern → meaning → fix |
|---|---|---|
| Residuals vs fitted | Random band around 0 | **Funnel** → variance grows with level → transform Y (log); **curve** → missing quadratic term |
| Normal probability plot | Straight line | S-shape / curve → non-normal errors → transform or check outliers |
| Histogram | Roughly bell-shaped | Skew or bimodal → missing categorical X (mixture) |
| Residuals vs order | Random | Trend or cycles → time effect, drift, autocorrelation → add a time variable or block |
| Residuals vs each X (also omitted Xs) | Random | Pattern → a missing or mis-specified term |

**Standardized residuals** beyond ±2 to ±3 flag outliers. The **Durbin-Watson** statistic (≈ 2 means no autocorrelation; well below 2 means positive autocorrelation) tests serially correlated errors in time-ordered data.

::: node multiple_linear_regression
name: Multiple Linear Regression
type: Tool
summary: Modelling a continuous response as a linear function of two or more predictors, Y = β₀ + β₁X₁ + … + βₖXₖ + ε. It estimates each X's effect while holding the others constant, and tests overall and individual significance.
aliases: Multiple regression, MLR, multivariable regression
part_of: topic_correlation_regression
phase: Analyze, Improve
extends: simple_linear_regression
uses: least_squares_method, residual_analysis, model_selection
related: multicollinearity, design_of_experiments, anova_table
bok: ASQ CSSBB VI.A.2 · IASSC 4.2
requires: simple_linear_regression, residual_analysis
:::
### Output to read
1. **Overall F-test (ANOVA):** is any predictor useful?
2. **Coefficient t-tests:** which Xs matter, *given the others in the model*?
3. **Coefficients:** the effect of a one-unit change in Xⱼ **holding the other Xs constant**.
4. **R², adjusted R², predicted R², s.**
5. **VIFs** for [[multicollinearity]].
6. **Residual diagnostics.**

### Special terms
- **Categorical predictors** as dummy (0/1) variables, for example shift B = 1 vs A = 0.
- **Interactions** (X₁·X₂): the effect of X₁ depends on X₂.
- **Quadratic terms** (X²) for curvature. These are still "linear" regression, because the model is linear in the coefficients.

### Observational data vs DOE
Regression on happenstance data suffers from correlated Xs, a limited range and confounding. A [[design_of_experiments|designed experiment]] gives orthogonal, causal estimates.

{{example:multiple_regression}}

::: node multicollinearity
name: Multicollinearity
type: Concept
summary: High correlation among predictor variables in a regression. It inflates the standard errors of the coefficients, makes estimates unstable (even flipping their signs), and makes individual effects hard to separate. It is diagnosed with variance inflation factors (VIF).
aliases: Collinearity, VIF, variance inflation factor
part_of: topic_correlation_regression
related: multiple_linear_regression, principal_component_analysis, design_of_experiments
bok: IASSC 4.2
:::
```formula
VIFⱼ = 1 / (1 − Rⱼ²)        (Rⱼ² from regressing Xⱼ on all the other Xs)
```
| VIF | Interpretation |
|---|---|
| 1 | Uncorrelated with the other predictors |
| 1–5 | Moderate, usually acceptable |
| 5–10 | High: coefficients are unreliable |
| > 10 | Severe |

**Symptoms:** a significant overall F with no individually significant Xs; coefficients with "wrong" signs; big changes when a variable is added or removed.

**Remedies:** remove one of the correlated predictors, or combine them (an index, [[principal_component_analysis|PCA]]); centre the variables before forming interactions and squares; collect data over a wider, independent range; best of all, **run a DOE**, whose orthogonal design has VIF = 1 by construction.

::: node confidence_vs_prediction_intervals
name: Confidence vs Prediction Intervals (Regression)
type: Concept
summary: In regression, a confidence interval estimates the mean response at a given X. A prediction interval estimates the range for a single new observation at that X, and is always wider because it adds the individual scatter. Both widen as X moves away from its mean.
aliases: Prediction interval, PI, confidence band, prediction band
part_of: topic_correlation_regression
related: simple_linear_regression, confidence_interval, tolerance_design
bok: IASSC 4.2
:::
```formula
CI (mean at x₀):          ŷ₀ ± t_{α/2, n−2} · s · √( 1/n + (x₀ − x̄)²/Sxx )
PI (new value at x₀):     ŷ₀ ± t_{α/2, n−2} · s · √( 1 + 1/n + (x₀ − x̄)²/Sxx )
```
**Which one to use:** to set a process window so that **individual** parts meet specification, use the **prediction** interval. For example, choose the oven temperature range for which the 95% PI of coating thickness stays within the specifications. The CI is for the average.

::: node model_selection
name: Model Selection & Reduction
type: Concept
summary: Choosing which terms to keep in a regression or DOE model, balancing fit and simplicity with criteria such as adjusted R², predicted R², Mallows' Cp, AIC/BIC and p-values, using stepwise or best-subsets methods guided by subject-matter knowledge and the hierarchy principle.
aliases: Stepwise regression, best subsets, Mallows Cp, AIC, BIC, model reduction
part_of: topic_correlation_regression
related: multiple_linear_regression, coefficient_of_determination, doe_analysis_steps
:::
| Method / criterion | Idea |
|---|---|
| Backward elimination | Start with all the terms; remove the least significant one at a time |
| Forward selection / stepwise | Add the most significant term at each step (stepwise can also remove terms) |
| Best subsets | Evaluate all combinations; compare by criteria |
| Adjusted R² / predicted R² | Higher is better; predicted R² guards against over-fitting |
| Mallows' Cp | Good models have Cp ≈ p (number of terms + 1) with a small value |
| AIC / BIC | Lower is better; BIC penalizes complexity more strongly |

**Principles:** **parsimony** (the simplest adequate model); **hierarchy** (keep main effects that appear in significant interactions); validate on new data (hold-out or cross-validation); don't let automated stepwise selection replace process knowledge.

::: node logistic_regression
name: Logistic Regression
type: Tool
summary: Regression for a categorical response. Binary logistic regression models the log-odds of an event (defective, failure, churn) as a linear function of predictors, logit(p) = ln(p/(1 − p)) = β₀ + β₁x, fitted by maximum likelihood. Ordinal and nominal versions handle more categories.
aliases: Binary logistic regression, logit model, odds ratio, ordinal logistic, nominal logistic
part_of: topic_correlation_regression
phase: Analyze, Improve
related: simple_linear_regression, discrete_data, case_challenger_oring
bok: IASSC 4.2 · ASQ CSSBB VI.A
requires: simple_linear_regression, binomial_distribution
:::
```formula
p(x) = 1 / (1 + e^−(β₀ + β₁x))        Odds ratio for +1 unit of x = e^β₁
```
### Interpreting it
- **β₁ > 0:** the probability of the event increases with x. **e^β₁** is the multiplicative change in the odds per unit of x.
- Significance comes from Wald z-tests or likelihood-ratio (deviance) tests. Goodness of fit: Hosmer-Lemeshow, deviance, concordance.
- Predicted probabilities are bounded between 0 and 1, unlike a linear model on 0/1 data.

**Uses:** probability of a defective as a function of process settings; field-failure probability vs temperature or usage; customer churn vs service metrics; pass/fail DOE responses.

{{example:logistic_challenger}}

::: node nonlinear_regression
name: Polynomial & Nonlinear Regression
type: Tool
summary: Modelling curved relationships, either with polynomial terms (quadratic, cubic), which are still linear in the parameters, or with intrinsically nonlinear models (exponential, power, logistic growth) fitted iteratively. Transformations can sometimes linearize the relationship.
aliases: Quadratic regression, polynomial regression, curvilinear regression, nonlinear model
part_of: topic_correlation_regression
extends: simple_linear_regression
related: data_transformation, response_surface_methodology
bok: IASSC 4.2
phase: Analyze
:::
### Quadratic model and optimum
```formula
ŷ = b₀ + b₁x + b₂x²      stationary point: x* = −b₁ / (2b₂)   (maximum if b₂ < 0)
```
**Example:** yield vs reaction temperature: ŷ = −120 + 2.4x − 0.008x². The optimum is x* = 2.4/0.016 = **150 °C**, with a predicted yield of −120 + 360 − 180 = **60%**.

### Intrinsically nonlinear examples
Exponential decay y = a·e^(−kt) (sensor drift, cooling) · power law y = a·x^b · Michaelis-Menten · logistic growth. They are fitted by iterative least squares (Gauss-Newton), which needs good starting values.

**Cautions:** polynomials behave wildly outside the data range, so don't extrapolate. Keep the order low (quadratic is usually enough). For several Xs with curvature, use [[response_surface_methodology]].

::: node data_transformation
name: Data Transformation
type: Tool
summary: Applying a mathematical function (log, square root, reciprocal, Box-Cox, arcsine-square-root) to a variable to stabilize variance, achieve approximate normality or linearize a relationship, so that standard methods apply. Results are then interpreted or back-transformed carefully.
aliases: Transformations, log transform, square root transform, ladder of powers
part_of: topic_correlation_regression
uses: box_cox_transformation
related: residual_analysis, non_normal_capability, nonlinear_regression
phase: Measure, Analyze
:::
| Situation | Typical transformation |
|---|---|
| Right-skewed positive data; variance ∝ mean² | log(y) |
| Counts (Poisson); variance ∝ mean | √y (or √(y + 0.5)) |
| Proportions between 0 and 1 | arcsine √p, or logit |
| Rates / times where the reciprocal is natural | 1/y (for example time → speed) |
| Unknown | [[box_cox_transformation|Box-Cox]] chooses λ |

**Interpreting log models:** if ln(y) = b₀ + b₁x, a one-unit increase in x multiplies y by e^b₁, approximately a 100·b₁% change for small b₁.

**Back-transforming:** the back-transformed mean of logs is the **geometric mean** (≈ median), not the arithmetic mean. Transform **specification limits** consistently in capability work.

::: node influential_points
name: Outliers, Leverage & Influence (Regression)
type: Concept
summary: Regression diagnostics for unusual observations. Outliers have large residuals; high-leverage points have unusual X values; influential points (high Cook's distance or DFITS) change the fitted model substantially when removed.
aliases: Leverage, Cook's distance, DFITS, influential observations, hat values
part_of: topic_correlation_regression
related: outliers, residual_analysis, least_squares_method
:::
| Diagnostic | Flag if (rule of thumb) |
|---|---|
| Standardized / studentized residual | \|r\| > 2 (investigate), > 3 (strong) |
| Leverage hᵢᵢ | > 2p/n or 3p/n (p = number of coefficients) |
| Cook's distance Dᵢ | > 4/n (screening) or > 1 (strong) |
| DFITS | \|DFITS\| > 2√(p/n) |

**Handling:** check for data errors first. If the point is real, report fits with and without it, consider whether it belongs to the population being modelled, use robust regression, or collect more data in that region of X. One extreme point can create or destroy an apparent relationship (see the fourth dataset of [[correlation|Anscombe's quartet]]).

<!-- ======================================================== MULTIVARIATE -->
::: node multivariate_analysis
name: Multivariate Analysis (Overview)
type: Concept
summary: Statistical methods that analyze several variables simultaneously, to reduce dimensionality (PCA), uncover latent factors (factor analysis), classify (discriminant analysis), compare groups on multiple responses (MANOVA), find natural groupings (cluster analysis) or monitor correlated characteristics (Hotelling T²).
aliases: Multivariate statistics, multivariate tools
part_of: topic_multivariate
related: principal_component_analysis, factor_analysis, discriminant_analysis, manova, cluster_analysis, hotelling_t2_chart
bok: ASQ CSSBB VI.A.3
:::
| Goal | Technique |
|---|---|
| Summarize many correlated variables with a few components | [[principal_component_analysis|PCA]] |
| Explain correlations through hidden constructs | [[factor_analysis|Factor analysis]] |
| Assign items to known groups from many measurements | [[discriminant_analysis|Discriminant analysis]] (or logistic regression) |
| Compare group means on several responses at once | [[manova|MANOVA]] |
| Discover natural groups without labels | [[cluster_analysis|Cluster analysis]] |
| Monitor several correlated quality characteristics | [[hotelling_t2_chart|Hotelling T² chart]] |

**When LSS needs it:** many correlated CTQs (dimensions on one part), sensor-rich processes (hundreds of signals), customer survey data, and segmentation of products or customers.

::: node principal_component_analysis
name: Principal Component Analysis (PCA)
type: Tool
summary: A technique that transforms many correlated variables into a smaller set of uncorrelated principal components (linear combinations) that capture most of the total variance. It is used for dimensionality reduction, visualization and handling multicollinearity.
aliases: PCA, principal components
part_of: topic_multivariate
phase: Analyze
is_a: multivariate_analysis
related: factor_analysis, multicollinearity, hotelling_t2_chart
bok: ASQ CSSBB VI.A.3
:::
### Mechanics
1. Standardize the variables (use the correlation matrix) when their units or scales differ.
2. Compute the eigenvalues and eigenvectors of the correlation (or covariance) matrix.
3. **PC1** is the direction of maximum variance, **PC2** the next, orthogonal to PC1, and so on. The eigenvalue is the variance explained by that component.
4. Choose how many components to keep: the **scree plot** elbow, eigenvalue > 1 (Kaiser), or a cumulative variance of about 80–90%.
5. Interpret the **loadings** (weights) and plot the **scores** for each observation.

**Uses in LSS:** compress dozens of correlated sensor readings into 2–3 indices for SPC; visualize clusters of good and bad batches; replace collinear predictors in regression (principal components regression).

{{example:pca_example}}

::: node factor_analysis
name: Factor Analysis
type: Tool
summary: A technique that models observed variables as linear combinations of a few unobserved latent factors plus unique error. It explains the correlations among variables (for example survey items) by underlying constructs, often with rotation (varimax) for interpretability.
aliases: Exploratory factor analysis, EFA, latent factors, varimax rotation
part_of: topic_multivariate
is_a: multivariate_analysis
contrasts_with: principal_component_analysis
bok: ASQ CSSBB VI.A.3
phase: Analyze
:::
**PCA vs factor analysis:** PCA summarizes the **total variance** with components (data reduction). Factor analysis models the **shared (common) variance** as caused by latent factors (a measurement model).

**Example:** a 15-question customer survey reduces to three factors, *speed* (wait time, callback, delivery questions), *competence* (accuracy, knowledge) and *courtesy* (friendliness, respect). This lets the team build a [[ctq_tree]] from validated constructs instead of 15 noisy items.

**Steps:** check suitability (correlations, KMO statistic) → extract the factors → decide how many → rotate (varimax for uncorrelated factors, oblique for correlated ones) → name the factors from their loadings → compute the factor scores.

::: node discriminant_analysis
name: Discriminant Analysis
type: Tool
summary: A method that finds linear (or quadratic) combinations of measured variables that best separate observations into predefined groups, then uses them to classify new observations. Fisher introduced linear discriminant analysis in 1936.
aliases: LDA, linear discriminant analysis, Fisher discriminant
part_of: topic_multivariate
is_a: multivariate_analysis
developed_by: person_fisher
alternative_to: logistic_regression
bok: ASQ CSSBB VI.A.3
phase: Analyze
:::
**Historical note:** Fisher's 1936 paper on discriminant analysis used measurements of iris flowers (sepal and petal length and width) to separate three species. The "iris dataset" is still a standard teaching example.

**LSS uses:** classify parts as good or bad from several in-line measurements; assign incoming material lots to suppliers; predict which loan applications will default.

**Output:** discriminant functions, a classification (confusion) table with the % correctly classified (validate on new data), and posterior probabilities.

**Discriminant vs logistic regression:** LDA assumes multivariate normal predictors with equal covariance matrices. Logistic regression makes fewer assumptions and is often preferred in practice.

::: node manova
name: MANOVA (Multivariate Analysis of Variance)
type: Statistical Test
summary: An extension of ANOVA that tests whether group means differ on several correlated response variables simultaneously, using statistics such as Wilks' lambda, Pillai's trace, Hotelling-Lawley trace and Roy's largest root.
aliases: Multivariate ANOVA, Wilks lambda, Pillai trace
part_of: topic_multivariate
is_a: multivariate_analysis
extends: one_way_anova
bok: ASQ CSSBB VI.A.3
phase: Analyze
:::
**Example:** three suppliers' steel is compared on tensile strength, elongation and hardness together. Separate ANOVAs would inflate the Type I error and miss differences that exist only in combinations (for example a supplier with "normal" strength but an unusual strength-to-elongation balance).

**Statistics:** Pillai's trace is the most robust to assumption violations. Wilks' lambda is the most commonly reported.

**Assumptions:** multivariate normality, homogeneity of covariance matrices (Box's M test), independence.

If MANOVA is significant, follow up with univariate ANOVAs or discriminant analysis to see which responses drive the difference.

::: node cluster_analysis
name: Cluster Analysis
type: Tool
summary: Unsupervised techniques (hierarchical clustering with dendrograms, k-means) that group observations so that items in the same cluster are more similar to each other than to items in other clusters, based on a distance measure across several variables.
aliases: Clustering, k-means, hierarchical clustering, dendrogram, segmentation
part_of: topic_multivariate
is_a: multivariate_analysis
related: customer_segmentation, cellular_manufacturing
bok: ASQ CSSBB VI.A.3
phase: Analyze
:::
| Method | How | Notes |
|---|---|---|
| **Hierarchical (agglomerative)** | Start with every item alone; repeatedly merge the closest clusters; display a dendrogram | Linkage choice matters (Ward, complete, average) |
| **k-means** | Choose k; assign items to the nearest centroid; recompute; repeat | Needs k in advance (elbow / silhouette methods); sensitive to scaling and outliers |

**Always standardize the variables** with different units before clustering.

**LSS uses:** customer segmentation for VOC ([[customer_segmentation]]); grouping products with similar routings into **product families** for [[cellular_manufacturing|cells]] and value streams; grouping failure reports or service tickets by similarity.
