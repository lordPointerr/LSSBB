<!-- domain: statistics -->
# Statistics & Probability

<!-- ================================================= DESCRIPTIVE STATS -->
::: node population_vs_sample
name: Population vs Sample (Parameter vs Statistic)
type: Concept
summary: A population is the entire set of items of interest; a sample is the subset actually observed. Numbers describing populations are parameters (μ, σ, p, Greek letters); numbers computed from samples are statistics (x̄, s, p̂, Latin letters) that estimate them.
aliases: Parameter, statistic, population, sample, N vs n
part_of: topic_descriptive_stats
related: sampling_methods, descriptive_vs_inferential, standard_error
bok: ASQ CSSBB V.D.1 · IASSC 2.2
:::
| Quantity | Population (parameter) | Sample (statistic) |
|---|---|---|
| Size | N | n |
| Mean | μ | x̄ |
| Standard deviation | σ | s |
| Variance | σ² | s² |
| Proportion | p (or π) | p̂ |
| Correlation | ρ | r |

**Process populations:** in Six Sigma, the "population" is often a **process** that keeps producing: all past and future output. It is infinite and possibly changing, which is why stability over time ([[process_stability]]) matters before predicting anything.

::: node descriptive_vs_inferential
name: Descriptive vs Inferential Statistics
type: Concept
summary: Descriptive statistics summarize and display the data at hand (centre, spread, shape). Inferential statistics use sample data to draw conclusions about a population or process, with quantified uncertainty (confidence intervals, hypothesis tests).
aliases: Descriptive statistics, inferential statistics, enumerative vs analytic study
part_of: topic_descriptive_stats
related: hypothesis_testing, confidence_interval, population_vs_sample
bok: ASQ CSSBB V.D.2
:::
- **Descriptive:** mean, median, standard deviation, histograms, box plots. They describe exactly what was observed.
- **Inferential:** "Is the new process faster?", "What is the true defect rate?". These need probability models, sampling and uncertainty ([[confidence_interval]], [[hypothesis_testing]]).

**Deming's distinction:**
- **Enumerative studies** ask about a fixed, existing population (this lot of 10,000 parts). Sampling theory applies directly.
- **Analytic studies** ask about the **cause system** that will produce future output (the process). Here prediction requires stability and subject-matter knowledge, and graphical, time-ordered analysis ([[control_chart|control charts]]) is essential.

Most Six Sigma questions are analytic.

::: node mean
name: Mean (Arithmetic Average)
type: Metric
summary: The sum of the values divided by their number (x̄ = Σxᵢ / n). It is the most common measure of central tendency, efficient for symmetric data but sensitive to outliers and skew.
aliases: Average, arithmetic mean, x-bar, mu
part_of: topic_descriptive_stats
contrasts_with: median
related: standard_deviation, t_distribution, central_limit_theorem
bok: ASQ CSSBB V.D.2 · IASSC 2.2
phase: Measure
:::
```formula
x̄ = (Σ xᵢ) / n          μ = (Σ xᵢ) / N
Weighted mean = Σ wᵢxᵢ / Σ wᵢ          Geometric mean = (Π xᵢ)^(1/n)
```
**Example:** handle times (min) of 4.1, 5.0, 5.3, 6.2 and 21.0 give a mean of **8.32**, but the median is 5.3. A single 21-minute call drags the mean far from the typical value.

**Variants:** a **trimmed mean** (drop the top and bottom x%) is robust to outliers. A **geometric mean** is right for averaging growth rates or ratios ([[normalized_yield]] is a geometric mean of yields).

::: node median
name: Median
type: Metric
summary: The middle value of ordered data (the 50th percentile). It is robust to outliers and skew, which makes it the preferred centre for skewed data such as cycle times, waiting times and incomes.
aliases: 50th percentile, Q2, middle value
part_of: topic_descriptive_stats
contrasts_with: mean
related: quartiles_iqr, moods_median_test, run_chart
phase: Measure
:::
**Computing it:** sort the data. If n is odd, the median is the middle value. If n is even, it is the average of the two middle values.

**Example:** 4.1, 5.0, 5.3, 6.2, 21.0 gives a median of **5.3**.

**Mean vs median as a skew indicator:** right-skewed data (long upper tail) have mean > median. Left-skewed data have mean < median.

**Used in:** [[run_chart|run charts]] (centre line), [[box_plot|box plots]], nonparametric tests ([[moods_median_test]], [[wilcoxon_signed_rank_test]]), and service-level reporting ("median wait 12 minutes").

::: node mode
name: Mode
type: Metric
summary: The most frequently occurring value or category. It is the only measure of centre for nominal data, and several modes suggest the data come from a mixture of processes.
aliases: Modal value
part_of: topic_descriptive_stats
related: histogram
phase: Measure
:::
- For nominal data, it is the most common category (for example the most common defect type).
- A **bimodal** histogram (two peaks) often signals two populations mixed together: two machines, two shifts, two suppliers. [[stratification|Stratify]] the data.

::: node range_stat
name: Range
type: Metric
summary: The difference between the largest and smallest values, R = max − min. It is a simple measure of spread used in range control charts and the R̄/d₂ estimate of σ for small subgroups, but sensitive to extremes and inefficient for large samples.
aliases: Range, R, max minus min
part_of: topic_descriptive_stats
related: xbar_r_chart, control_chart_constants, standard_deviation
phase: Measure
:::
```formula
R = x_max − x_min          σ̂ = R̄ / d₂     (d₂ = 2.326 for n = 5)
```
The range works well for small subgroups (n ≤ about 8–10), which is why the [[xbar_r_chart|X̄-R chart]] uses it. For larger n, use the standard deviation ([[xbar_s_chart|X̄-S]]), which uses all the data.

::: node variance
name: Variance
type: Metric
summary: The average squared deviation from the mean, σ² = Σ(x − μ)²/N for a population and s² = Σ(x − x̄)²/(n − 1) for a sample. Variances of independent sources add, which is the basis of variance components, tolerance stack-up and ANOVA.
aliases: s squared, sigma squared, mean square
part_of: topic_descriptive_stats
related: standard_deviation, variance_components, one_way_anova, tolerance_stackup
bok: ASQ CSSBB V.D.2
requires: mean
phase: Measure
:::
```formula
s² = Σ (xᵢ − x̄)² / (n − 1)          (computational form: [Σxᵢ² − (Σxᵢ)²/n] / (n − 1))
Independent X, Y:   Var(X ± Y) = Var(X) + Var(Y)
Var(aX + b) = a² Var(X)
```
**Why n − 1 (Bessel's correction)?** Deviations are measured from x̄, which is itself fitted to the data, so the squared deviations are slightly too small. Dividing by n − 1 makes s² an unbiased estimator of σ² (one [[degrees_of_freedom|degree of freedom]] is used up estimating the mean).

**Additivity is everywhere in LSS:**
- σ²_observed = σ²_process + σ²_measurement ([[gage_rr]]);
- the ANOVA partition SS_total = SS_between + SS_within ([[one_way_anova]]);
- the RSS tolerance stack, σ_assembly = √Σσᵢ² ([[tolerance_stackup]]).

Standard deviations do **not** add.

::: node standard_deviation
name: Standard Deviation
type: Metric
summary: The square root of the variance. It measures typical distance from the mean in the original units, and is the fundamental unit of spread in Six Sigma (σ, "sigma").
aliases: SD, s, sigma, σ, standard deviation
part_of: topic_descriptive_stats
related: variance, empirical_rule, coefficient_of_variation, within_vs_overall_sigma
bok: ASQ CSSBB V.D.2 · IASSC 2.2
requires: variance, mean
phase: Measure
:::
```formula
s = √[ Σ (xᵢ − x̄)² / (n − 1) ]
```
- Same units as the data (minutes, mm).
- For roughly normal data, about 68% of values lie within ±1s, 95% within ±2s and 99.7% within ±3s ([[empirical_rule]]).
- In SPC and capability work, distinguish σ estimated **within subgroups** (short-term) from the **overall** sample s (long-term) ([[within_vs_overall_sigma]]).

{{example:descriptive_stats_handle_time}}

::: node coefficient_of_variation
name: Coefficient of Variation (CV)
type: Metric
summary: The standard deviation expressed as a percentage of the mean, CV = s ÷ x̄ × 100%. It allows variability to be compared across measures with different units or magnitudes (ratio-scale data only).
aliases: CV, relative standard deviation, RSD
part_of: topic_descriptive_stats
uses: standard_deviation, mean
requires: standard_deviation
phase: Measure
:::
**Example:** process A (bolts) has x̄ = 10 mm and s = 0.05 mm, so CV = 0.5%. Process B (shafts) has x̄ = 500 mm and s = 1.5 mm, so CV = 0.3%. B is relatively more consistent despite its larger s.

CV is also used in queueing (Ca, Cs in Kingman's formula, see [[littles_law]]) and in lab precision reporting. Do not use it for interval data (°C) or when the mean is near zero.

::: node quartiles_iqr
name: Quartiles, Percentiles & Interquartile Range
type: Metric
summary: Quartiles split ordered data into four equal parts (Q1 = 25th, Q2 = median, Q3 = 75th percentile). The interquartile range IQR = Q3 − Q1 is a robust measure of spread, used in box plots and the 1.5×IQR outlier rule.
aliases: Q1, Q3, IQR, percentile, five-number summary, fences
part_of: topic_descriptive_stats
related: box_plot, median, outliers
phase: Measure
:::
```formula
IQR = Q3 − Q1          Outlier fences: Q1 − 1.5·IQR and Q3 + 1.5·IQR   (extreme: 3·IQR)
Five-number summary: min, Q1, median, Q3, max
```
**Note:** software uses different interpolation rules for quartiles, so small differences between Excel, Minitab and Python are normal.

**Example:** Q1 = 5.2 min and Q3 = 9.8 min give IQR = 4.6 min. The upper fence is 9.8 + 6.9 = 16.7 min, so a 21-minute call is flagged as a potential outlier, to be investigated rather than deleted.

::: node skewness
name: Skewness
type: Metric
summary: A measure of a distribution's asymmetry. Positive (right) skew has a long upper tail and mean > median; negative (left) skew has a long lower tail. Many time-based and bounded process characteristics are right-skewed.
aliases: Skew, asymmetry
part_of: topic_descriptive_stats
related: kurtosis, non_normal_capability, lognormal_distribution, median
phase: Measure
:::
```formula
g₁ = [n / ((n − 1)(n − 2))] · Σ ((xᵢ − x̄)/s)³        (normal ≈ 0)
```
- Right-skewed examples: cycle times, waiting times, repair times, impurity levels, flatness, runout.
- Left-skewed examples: strength near a material maximum, test scores with a ceiling.
- Rough guide: |g₁| < 0.5 is fairly symmetric; 0.5–1 moderately skewed; > 1 highly skewed (these are guidelines, not tests).

**Consequence:** normal-based capability and limits misstate the tail probabilities. Use [[non_normal_capability]] methods or [[data_transformation|transformations]].

::: node kurtosis
name: Kurtosis
type: Metric
summary: A measure of the tailedness of a distribution relative to the normal. Excess kurtosis > 0 means heavy tails and more extreme values (leptokurtic); < 0 means light tails (platykurtic, such as the uniform distribution at −1.2).
aliases: Excess kurtosis, tailedness, leptokurtic, platykurtic
part_of: topic_descriptive_stats
related: skewness, normality_tests
phase: Measure
:::
- **Normal:** kurtosis 3, excess 0. **Uniform:** excess −1.2. **Laplace:** excess +3. **t with 5 df:** excess +6.
- **Process meaning:** heavy tails (positive excess) mean more extreme values than a normal model predicts, so PPM beyond specifications is underestimated. Light tails, a flat top and negative excess may indicate a mixture of shifted processes, or data that were sorted or truncated.

::: node outliers
name: Outliers
type: Concept
summary: Observations that lie unusually far from the rest of the data. They may be errors (measurement, data entry), special causes worth learning from, or legitimate extremes of a skewed process. Investigate them; never delete them blindly.
aliases: Outlier, extreme value, Grubbs test
part_of: topic_descriptive_stats
related: quartiles_iqr, box_plot, influential_points, special_cause_variation, data_integrity
:::
### Detection
Box-plot fences (1.5 × IQR) · |z| > 3 for roughly normal data · control charts (points beyond the limits) · Grubbs' test (one outlier in normal data) · residual analysis in regression (standardized residual > 2–3, Cook's distance; see [[influential_points]]).

### Handling them
1. **Verify** the value: a typo, wrong units, a gage error?
2. If it is an **error**, correct it if possible; otherwise exclude it, documenting the reason.
3. If it is **real**, it is a special cause. Learn from it: it may be the most valuable data point.
4. If the process is naturally skewed, it may not be an outlier at all. Use the right distribution.
5. Report results **with and without** questionable points if they change the conclusions, or use robust statistics (median, IQR, nonparametric tests).

::: node degrees_of_freedom
name: Degrees of Freedom (df)
type: Concept
summary: The number of independent pieces of information available to estimate a quantity after constraints (such as estimated means) are accounted for. Examples are n − 1 for a sample variance, (r − 1)(c − 1) for a contingency table, and the partitioned df in ANOVA.
aliases: df, DF, degrees of freedom
part_of: topic_descriptive_stats
related: t_distribution, chi_square_distribution, f_distribution, anova_table
:::
| Situation | df |
|---|---|
| Sample variance / one-sample t | n − 1 |
| Two-sample pooled t | n₁ + n₂ − 2 (Welch: fractional) |
| One-way ANOVA, k groups, N total | between k − 1; within N − k; total N − 1 |
| Simple regression | regression 1; error n − 2 |
| χ² contingency table r × c | (r − 1)(c − 1) |
| χ² goodness of fit with k categories, m estimated parameters | k − 1 − m |

**Intuition:** with n = 5 deviations from x̄, once you know 4 of them the 5th is fixed (they must sum to zero), so only 4 are free.

<!-- =================================================== GRAPHICAL METHODS -->
::: node histogram
name: Histogram
type: Chart
summary: A bar chart of the frequency of continuous data falling into consecutive intervals (bins). It shows the shape, centre, spread and unusual patterns (skew, bimodality, truncation, outliers) of a distribution, often with the specification limits drawn on it.
aliases: Frequency distribution, frequency histogram
part_of: topic_graphical_methods
phase: Measure, Analyze
is_a: seven_basic_quality_tools
related: box_plot, normal_probability_plot, process_capability, check_sheet
bok: ASQ CSSBB V.D.3 · IASSC 2.2
:::
### Shapes and what they suggest
| Shape | Possible meaning |
|---|---|
| Bell-shaped, symmetric | Common-cause process, approximately normal |
| Right-skewed (long upper tail) | Natural lower bound (time, roundness), lognormal / Weibull |
| **Bimodal** (two peaks) | Mixture: two machines, shifts, suppliers. Stratify |
| **Plateau** (flat top) | Mixture of several shifted processes, or drift |
| **Comb** (alternating high/low bars) | Rounding or measurement resolution, or poor bin width |
| **Truncated / cliff edge at a spec limit** | Sorting or inspection removed parts, or data "flinching" at the limit |
| **Isolated island** | Outliers or a special cause |

**Tips:** use at least 50–100 data points; choose about √n bins (or Sturges: 1 + 3.3·log₁₀ n); draw the LSL, USL and target; remember a histogram hides **time order**, so pair it with a run or control chart.

{{example:histogram_boxplot}}

::: node box_plot
name: Box Plot (Box-and-Whisker)
type: Chart
summary: A compact graphic of the five-number summary: the box spans Q1–Q3 with a line at the median, whiskers extend to the most extreme points within 1.5 × IQR, and points beyond are plotted as potential outliers. It is excellent for comparing groups.
aliases: Box and whisker plot, boxplot, Tukey box plot
part_of: topic_graphical_methods
phase: Measure, Analyze
uses: quartiles_iqr
related: histogram, one_way_anova, stratification, dot_plot
bok: ASQ CSSBB V.D.3
:::
Introduced by John Tukey in exploratory data analysis (1970s).

**Strengths:** side-by-side comparison of many groups (by shift, machine, supplier), showing differences in centre, spread, skew and outliers at a glance. This is the natural graph before [[one_way_anova|ANOVA]] or [[kruskal_wallis_test|Kruskal-Wallis]].

**Limitations:** it hides multimodality and sample size. Add the individual points ([[dot_plot]]) when n is small (< 20 per group).

::: node dot_plot
name: Dot Plot / Individual Value Plot
type: Chart
summary: A plot showing each data value as a dot along a scale, optionally grouped by category. It is ideal for small samples because it shows every observation, including clusters, gaps and outliers.
aliases: Dotplot, individual value plot, strip plot
part_of: topic_graphical_methods
phase: Measure, Analyze
related: box_plot, histogram
:::
Use it for small datasets (n < 30 per group) and for comparing groups in t-tests and ANOVA, where box plots can mislead. Stacked dots on a common axis show the distribution shape without arbitrary bins.

::: node stem_and_leaf
name: Stem-and-Leaf Plot
type: Chart
summary: A text-based display that splits each number into a stem (leading digits) and a leaf (last digit). It shows the distribution's shape like a histogram while preserving the actual data values.
aliases: Stemplot, stem and leaf
part_of: topic_graphical_methods
related: histogram, dot_plot
phase: Measure
:::
**Example: call handle times (minutes, one decimal)**
```text
 4 | 1 5 8
 5 | 0 0 3 6 9
 6 | 2 2 4 7
 7 | 1 8
 8 | 3
...
21 | 0          ← the outlier stands out
```
Quick to draw by hand at the gemba; Tukey popularized it.

::: node run_chart
name: Run Chart
type: Chart
summary: A time-ordered plot of individual values or summaries with the median as the centre line. Run rules (shifts, trends, too few or too many runs, astronomical points) detect non-random patterns without needing control limits.
aliases: Run chart, run sequence plot, line chart with median
part_of: topic_graphical_methods
phase: Measure, Improve, Control
uses: median, runs_test
related: control_chart, time_series_plot
bok: ASQ CSSBB V.D.3
:::
### Run chart rules (common healthcare-improvement set)
1. **Shift:** 6 or more consecutive points all above or all below the median (points on the median are skipped).
2. **Trend:** 5 or more consecutive points all increasing or all decreasing.
3. **Too few or too many runs:** a run is a series of points on one side of the median. Compare the number of runs with a table (or the [[runs_test]]). Too few means clustering or shifts; too many means oscillation or sampled mixtures.
4. **Astronomical point:** an obviously extreme value (judgment).

**When to use it:** at the start of a project (little data, no stable baseline yet), for quick before/after views, and with stakeholders who are new to control charts. With 20+ points from a stable period, upgrade to a [[control_chart]].

{{example:run_chart_example}}

::: node scatter_diagram
name: Scatter Diagram
type: Chart
summary: A plot of paired data (X, Y) as points, used to see whether and how two variables are related (positive, negative, none, curved, clustered). It is one of the seven basic quality tools and the visual basis of correlation and regression.
aliases: Scatter plot, scattergram, XY plot
part_of: topic_graphical_methods
phase: Analyze
is_a: seven_basic_quality_tools
related: correlation, simple_linear_regression, correlation_vs_causation, stratification
bok: ASQ CSSBB VI.A
:::
**Patterns:** strong or weak positive · strong or weak negative · none · curvilinear (correlation underestimates the relationship) · clusters (a hidden categorical variable, so stratify by colour) · outliers or influential points · fan shape (variance grows with X).

**Tips:** put the suspected cause (X) on the horizontal axis and the effect (Y) on the vertical; use the same time window for both; colour points by shift or machine; remember that correlation is not causation ([[correlation_vs_causation]]).

**Real example:** the most famous scatter plot that was *not* drawn in time is O-ring damage vs launch temperature for all previous Space Shuttle flights, including the flights without damage ([[case_challenger_oring]]).

::: node normal_probability_plot
name: Normal Probability Plot
type: Chart
summary: A plot of ordered data against the quantiles expected under a normal distribution. Normal data fall on a straight line; curvature reveals skew, S-shapes reveal heavy or light tails, and kinks reveal mixtures. It is also used to spot active effects in DOE.
aliases: Normal plot, probability plot, Q-Q plot, NPP
part_of: topic_graphical_methods
phase: Measure, Analyze
related: normality_tests, anderson_darling_test, normal_plot_of_effects, normal_distribution
bok: ASQ CSSBB V.D.3
:::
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

**Bonus:** the 50th percentile on the plot estimates μ, and the distance from the 50th to the 84th percentile estimates σ. Software adds a formal test, usually [[anderson_darling_test|Anderson-Darling]]. Other distributions (Weibull, lognormal) have their own probability plots for [[non_normal_capability]] and [[weibull_analysis]].

::: node time_series_plot
name: Time Series Plot
type: Chart
summary: A plot of data in time order, used to reveal trends, seasonality, cycles, shifts and autocorrelation. It is the simplest and most important graph for process data.
aliases: Time plot, line chart, trend chart
part_of: topic_graphical_methods
phase: Measure, Analyze, Control
related: run_chart, control_chart
:::
**Always plot process data in time order before any other analysis.** Histograms and summary statistics hide time-related behaviour such as shifts after maintenance, Monday effects, seasonal demand or gradual tool wear. Add a median line ([[run_chart]]) or control limits ([[control_chart]]) to judge stability. Autocorrelated data (each value depends on the previous one, as in chemical processes) need special charts or models.

::: node pareto_chart
name: Pareto Chart
type: Chart
summary: A bar chart of categories (defect types, causes, complaint reasons) sorted from largest to smallest, usually with a cumulative-percentage line. It separates the "vital few" categories that account for most of the problem from the "useful many".
aliases: Pareto diagram, Pareto analysis, 80/20 rule, Pareto principle, vital few
part_of: topic_graphical_methods
phase: Define, Measure, Analyze, Control
is_a: seven_basic_quality_tools
developed_by: person_juran, person_pareto
uses: check_sheet
related: stratification, project_scope, juran_trilogy
bok: ASQ CSSBB V.D.3 · IASSC 1.2
:::
### Building one
1. Collect categorized data over a representative period ([[check_sheet]]).
2. Sort the categories in descending order of frequency (or cost). Put "Other" last, whatever its size.
3. Draw the bars and add the cumulative percentage line.
4. Identify the vital few (often the categories up to about 70–80% cumulative).

### Make it more powerful
- **Weight by impact:** a cost-weighted Pareto can reverse the order. Rare but expensive defects may matter more.
- **Drill down (stratified Pareto):** the top category is split again by machine or customer (a Pareto of the Pareto).
- **Before/after Paretos** on the same scale show the effect of an improvement.

**The principle:** Juran's "vital few and trivial (useful) many", named after [[person_pareto|Vilfredo Pareto]]'s observations on the concentration of wealth. "80/20" is a rule of thumb, not a law; the split can be 60/40 or 95/5. A flat Pareto (no dominant category) suggests a common cause behind everything, or poor categories.

{{example:pareto_complaints}}

<!-- ======================================================= PROBABILITY -->
::: node probability_basics
name: Probability Basics
type: Concept
summary: Probability measures the likelihood of an event on a scale from 0 (impossible) to 1 (certain). Key ideas are the sample space, events, complements, and classical, empirical and subjective probabilities.
aliases: Probability, sample space, event, complement rule
part_of: topic_probability
related: addition_rule, multiplication_rule, conditional_probability
bok: ASQ CSSBB V.E.1
:::
- **Sample space (S):** all possible outcomes. For example {0, 1, 2, … defects}.
- **Event:** a subset of outcomes. For example "at least one defect".
- **Complement:** P(not A) = 1 − P(A). Example: P(at least one defect) = 1 − P(zero defects).
- **Classical probability:** equally likely outcomes, so P = favourable ÷ total (dice, cards).
- **Empirical (relative frequency):** P ≈ count ÷ trials. For example 37 late deliveries in 1,000 gives 0.037.
- **Subjective:** expert judgment, as in FMEA occurrence estimates or Delphi.

**Example:** a process makes 2% defective units. P(a unit is good) = 0.98. P(all 10 units in a box are good) = 0.98¹⁰ = 0.817 (by the [[multiplication_rule]], assuming independence). P(at least one defective in the box) = 1 − 0.817 = **0.183**.

::: node addition_rule
name: Addition Rule of Probability
type: Concept
summary: The probability that A or B occurs is P(A ∪ B) = P(A) + P(B) − P(A ∩ B). For mutually exclusive events (which cannot occur together) it reduces to P(A) + P(B).
aliases: Union rule, OR rule, mutually exclusive events
part_of: topic_probability
related: multiplication_rule, probability_basics
:::
```formula
P(A or B) = P(A) + P(B) − P(A and B)
Mutually exclusive:  P(A or B) = P(A) + P(B)
```
**Example:** in a lot, 5% of units have a scratch (A), 3% a dent (B) and 1% both. P(scratch or dent) = 0.05 + 0.03 − 0.01 = **0.07**. Forgetting to subtract the overlap would double-count the 1% that have both.

::: node multiplication_rule
name: Multiplication Rule & Independence
type: Concept
summary: The probability that both A and B occur is P(A ∩ B) = P(A) · P(B | A). If A and B are independent, it reduces to P(A) · P(B). This underlies rolled throughput yield, series reliability and redundancy.
aliases: AND rule, independence, joint probability, independent events
part_of: topic_probability
related: rolled_throughput_yield, reliability_block_diagram, conditional_probability
:::
```formula
P(A and B) = P(A) × P(B | A)          Independent:  P(A and B) = P(A) × P(B)
```
**Examples**
- **RTY:** three independent steps with yields 0.95, 0.90 and 0.98 give P(a unit passes all three) = 0.95 × 0.90 × 0.98 = **0.838** ([[rolled_throughput_yield]]).
- **Series reliability:** a system works only if both components work. R = 0.99 × 0.98 = 0.970.
- **Redundancy:** two independent pumps, each failing with probability 0.05. P(both fail) = 0.05² = 0.0025.
- **Dependent events:** drawing 2 parts without replacement from 10 that include 2 defectives. P(both defective) = (2/10) × (1/9) = 0.022.

::: node conditional_probability
name: Conditional Probability
type: Concept
summary: The probability of A given that B has occurred, P(A | B) = P(A ∩ B) ÷ P(B). It is computed from contingency tables and is central to inspection error rates, diagnostic tests and Bayes' theorem.
aliases: Conditional probability, P(A|B), contingency table probability
part_of: topic_probability
related: bayes_theorem, contingency_table, chi_square_test_of_independence
requires: probability_basics
:::
**Example: defects by shift (1,000 units)**
| | Defective | Good | Total |
|---|---|---|---|
| Day | 12 | 588 | 600 |
| Night | 28 | 372 | 400 |
| Total | 40 | 960 | 1,000 |

- P(defective) = 40/1,000 = 0.040.
- P(defective | night) = 28/400 = **0.070**, and P(defective | day) = 12/600 = 0.020.
- P(night | defective) = 28/40 = **0.70**. Seventy percent of the defectives come from the night shift, which produces only 40% of the volume.

Whether this difference is statistically significant is tested with a [[chi_square_test_of_independence|χ² test]] or a [[two_proportion_test|two-proportion test]].

::: node bayes_theorem
name: Bayes' Theorem
type: Concept
summary: The rule for updating probabilities with new evidence, P(A | B) = P(B | A) · P(A) ÷ P(B). In quality work it shows why, when defects are rare, most items flagged by an imperfect inspection can be good.
aliases: Bayes rule, Bayesian updating, posterior probability, positive predictive value
part_of: topic_probability
uses: conditional_probability
related: attribute_agreement_analysis, measurement_error_impact
requires: conditional_probability
:::
```formula
P(A | B) = P(B | A) · P(A) / P(B),     P(B) = P(B | A)P(A) + P(B | not A)P(not A)
```
**Why it matters:** in a process with very few defects, even a good inspection produces many false alarms relative to the true detections. People routinely overestimate P(defective | flagged), a mistake known as base-rate neglect.

{{example:bayes_inspection}}

::: node permutations_combinations
name: Permutations & Combinations
type: Concept
summary: Counting rules. Permutations count ordered arrangements (nPr = n! ÷ (n − r)!); combinations count unordered selections (nCr = n! ÷ (r!(n − r)!)). They are used in binomial and hypergeometric probabilities and to count experimental runs.
aliases: Combinations, permutations, nCr, nPr, factorial, counting rules
part_of: topic_probability
related: binomial_distribution, hypergeometric_distribution
:::
```formula
n! = n × (n − 1) × … × 1       nPr = n! / (n − r)!       nCr = n! / ( r! (n − r)! )
```
**Examples**
- Ways to sequence 5 jobs on a machine: 5! = **120**.
- Ways to pick 3 factors (order irrelevant) out of 7 candidates: 7C3 = **35**.
- Ways to choose the first, second and third inspector from 6 people: 6P3 = **120**.
- In a 2⁷ factorial design, the number of two-factor interactions is 7C2 = **21**.

::: node expected_value
name: Expected Value
type: Concept
summary: The long-run average outcome of a random variable, E[X] = Σ x·p(x) (or ∫ x f(x) dx). It is used for expected costs, decision analysis and risk, along with the rules E[aX + b] = aE[X] + b and Var(aX + b) = a²Var(X).
aliases: Expectation, mean of a random variable, E[X]
part_of: topic_probability
related: variance, cost_benefit_analysis, risk_analysis_mitigation
:::
**Example: expected warranty cost per unit**
| Outcome | Cost | Probability |
|---|---|---|
| No failure | $0 | 0.95 |
| Minor repair | $40 | 0.04 |
| Replacement | $300 | 0.01 |

E[cost] = 0 × 0.95 + 40 × 0.04 + 300 × 0.01 = **$4.60 per unit**. On 200,000 units that is $920,000 a year, a quantified [[copq|COPQ]] figure to compare against the cost of a design fix.

<!-- ===================================================== DISTRIBUTIONS -->
::: node probability_distributions
name: Probability Distributions (Overview)
type: Concept
summary: Mathematical models describing how the values of a random variable are distributed. Discrete distributions (binomial, Poisson, hypergeometric, geometric) model counts; continuous distributions (normal, lognormal, exponential, Weibull, uniform, t, χ², F) model measurements and test statistics.
aliases: Distributions, PDF, PMF, CDF, probability density function
part_of: topic_distributions
related: normal_distribution, binomial_distribution, poisson_distribution, weibull_distribution
bok: ASQ CSSBB V.E.2 · IASSC 2.2
requires: probability_basics
:::
### Vocabulary
- **PMF** (discrete): P(X = x). **PDF** (continuous): a density f(x), where area under the curve = probability. **CDF:** F(x) = P(X ≤ x).
- Parameters define a member of a family: (μ, σ) for the normal, λ for the Poisson, (β, η) for the Weibull.

### Which distribution when?
| Distribution | Models | Typical LSS use |
|---|---|---|
| [[normal_distribution|Normal]] | Sums of many small effects | Dimensions, weights, averages, capability |
| [[binomial_distribution|Binomial]] | Number of defectives in n trials | p/np charts, sampling plans, proportions |
| [[poisson_distribution|Poisson]] | Counts of events in an interval | Defects per unit, c/u charts, arrivals |
| [[hypergeometric_distribution|Hypergeometric]] | Defectives in a sample without replacement | Acceptance sampling from small lots |
| [[geometric_distribution|Geometric]] | Trials until the first event | g charts for rare events |
| [[exponential_distribution|Exponential]] | Time between random events | Constant failure rate, inter-arrival times |
| [[lognormal_distribution|Lognormal]] | Products of many effects | Repair times, cycle times, particle size |
| [[weibull_distribution|Weibull]] | Time to failure (flexible shape) | Reliability, non-normal capability |
| [[uniform_distribution|Uniform]] | Equal likelihood over a range | Rounding error, simulation inputs |
| [[t_distribution|t]], [[chi_square_distribution|χ²]], [[f_distribution|F]] | Sampling distributions of statistics | Hypothesis tests, confidence intervals, ANOVA |

{{example:distributions_gallery}}

::: node normal_distribution
name: Normal Distribution
type: Distribution
summary: The symmetric, bell-shaped continuous distribution defined by its mean μ and standard deviation σ. It arises when many small independent effects add up (central limit theorem) and is the basis of most capability indices, control limits and parametric tests.
aliases: Gaussian distribution, bell curve, normal curve
part_of: topic_distributions
related: standard_normal_z, empirical_rule, central_limit_theorem, normality_tests
bok: ASQ CSSBB V.E.2 · IASSC 2.2
requires: probability_distributions, standard_deviation
:::
```formula
f(x) = 1/(σ√(2π)) · exp( −(x − μ)² / (2σ²) )        mean = median = mode = μ
```
**Properties:** symmetric; defined completely by μ and σ; the tails extend infinitely but thin out fast; a linear function of a normal is normal; sums of independent normals are normal.

**Where it fits (and where not):** dimensions, fill weights and averages of subgroups often fit well. Cycle times, counts, bounded characteristics and failure times often do **not**. Check with a [[normal_probability_plot]] or [[normality_tests]].

{{example:normal_probabilities}}

::: node standard_normal_z
name: Standard Normal Distribution & Z-Scores
type: Distribution
summary: The normal distribution with mean 0 and standard deviation 1. Any normal value converts to a Z-score, Z = (x − μ)/σ, the number of standard deviations from the mean, which allows probabilities to be read from one table (Φ).
aliases: Z distribution, Z-score, Z table, standard score, Phi
part_of: topic_distributions
is_a: normal_distribution
related: z_bench, sigma_level, one_sample_z_test
requires: normal_distribution
:::
```formula
Z = (x − μ) / σ            P(X ≤ x) = Φ(Z)
```
| Z | Φ(Z) | Two-sided tail area |
|---|---|---|
| 1.000 | 0.8413 | 0.3173 |
| 1.645 | 0.9500 | 0.1000 |
| 1.960 | 0.9750 | 0.0500 |
| 2.576 | 0.9950 | 0.0100 |
| 3.000 | 0.99865 | 0.0027 |
| 4.500 | 0.9999966 | (one-sided 3.4 ppm) |

**Example:** USL = 50.0, μ = 48.5, σ = 0.6 gives Z_USL = 2.5, so P(X > USL) = 1 − Φ(2.5) = **0.0062** (6,210 ppm).

::: node empirical_rule
name: Empirical Rule (68-95-99.7)
type: Concept
summary: For a normal distribution, about 68.27% of values lie within ±1σ of the mean, 95.45% within ±2σ and 99.73% within ±3σ. Chebyshev's inequality gives distribution-free minimums (at least 75% within ±2σ, 89% within ±3σ).
aliases: 68-95-99.7 rule, three-sigma rule, Chebyshev's theorem
part_of: topic_distributions
uses: normal_distribution
related: control_limits, standard_deviation
requires: normal_distribution
:::
| Range | Normal | Chebyshev (any distribution) |
|---|---|---|
| μ ± 1σ | 68.27% | ≥ 0% |
| μ ± 2σ | 95.45% | ≥ 75% |
| μ ± 3σ | 99.73% | ≥ 88.9% |

**Why ±3σ control limits?** For a stable normal process, only about 0.27% of points (roughly 1 in 370) fall outside by chance. That is a reasonable balance between false alarms and missed signals ([[control_limits]]). Shewhart also argued that 3σ limits work well economically for most distributions, not only the normal.

::: node binomial_distribution
name: Binomial Distribution
type: Distribution
summary: The distribution of the number of "successes" (for example defectives) in n independent trials, each with the same probability p. P(X = k) = C(n,k)·p^k(1 − p)^(n−k), with mean np and variance np(1 − p).
aliases: Binomial, Bernoulli trials
part_of: topic_distributions
related: p_chart, np_chart, one_proportion_test, defective, red_bead_experiment
bok: ASQ CSSBB V.E.2
requires: probability_basics, permutations_combinations
:::
```formula
P(X = k) = C(n, k) · pᵏ · (1 − p)ⁿ⁻ᵏ       μ = np        σ² = np(1 − p)
```
**Conditions:** a fixed n; two outcomes per trial; constant p; independent trials (or sampling with replacement / a large population relative to n).

**Approximations:** normal, if np ≥ 5 and n(1 − p) ≥ 5 (some texts use 10). Poisson, if n is large and p is small (np moderate).

**Uses:** proportion defective, [[p_chart|p charts]], acceptance sampling ([[oc_curve|OC curves]]), [[one_proportion_test|proportion tests]], pass/fail reliability demonstration.

{{example:discrete_distributions}}

::: node poisson_distribution
name: Poisson Distribution
type: Distribution
summary: The distribution of the number of events occurring in a fixed interval of time, space or opportunity when events occur independently at a constant average rate λ. P(X = k) = e^(−λ)λ^k / k!, with mean = variance = λ.
aliases: Poisson
part_of: topic_distributions
related: c_chart, u_chart, dpu, poisson_rate_test, exponential_distribution
bok: ASQ CSSBB V.E.2
requires: probability_basics
:::
```formula
P(X = k) = e^(−λ) · λᵏ / k!        μ = σ² = λ
```
**Uses:** defects per unit ([[dpu|DPU]], [[c_chart|c]] and [[u_chart|u]] charts), customer arrivals per hour, calls per minute, accidents per month, typos per page.

**Key facts**
- Mean = variance. If the observed variance ≫ the mean, the data are **overdispersed** (clustering, mixtures), so c/u chart limits are too tight (see the [[laney_p_prime_chart|Laney]] approach).
- P(0) = e^(−λ) is the basis of the yield formula Y = e^(−DPU).
- The time between Poisson events is [[exponential_distribution|exponential]].

**Example:** a weld line averages λ = 1.8 defects per car body. P(0 defects) = e^(−1.8) = 0.165. P(≥ 4 defects) = 1 − P(0..3) = 1 − (0.165 + 0.298 + 0.268 + 0.161) = **0.109**.

::: node hypergeometric_distribution
name: Hypergeometric Distribution
type: Distribution
summary: The distribution of the number of defectives in a sample of n drawn without replacement from a finite lot of N containing D defectives. It is the exact model for acceptance sampling from small lots.
aliases: Hypergeometric
part_of: topic_distributions
alternative_to: binomial_distribution
related: acceptance_sampling, oc_curve, permutations_combinations
:::
```formula
P(X = k) = C(D, k) · C(N − D, n − k) / C(N, n)        μ = n·D/N
```
**Example:** a lot of N = 50 contains D = 5 defectives, and n = 10 are sampled. P(0 defectives in the sample) = C(45,10)/C(50,10) = **0.311**. The binomial approximation (p = 0.1) gives 0.9¹⁰ = 0.349, which is noticeably off because the sample is 20% of the lot. When n/N < about 0.1, the binomial approximation is fine.

::: node geometric_distribution
name: Geometric Distribution
type: Distribution
summary: The distribution of the number of trials until (and including) the first event, P(X = k) = (1 − p)^(k−1)·p, with mean 1/p. It is used to monitor rare events by counting the units or days between them (g charts).
aliases: Geometric
part_of: topic_distributions
related: g_chart, binomial_distribution
:::
```formula
P(X = k) = (1 − p)^(k − 1) · p        E[X] = 1/p        Var = (1 − p)/p²
```
**Example:** if p(infection per surgery) = 0.004, the expected number of surgeries until the next infection is 1/0.004 = **250**. A [[g_chart]] plots the number of cases between events. A sudden drop in "cases between" signals that the rate has gone up.

The geometric distribution is memoryless (the discrete analogue of the exponential).

::: node exponential_distribution
name: Exponential Distribution
type: Distribution
summary: The continuous distribution of time between independent random events occurring at a constant rate λ, f(t) = λe^(−λt), with mean 1/λ. It models constant-failure-rate (random) failures and inter-arrival times, and is memoryless.
aliases: Exponential, constant failure rate, negative exponential
part_of: topic_distributions
related: poisson_distribution, mtbf, reliability, bathtub_curve, weibull_distribution
:::
```formula
f(t) = λ e^(−λt)     F(t) = 1 − e^(−λt)     R(t) = e^(−λt)     mean = 1/λ = MTBF
```
**Example:** MTBF = 500 h (λ = 0.002/h). P(survive a 100 h mission) = e^(−0.2) = **0.819**. P(survive 500 h) = e^(−1) = 0.368. Only 36.8% of units survive to the MTBF.

**Memoryless:** a unit that has run 1,000 h is as good as new, under this model. That is valid for random failures in the useful-life period of the [[bathtub_curve]], but not for wear-out (use a [[weibull_distribution|Weibull]] with β > 1).

::: node lognormal_distribution
name: Lognormal Distribution
type: Distribution
summary: The distribution of a positive variable whose natural logarithm is normally distributed. It is right-skewed and arises from multiplicative effects; it models repair times, cycle times, particle sizes and some failure times.
aliases: Log-normal, lognormal
part_of: topic_distributions
related: skewness, non_normal_capability, box_cox_transformation
:::
```formula
ln X ~ N(μ, σ²)        median = e^μ        mean = e^(μ + σ²/2)
```
**Example:** ln(repair time in hours) ~ N(1.0, 0.5²). The median repair time is e¹ = 2.72 h, and the mean is e^(1.125) = 3.08 h. The 95th percentile is e^(1 + 1.645 × 0.5) = **6.19 h**, which is what a service-level agreement should be based on, not the mean.

**Tip:** log-transforming lognormal data makes them normal, so normal methods apply on the log scale ([[box_cox_transformation|Box-Cox λ = 0]]).

::: node weibull_distribution
name: Weibull Distribution
type: Distribution
summary: A flexible continuous distribution for time-to-failure and other positive data, F(t) = 1 − exp[−(t/η)^β]. Its shape parameter β reveals the failure mode (β < 1 infant mortality, β = 1 random, β > 1 wear-out), and η is the characteristic life (63.2% failed).
aliases: Weibull, Weibull shape and scale
part_of: topic_distributions
related: weibull_analysis, bathtub_curve, reliability, exponential_distribution, non_normal_capability
:::
```formula
F(t) = 1 − exp[ −(t/η)^β ]      R(t) = exp[ −(t/η)^β ]      h(t) = (β/η)(t/η)^(β−1)
```
| β | Hazard rate | Interpretation |
|---|---|---|
| < 1 | Decreasing | Infant mortality: manufacturing or assembly defects, so use burn-in and better process control |
| = 1 | Constant | Random failures (exponential) |
| 1–4 | Increasing | Wear-out (fatigue, corrosion); β ≈ 3.5 looks roughly normal |
| > 4 | Rapidly increasing | Sudden, old-age wear-out |

Introduced by Waloddi Weibull (1951). Fitted on Weibull probability paper or by maximum likelihood. See [[weibull_analysis]].

::: node uniform_distribution
name: Uniform Distribution
type: Distribution
summary: A distribution in which all values in an interval [a, b] are equally likely, with mean (a + b)/2 and standard deviation (b − a)/√12. It models rounding and resolution error and appears in simulation and the famous Sony example.
aliases: Rectangular distribution, uniform
part_of: topic_distributions
related: measurement_uncertainty, monte_carlo_simulation, case_sony_color_density
:::
```formula
f(x) = 1/(b − a) for a ≤ x ≤ b      μ = (a + b)/2      σ = (b − a)/√12
```
- **Rounding error:** a gage with resolution Δ has an error uniform on ±Δ/2, so σ = Δ/√12 ([[measurement_uncertainty]]).
- **Simulation:** a uniform random number U on [0, 1] can be transformed into any distribution (the inverse-CDF method) in [[monte_carlo_simulation|Monte Carlo]] work.
- **Quality lesson:** a process whose output is spread uniformly across the whole tolerance (every part "in spec") can be worse for customers than a normal distribution tightly centred on target with a few parts out of spec. See Taguchi and [[case_sony_color_density|the Sony TV case]].

::: node t_distribution
name: Student's t Distribution
type: Distribution
summary: A symmetric, bell-shaped distribution with heavier tails than the normal, indexed by degrees of freedom. It describes the standardized sample mean when σ is estimated from the sample, and is the basis of t-tests and t-based confidence intervals.
aliases: t distribution, Student t, Student's t
part_of: topic_distributions
developed_by: person_gosset
related: one_sample_t_test, two_sample_t_test, paired_t_test, confidence_interval, degrees_of_freedom
requires: normal_distribution, degrees_of_freedom
:::
```formula
t = (x̄ − μ) / (s / √n)   follows t with ν = n − 1 degrees of freedom (normal population)
```
| df | t₀.₀₂₅ (two-sided 95%) |
|---|---|
| 2 | 4.303 |
| 5 | 2.571 |
| 9 | 2.262 |
| 10 | 2.228 |
| 20 | 2.086 |
| 30 | 2.042 |
| ∞ | 1.960 |

Derived by W. S. Gosset ("Student") in 1908 at Guinness, for small brewing samples ([[case_guinness_gosset]]). As the df grow, t approaches the standard normal.

::: node chi_square_distribution
name: Chi-Square (χ²) Distribution
type: Distribution
summary: The distribution of a sum of squared independent standard normal variables, indexed by degrees of freedom. It is right-skewed, with mean = df and variance = 2df, and is used for variance tests and confidence intervals, goodness-of-fit and contingency-table tests.
aliases: Chi-squared, chi square, χ²
part_of: topic_distributions
related: one_sample_variance_test, chi_square_goodness_of_fit, chi_square_test_of_independence, degrees_of_freedom
requires: normal_distribution, degrees_of_freedom
:::
```formula
(n − 1)s² / σ² ~ χ²(n − 1)    (normal population)
CI for σ²:  [ (n−1)s² / χ²_{α/2, upper},  (n−1)s² / χ²_{α/2, lower} ]
```
**Example:** n = 20 and s = 0.8 give a 95% CI for σ of √(19 × 0.64 / 32.852) to √(19 × 0.64 / 8.907), that is **0.61 to 1.17**. Even with 20 points, σ is uncertain by roughly −25% to +45%.

::: node f_distribution
name: F Distribution
type: Distribution
summary: The distribution of the ratio of two independent chi-square variables, each divided by its degrees of freedom. It has two df parameters (numerator and denominator) and is used to compare variances, in ANOVA and in regression significance tests.
aliases: F, Fisher-Snedecor distribution, F ratio
part_of: topic_distributions
developed_by: person_fisher
related: f_test, one_way_anova, anova_table, multiple_linear_regression
requires: chi_square_distribution
:::
```formula
F = (s₁²/σ₁²) / (s₂²/σ₂²)  ~ F(n₁ − 1, n₂ − 1)
ANOVA: F = MS_between / MS_within  ~ F(k − 1, N − k) under H₀
```
It is named in honour of R. A. Fisher (by George Snedecor). It is always ≥ 0 and right-skewed. A large F means the variation between groups is large compared with the variation within them.

::: node bivariate_normal_distribution
name: Bivariate Normal Distribution
type: Distribution
summary: The joint normal distribution of two variables, defined by their means, standard deviations and correlation ρ. Its contours are ellipses, and the conditional mean of Y given X is a straight line, which is the theoretical basis of correlation and linear regression.
aliases: Bivariate normal, joint normal distribution
part_of: topic_distributions
related: correlation, simple_linear_regression, hotelling_t2_chart
bok: ASQ CSSBB V.E.2
:::
```formula
E[Y | X = x] = μ_Y + ρ (σ_Y/σ_X)(x − μ_X)          Var(Y | X) = σ_Y² (1 − ρ²)
```
- ρ = 0: circular or axis-aligned ellipses, and X and Y are independent (true for the normal case).
- |ρ| near 1: narrow ellipses, a strong linear relationship.
- The conditional mean line is exactly the regression line, and 1 − ρ² is the fraction of Y's variance left unexplained (R² = ρ²).
- The multivariate generalization underlies [[hotelling_t2_chart|Hotelling T²]] charts and [[principal_component_analysis|PCA]].

<!-- =================================================== SAMPLING DISTRIBUTIONS -->
::: node central_limit_theorem
name: Central Limit Theorem (CLT)
type: Concept
summary: For independent samples of size n from any population with finite variance, the distribution of the sample mean approaches a normal distribution with mean μ and standard deviation σ/√n as n grows, regardless of the population's shape.
aliases: CLT, central limit theorem
part_of: topic_sampling_inference
uses: sampling_distribution, standard_error
related: xbar_r_chart, normal_distribution, confidence_interval
bok: ASQ CSSBB V.D.1 · IASSC 3.2
requires: sampling_distribution, normal_distribution
:::
```formula
x̄ ~ approximately N( μ, σ²/n )   for large n
```
### Why it matters
- It justifies **X̄ charts** (averages are near-normal even when individuals are not), **t-tests and confidence intervals for means** with moderate n, and many approximations (binomial ≈ normal).
- **How large is large?** n ≥ 30 is a rule of thumb. Symmetric populations need far less (n of 4–5 is often fine); strongly skewed ones need more.
- It does **not** make the individual data normal. Capability for individuals still needs the right distribution.

{{example:clt_simulation}}

::: node sampling_distribution
name: Sampling Distribution
type: Concept
summary: The probability distribution of a statistic (such as x̄, p̂ or s²) over all possible samples of a given size. Its spread (the standard error) quantifies how much the statistic varies from sample to sample, and it is the foundation of confidence intervals and hypothesis tests.
aliases: Sampling distribution of the mean
part_of: topic_sampling_inference
related: central_limit_theorem, standard_error, t_distribution, chi_square_distribution
requires: probability_distributions, population_vs_sample
:::
| Statistic | Sampling distribution (assumptions) |
|---|---|
| x̄ (σ known) | N(μ, σ²/n): normal population or large n |
| (x̄ − μ)/(s/√n) | t with n − 1 df (normal population) |
| p̂ | ≈ N(p, p(1 − p)/n) when np, n(1 − p) ≥ 5–10 |
| (n − 1)s²/σ² | χ² with n − 1 df (normal population) |
| s₁²/s₂² | F with (n₁ − 1, n₂ − 1) df |

**Thought experiment:** draw 1,000 different samples of n = 25 from the process, compute x̄ for each, and plot the 1,000 means. That histogram *is* the sampling distribution.

::: node standard_error
name: Standard Error (SE)
type: Metric
summary: The standard deviation of a statistic's sampling distribution, for example SE(x̄) = σ/√n or SE(p̂) = √(p(1 − p)/n). It measures the precision of an estimate, and precision improves only with the square root of the sample size.
aliases: SE, standard error of the mean, SEM
part_of: topic_sampling_inference
related: confidence_interval, sample_size_determination, central_limit_theorem
requires: standard_deviation, sampling_distribution
phase: Measure
:::
```formula
SE(x̄) = σ/√n ≈ s/√n          SE(p̂) = √( p̂(1 − p̂)/n )          SE(x̄₁ − x̄₂) = √( s₁²/n₁ + s₂²/n₂ )
```
**√n law:** to halve the SE you need **4×** the sample size. To get 10× more precision you need 100× the data.

**Example:** s = 2.4 min and n = 36 give SE = 0.4 min, so the 95% CI for the mean is roughly x̄ ± 0.8 min.

**SE vs SD:** the SD describes the spread of individual values. The SE describes the uncertainty of the *mean*. Error bars must say which one they show.

::: node law_of_large_numbers
name: Law of Large Numbers
type: Concept
summary: As the sample size grows, the sample mean converges to the population mean. Small samples therefore fluctuate much more than intuition suggests (the "law of small numbers" fallacy).
aliases: LLN, law of averages, law of small numbers
part_of: topic_sampling_inference
related: standard_error, central_limit_theorem
:::
**Classic illustration (Kahneman & Tversky's "hospital problem"):** a large hospital has about 45 births a day, a small one about 15. Which records more days on which over 60% of the babies born are boys? Most people answer "about the same". The correct answer is the **small hospital**, because small samples deviate from 50% more often.

**Process lessons**
- Small departments, small samples and small time windows produce the most extreme results, both best and worst. Ranking them by raw rates mostly ranks their noise (see the [[red_bead_experiment]]).
- The law of large numbers says nothing about the next single outcome. A run of good parts does not make a defect "due" (the gambler's fallacy).
