<!-- domain: analyze -->
# Hypothesis Testing

<!-- ======================================================= FUNDAMENTALS -->
::: node hypothesis_testing
name: Hypothesis Testing
type: Methodology
summary: A formal procedure for deciding, from sample data, whether evidence is strong enough to reject a null hypothesis (no effect or no difference) in favour of an alternative, with controlled risks of false positives (α) and false negatives (β).
aliases: Significance testing, statistical test, hypothesis test
part_of: topic_hypothesis_fundamentals
phase: Analyze, Improve, Control
uses: null_alternative_hypotheses, p_value, significance_level, power, test_selection_roadmap
requires: sampling_distribution, standard_error, probability_distributions
related: confidence_interval, root_cause_verification
bok: ASQ CSSBB VI.B · IASSC 3.3
:::
### The steps
1. **Practical question:** "Does night shift produce more scrap than day shift?"
2. **Hypotheses:** H₀: p_night = p_day; H₁: p_night ≠ p_day ([[null_alternative_hypotheses]]).
3. **Risks:** α (usually 0.05), the desired power (0.8–0.9) and the smallest difference that matters, Δ ([[power]], [[effect_size]]).
4. **Choose the test** by data type and design ([[test_selection_roadmap]]); check the assumptions ([[test_assumptions]]).
5. **Determine the sample size** ([[sample_size_determination]]).
6. **Collect data** with a sound plan (random, representative, MSA done).
7. **Compute** the test statistic and the [[p_value|p-value]], plus a [[confidence_interval]].
8. **Decide:** p < α → reject H₀; otherwise fail to reject.
9. **Conclude practically:** how big is the effect, and does it matter? ([[statistical_vs_practical_significance]])

### Decision table
| | H₀ true (no real effect) | H₀ false (real effect) |
|---|---|---|
| **Reject H₀** | **Type I error** (α): false alarm | Correct: power (1 − β) |
| **Fail to reject H₀** | Correct (1 − α) | **Type II error** (β): missed effect |

**Courtroom analogy:** H₀ = "innocent". The jury needs evidence beyond reasonable doubt (a small α) to convict. "Not guilty" does not mean "proven innocent", just as "fail to reject" does not prove H₀.

::: node null_alternative_hypotheses
name: Null & Alternative Hypotheses
type: Concept
summary: The null hypothesis (H₀) states no effect, no difference or status quo and always contains equality. The alternative (H₁ or Hₐ) states what the investigator wants to demonstrate (≠, <, >). Both are statements about population parameters.
aliases: H0, H1, Ha, null hypothesis, alternative hypothesis
part_of: topic_hypothesis_fundamentals
related: one_vs_two_tailed, hypothesis_testing
requires: population_vs_sample
:::
| Question | H₀ | H₁ |
|---|---|---|
| Is the mean fill weight different from 500 g? | μ = 500 | μ ≠ 500 (two-tailed) |
| Did the new method reduce cycle time? | μ_new ≥ μ_old | μ_new < μ_old (one-tailed) |
| Do suppliers differ in defect rate? | p₁ = p₂ = p₃ | at least one differs |
| Is variance of machine A larger than B? | σ²_A ≤ σ²_B | σ²_A > σ²_B |

**Rules:** state the hypotheses **before** looking at the data; express them in parameters (μ, σ, p), not statistics; "fail to reject H₀" ≠ "accept H₀". With little data you will almost always fail to reject.

::: node type_i_error
name: Type I Error (α, False Positive)
type: Concept
summary: Rejecting a true null hypothesis, that is, concluding there is an effect or difference when there is none. Its probability, α (the significance level), is chosen by the analyst, typically 0.05. In process terms it is the producer's risk or a false alarm.
aliases: Alpha error, false positive, false alarm, producer's risk
part_of: topic_hypothesis_fundamentals
contrasts_with: type_ii_error
related: significance_level, producers_consumers_risk, multiple_comparisons_problem
requires: null_alternative_hypotheses
:::
**Examples**
- Concluding a new supplier is worse when it is not, so a good supplier is rejected.
- In SPC: a point beyond 3σ limits on a stable process, which happens with probability 0.0027 per point ([[average_run_length]]).
- In acceptance sampling: rejecting a good lot ([[producers_consumers_risk|producer's risk]]).

**Controlling it:** choose α before testing. Running many tests inflates the overall false-alarm rate ([[multiple_comparisons_problem]]).

::: node type_ii_error
name: Type II Error (β, False Negative)
type: Concept
summary: Failing to reject a false null hypothesis, that is, missing a real effect. Its probability β depends on the true effect size, the variation, the sample size and α. In process terms it is the consumer's risk or a missed signal.
aliases: Beta error, false negative, consumer's risk, missed detection
part_of: topic_hypothesis_fundamentals
contrasts_with: type_i_error
related: power, sample_size_determination, producers_consumers_risk
requires: null_alternative_hypotheses
:::
**Examples**
- Concluding that a process change had no effect when it actually reduced defects, so a good improvement is abandoned.
- An SPC chart failing to detect a 1σ shift quickly (Shewhart charts are slow for small shifts; see [[ewma_chart|EWMA]] and [[cusum_chart|CUSUM]]).
- Accepting a bad lot ([[producers_consumers_risk|consumer's risk]]).

**β falls** when the sample size, effect size or α increases, or when the variation (σ) falls, for example by fixing the measurement system or using paired or blocked designs.

::: node power
name: Statistical Power (1 − β)
type: Metric
summary: The probability that a test correctly rejects a false null hypothesis, that is, detects an effect of a specified size. Power increases with sample size, effect size and α, and decreases with variation. 0.80–0.90 is a common target.
aliases: Power, 1 - beta, power analysis
part_of: topic_hypothesis_fundamentals
related: type_ii_error, sample_size_determination, effect_size
bok: ASQ CSSBB VI.B.2
requires: type_ii_error, effect_size
phase: Analyze, Improve
:::
### What raises power
| Lever | Effect |
|---|---|
| Larger sample size n | ↑ power (the SE shrinks with √n) |
| Larger true effect Δ | ↑ power |
| Smaller σ (better MSA, blocking, pairing) | ↑ power, often the cheapest lever |
| Larger α | ↑ power (but more false alarms) |
| One-tailed test (if justified) | ↑ power in the hypothesized direction |

**Use power analysis before collecting data.** A study with 20% power is likely to "find nothing" even if the improvement is real, and that is a costly way to kill good ideas. After a non-significant result, ask "what effect size could this test have detected?"

See the power curves in [[sample_size_determination]].

::: node p_value
name: p-Value
type: Metric
summary: The probability, assuming the null hypothesis is true, of obtaining a test statistic at least as extreme as the one observed. Small p-values (below α) indicate the data are inconsistent with H₀. It is not the probability that H₀ is true.
aliases: P-value, observed significance level, probability value
part_of: topic_hypothesis_fundamentals
related: significance_level, test_statistic_critical_value, statistical_vs_practical_significance
bok: ASQ CSSBB VI.B.1
requires: null_alternative_hypotheses, test_statistic_critical_value
phase: Analyze, Improve
:::
**Decision rule:** p < α → reject H₀ ("if p is low, the null must go").

### Common misinterpretations (from the American Statistical Association's 2016 statement on p-values)
- ✗ "p = 0.03 means a 3% chance that H₀ is true." No: it is computed *assuming* H₀ is true.
- ✗ "p = 0.20 proves there is no effect." It only means insufficient evidence; check power.
- ✗ "A smaller p means a bigger effect." With a huge n, tiny effects give tiny p-values.
- ✓ A p-value alone is not a good measure of evidence. Report the **effect size and confidence interval**, and use context and subject-matter knowledge.

::: node significance_level
name: Significance Level (α)
type: Concept
summary: The maximum Type I error probability the analyst is willing to accept, chosen before the test (commonly 0.05; 0.01 for high-stakes conclusions; 0.10 for screening). It defines the rejection region, and 1 − α is the confidence level of the matching confidence interval.
aliases: Alpha, α level, level of significance
part_of: topic_hypothesis_fundamentals
related: type_i_error, p_value, confidence_interval
:::
**Choosing α:**
- **0.10:** screening experiments, where missing a factor is worse than a false alarm.
- **0.05:** the default convention (going back to Fisher).
- **0.01** or lower: decisions that are costly or safety-related, or many simultaneous tests.

Weigh the consequences of each error type. If missing a real safety problem is catastrophic, accept a higher α to gain power.

::: node test_statistic_critical_value
name: Test Statistic & Critical Value
type: Concept
summary: A test statistic standardizes the difference between the observed estimate and the hypothesized value (for example t = (x̄ − μ₀)/(s/√n)). The critical value is the cutoff from the reference distribution beyond which H₀ is rejected at level α. This is equivalent to the p-value approach.
aliases: Rejection region, critical region, test statistic
part_of: topic_hypothesis_fundamentals
related: p_value, t_distribution, standard_normal_z
:::
```formula
Test statistic = (Estimate − Hypothesized value) / Standard error
Reject H₀ if |statistic| > critical value  (two-tailed),  e.g. |t| > t_{α/2, df}
```
| Test | Statistic | Reference distribution |
|---|---|---|
| Mean, σ known | Z = (x̄ − μ₀)/(σ/√n) | Standard normal |
| Mean, σ unknown | t = (x̄ − μ₀)/(s/√n) | t (n − 1) |
| Variance | χ² = (n − 1)s²/σ₀² | χ² (n − 1) |
| Two variances | F = s₁²/s₂² | F (n₁ − 1, n₂ − 1) |
| ANOVA | F = MS_between/MS_within | F (k − 1, N − k) |
| Proportion | Z = (p̂ − p₀)/√(p₀(1 − p₀)/n) | Standard normal (large n) |

::: node one_vs_two_tailed
name: One-Tailed vs Two-Tailed Tests
type: Concept
summary: A two-tailed test detects a difference in either direction (H₁: ≠). A one-tailed test detects a difference in only one specified direction (H₁: < or >) and has more power in that direction, but must be justified before seeing the data.
aliases: One-sided test, two-sided test, directional hypothesis
part_of: topic_hypothesis_fundamentals
related: null_alternative_hypotheses, power
:::
| | Two-tailed | One-tailed |
|---|---|---|
| H₁ | μ ≠ μ₀ | μ < μ₀ *or* μ > μ₀ |
| Critical Z at α = 0.05 | ±1.96 | 1.645 (one side) |
| Use when | Any change matters, or the direction is unknown | Only one direction matters (for example "is the new process *faster*?") |

**Rule:** decide the direction from the business question before seeing the data. Switching to one-tailed after seeing results halves the p-value artificially.

::: node statistical_vs_practical_significance
name: Statistical vs Practical Significance
type: Concept
summary: Statistical significance means an effect is unlikely to be due to chance. Practical significance means the effect is large enough to matter to the business or customer. With large samples, trivial effects become statistically significant; with small samples, important effects can be missed.
aliases: Practical significance, business significance, clinical significance
part_of: topic_hypothesis_fundamentals
related: effect_size, confidence_interval, p_value
bok: ASQ CSSBB VI.B.1 · IASSC 3.3
:::
| Situation | Statistical | Practical | Action |
|---|---|---|---|
| 50,000 calls: handle time down 0.2 min (p < 0.001) | Yes | Probably not | Not worth a costly rollout |
| 12 parts: strength up 15% (p = 0.08) | No | Yes, potentially | Collect more data; the test may be underpowered |
| 200 invoices: errors down from 6% to 1.5% (p < 0.001) | Yes | Yes | Implement |

**Best practice:** define the **minimum practically important difference Δ** in advance, size the study to detect it ([[sample_size_determination]]), and report the **confidence interval** of the effect, which shows both the statistical and the practical picture.

::: node confidence_interval
name: Confidence Interval
type: Concept
summary: A range computed from sample data that, with a stated confidence level (for example 95%), is expected to contain the true population parameter: point estimate ± critical value × standard error. It conveys both the estimate and its uncertainty.
aliases: CI, confidence limits, interval estimate, margin of error
part_of: topic_hypothesis_fundamentals
uses: standard_error, point_estimate, t_distribution
related: hypothesis_testing, sample_size_determination, statistical_vs_practical_significance
bok: ASQ CSSBB VI.B.3 · IASSC 3.2
requires: standard_error, t_distribution, point_estimate
:::
```formula
Mean (σ unknown):   x̄ ± t_{α/2, n−1} · s/√n
Proportion (Wald):  p̂ ± z_{α/2} · √(p̂(1 − p̂)/n)      (Wilson interval better for small n or extreme p)
Difference of means: (x̄₁ − x̄₂) ± t · √(s₁²/n₁ + s₂²/n₂)
Variance:  [ (n−1)s²/χ²_upper ,  (n−1)s²/χ²_lower ]
```
**Correct interpretation:** if we repeated the sampling many times, about 95% of the intervals constructed this way would contain the true parameter. A computed interval either contains it or not; "95%" describes the method.

**Link to tests:** a 95% CI that excludes the hypothesized value ⇔ a two-sided test rejects H₀ at α = 0.05.

**Example (proportion):** 14 defectives in 400 gives p̂ = 3.5%, with a Wilson 95% CI of **2.1% to 5.8%**.

{{example:ci_coverage}}

::: node point_estimate
name: Point Estimate & Estimator Properties
type: Concept
summary: A single value computed from a sample to estimate a population parameter (x̄ for μ, s² for σ², p̂ for p). Good estimators are unbiased, efficient (low variance) and consistent (converge with larger n).
aliases: Estimator, unbiased estimator, MLE, maximum likelihood
part_of: topic_hypothesis_fundamentals
related: confidence_interval, population_vs_sample
bok: ASQ CSSBB VI.B.3
requires: population_vs_sample
:::
| Property | Meaning | Example |
|---|---|---|
| **Unbiased** | Expected value equals the parameter | s² with n − 1 is unbiased for σ² (s itself is slightly biased, hence the c₄ correction) |
| **Efficient** | Smallest variance among unbiased estimators | The mean is more efficient than the median for normal data |
| **Consistent** | Converges to the parameter as n → ∞ | x̄ (law of large numbers) |
| **Robust** | Insensitive to outliers or assumption violations | Median, trimmed mean |

**Maximum likelihood estimation (MLE)** chooses the parameter values that make the observed data most probable. It is used to fit Weibull and other distributions and in logistic regression. A point estimate without a confidence interval hides its uncertainty, so always report both.

::: node sample_size_determination
name: Sample Size Determination
type: Tool
summary: Calculating how many observations are needed to estimate a parameter with a given precision (margin of error) or to detect a specified effect with given α and power, based on the variability, effect size and design.
aliases: Sample size, power and sample size, how many samples
part_of: topic_hypothesis_fundamentals
phase: Measure, Analyze, Improve
uses: power, standard_error, effect_size
related: data_collection_plan, survey_design
bok: ASQ CSSBB VI.B.2 · IASSC 3.2
requires: power, standard_error
:::
```formula
Estimate a mean ± E:          n = (z_{α/2} · σ / E)²
Estimate a proportion ± E:    n = z_{α/2}² · p(1 − p) / E²
One-sample test, detect Δ:    n = ((z_{α/2} + z_β) · σ / Δ)²         (t-based: slightly larger)
Two-sample test, per group:   n = 2 · ((z_{α/2} + z_β) · σ / Δ)²
Two proportions, per group:   n ≈ (z_{α/2}√(2p̄q̄) + z_β√(p₁q₁ + p₂q₂))² / (p₁ − p₂)²
```
**Example:** to detect a 1-minute change in mean cycle time (σ = 2 min) with α = 0.05 (two-sided) and 90% power, n = ((1.960 + 1.282) × 2/1)² = 42.0, so **43 observations** (z-based; about 45 with t). Comparing two processes needs about **85 per group**.

**Practical inputs:** σ from historical data or a pilot; Δ from the business (the smallest change worth acting on); adjust for expected data loss.

{{example:sample_size_power}}

::: node effect_size
name: Effect Size
type: Metric
summary: The magnitude of a difference or relationship, expressed in natural units (Δ minutes, Δ%) or standardized (Cohen's d = Δ/σ; η² for ANOVA; R² for regression; odds ratios). It is essential for practical significance and power analysis.
aliases: Cohen's d, eta squared, standardized effect, delta
part_of: topic_hypothesis_fundamentals
related: statistical_vs_practical_significance, power, sample_size_determination
phase: Analyze, Improve
:::
```formula
Cohen's d = (μ₁ − μ₂) / σ_pooled          η² = SS_between / SS_total
```
| Cohen's d | Conventional label |
|---|---|
| 0.2 | Small |
| 0.5 | Medium |
| 0.8 | Large |

**Example:** mean weld strength 12.4 vs 11.6 kN with σ = 1.6 kN gives d = 0.5 (medium). In LSS, prefer **natural units** ("0.8 kN stronger, 7%"), because executives and engineers can judge whether that matters.

::: node test_selection_roadmap
name: Hypothesis Test Selection Roadmap
type: Tool
summary: A decision guide for choosing the right test from the type of Y (continuous or attribute), the type and number of Xs or groups, pairing, and assumptions (normality, equal variances), covering means, medians, variances, proportions, counts and relationships.
aliases: Which test to use, test selection flowchart, hypothesis testing roadmap
part_of: topic_hypothesis_fundamentals
phase: Analyze
related: hypothesis_testing, test_assumptions, data_types
bok: IASSC 3.3–3.5
:::
### Continuous Y
| Question | Normal / parametric | Non-normal / nonparametric |
|---|---|---|
| 1 mean vs target | [[one_sample_t_test|1-sample t]] (σ known: [[one_sample_z_test|Z]]) | [[one_sample_sign_test|Sign test]], [[wilcoxon_signed_rank_test|1-sample Wilcoxon]] |
| 2 independent groups: centre | [[two_sample_t_test|2-sample t]] (Welch if variances are unequal) | [[mann_whitney_test|Mann-Whitney]], [[moods_median_test|Mood's median]] |
| 2 paired measurements | [[paired_t_test|Paired t]] | Wilcoxon signed-rank on the differences, sign test |
| > 2 groups: centre | [[one_way_anova|One-way ANOVA]] ([[welch_anova|Welch]] if variances are unequal) | [[kruskal_wallis_test|Kruskal-Wallis]], Mood's median |
| > 2 groups, blocked | Two-way ANOVA / randomized block | [[friedman_test|Friedman]] |
| 2+ factors | [[two_way_anova|Two-way / general ANOVA]], DOE | (transform, or GLM) |
| 1 variance vs target | [[one_sample_variance_test|χ² variance test]] | Bootstrap |
| 2 variances | [[f_test|F test]] | [[levenes_test|Levene]] / Brown-Forsythe |
| > 2 variances | [[bartletts_test|Bartlett]] | Levene |
| Relationship with continuous X | [[correlation|Correlation]], [[simple_linear_regression|regression]] | [[spearman_rank_correlation|Spearman]] |
| Distribution shape | – | [[anderson_darling_test|Anderson-Darling]], [[shapiro_wilk_test|Shapiro-Wilk]] |

### Attribute Y
| Question | Test |
|---|---|
| 1 proportion vs target | [[one_proportion_test|1-proportion]] (exact binomial) |
| 2 proportions | [[two_proportion_test|2-proportion]] ([[fishers_exact_test|Fisher's exact]] for small counts) |
| > 2 proportions / categorical X and Y | [[chi_square_test_of_independence|χ² test of independence]] |
| Counts / rates | [[poisson_rate_test|Poisson rate tests]] |
| Observed vs expected distribution | [[chi_square_goodness_of_fit|χ² goodness-of-fit]] |
| Binary Y vs continuous X | [[logistic_regression|Logistic regression]] |

::: node test_assumptions
name: Assumptions of Statistical Tests
type: Concept
summary: The conditions under which parametric tests give valid results: independence of observations (the most critical), approximate normality of the data or residuals, equal variances where required, random and representative sampling, an adequate measurement system and stability over time. It covers how to check them and what to do when they fail.
aliases: Test assumptions, normality assumption, equal variance assumption, independence
part_of: topic_hypothesis_fundamentals
related: normality_tests, levenes_test, residual_analysis, nonparametric_tests
:::
| Assumption | How to check | If violated |
|---|---|---|
| **Independence** | Study design; time-order plot; autocorrelation | Redesign; use paired, blocked or time-series methods. This is the most damaging violation |
| **Normality** (of data or residuals) | Normal probability plot, Anderson-Darling; less critical for means with n ≥ 30 per group (CLT) | Transform ([[box_cox_transformation]]), use nonparametric tests or bootstrap |
| **Equal variances** | [[levenes_test|Levene]], [[bartletts_test|Bartlett]], box plots | [[two_sample_t_test|Welch t-test]], [[welch_anova]], transform |
| **Random / representative sample** | Sampling plan | Re-sample; limit conclusions to the population actually sampled |
| **Stable process** | Control chart / run chart | Investigate special causes before inference |
| **Adequate measurement** | MSA | Fix the gage first |

**Robustness:** t-tests and ANOVA are fairly robust to moderate non-normality with balanced, reasonably large groups. They are **not** robust to dependence, or to unequal variances combined with unequal sample sizes.

::: node multiple_comparisons_problem
name: Multiple Comparisons Problem
type: Concept
summary: When many hypothesis tests are performed, the chance of at least one false positive (family-wise error rate) grows quickly: 1 − (1 − α)^m, about 40% for 10 tests at α = 0.05. Corrections include Bonferroni, Holm, Tukey's HSD and false-discovery-rate control.
aliases: Family-wise error rate, FWER, Bonferroni correction, data dredging, p-hacking
part_of: topic_hypothesis_fundamentals
related: post_hoc_tests, type_i_error
:::
```formula
FWER = 1 − (1 − α)^m          m = 10 → 40%;   m = 20 → 64%   (α = 0.05)
Bonferroni: test each at α/m
```
**Remedies**
- Plan a few key comparisons in advance.
- Use **Tukey's HSD** for all pairwise comparisons after ANOVA, and **Dunnett** for comparisons against a control ([[post_hoc_tests]]).
- Use Bonferroni or Holm for a handful of planned tests.
- Use Benjamini-Hochberg false discovery rate control when screening many variables.
- **Confirm surprises with new data** (a confirmation run).

**Black Belt trap:** testing 25 possible Xs at α = 0.05 will flag about 1 "significant" X by chance even if none matter.

::: node equivalence_testing
name: Equivalence Testing (TOST)
type: Statistical Test
summary: A test that demonstrates two treatments are practically equivalent (their difference lies within ±δ) using two one-sided tests. Equivalence is shown when the 90% confidence interval of the difference lies entirely within (−δ, +δ). It is used to prove "no meaningful change".
aliases: TOST, two one-sided tests, equivalence test, non-inferiority test
part_of: topic_hypothesis_fundamentals
phase: Improve, Control
related: two_sample_t_test, confidence_interval, statistical_vs_practical_significance
:::
### Why it is needed
A non-significant ordinary t-test does **not** prove two things are the same, because it might just have low power. When you must *prove* sameness (a new supplier, a gage, a site transfer, a cheaper material), flip the hypotheses:

```formula
H₀: |μ₁ − μ₂| ≥ δ  (not equivalent)        H₁: |μ₁ − μ₂| < δ  (equivalent)
Test 1: t₁ = (d̄ + δ)/SE > t_{α, df}    Test 2: t₂ = (d̄ − δ)/SE < −t_{α, df}
```
### Example: new vs old gage, δ = 0.02 mm
The mean difference is 0.004 mm with SE = 0.006 and df = 58.
- t₁ = (0.004 + 0.02)/0.006 = 4.00 (p = 0.0001).
- t₂ = (0.004 − 0.02)/0.006 = −2.67 (p = 0.005).
- Both are < 0.05, so the gages are **equivalent**. Equivalently, the 90% CI (−0.006, 0.014) lies inside ±0.02.

**Non-inferiority** is the one-sided version: show the new process is not worse than the old by more than δ.

<!-- ================================================================ MEANS -->
::: node one_sample_z_test
name: One-Sample Z-Test
type: Statistical Test
summary: Tests whether a population mean equals a hypothesized value when the population standard deviation σ is known (for example from extensive history), using Z = (x̄ − μ₀)/(σ/√n).
aliases: Z test, 1-sample Z
part_of: topic_tests_means
uses: standard_normal_z
alternative_to: one_sample_t_test
bok: ASQ CSSBB VI.B.4
phase: Analyze
:::
```formula
Z = (x̄ − μ₀) / (σ / √n)
```
**Example:** a filler has a long-established σ = 1.5 g. A sample of n = 25 gives x̄ = 501.2 g. Test H₀: μ = 502 g.
- Z = (501.2 − 502)/(1.5/5) = −2.67.
- Two-sided p = **0.0077**, so reject: the filler is running low and should be re-centred.

**When to use it:** rarely in practice, since σ is seldom truly known. Use the t-test unless σ comes from a large, stable history. It is also used for proportions with large samples.

::: node one_sample_t_test
name: One-Sample t-Test
type: Statistical Test
summary: Tests whether a population mean differs from a target or hypothesized value when σ is unknown, using t = (x̄ − μ₀)/(s/√n) with n − 1 degrees of freedom. It assumes independent, approximately normal data (or a moderate n).
aliases: 1-sample t, one sample t test, Student's t-test
part_of: topic_tests_means
phase: Analyze, Improve, Control
uses: t_distribution, standard_error
alternative_to: one_sample_z_test, one_sample_sign_test, wilcoxon_signed_rank_test
bok: ASQ CSSBB VI.B.4 · IASSC 3.4
requires: hypothesis_testing, t_distribution, confidence_interval
:::
```formula
t = (x̄ − μ₀) / (s / √n),   df = n − 1          CI: x̄ ± t_{α/2,n−1} · s/√n
```
**Uses:** is the process on target? Did the mean meet a requirement (one-tailed)? Is the bias of a gage zero ([[bias]])?

{{example:one_sample_t}}

::: node two_sample_t_test
name: Two-Sample t-Test
type: Statistical Test
summary: Tests whether the means of two independent groups differ. The pooled version assumes equal variances; Welch's version (preferred by default) does not, and uses adjusted degrees of freedom. It assumes independence and approximate normality.
aliases: 2-sample t, independent samples t-test, Welch t-test, pooled t-test
part_of: topic_tests_means
phase: Analyze, Improve
uses: t_distribution
alternative_to: mann_whitney_test
related: one_way_anova, paired_t_test, levenes_test
bok: ASQ CSSBB VI.B.4 · IASSC 3.4
requires: one_sample_t_test
:::
```formula
Welch:   t = (x̄₁ − x̄₂) / √(s₁²/n₁ + s₂²/n₂),   df ≈ (s₁²/n₁ + s₂²/n₂)² / [ (s₁²/n₁)²/(n₁−1) + (s₂²/n₂)²/(n₂−1) ]
Pooled:  sₚ² = [(n₁−1)s₁² + (n₂−1)s₂²]/(n₁ + n₂ − 2),   t = (x̄₁ − x̄₂)/(sₚ√(1/n₁ + 1/n₂)),   df = n₁ + n₂ − 2
```
**Typical uses:** before vs after an improvement (independent samples), supplier A vs B, machine 1 vs 2, day vs night shift.

**Do not use it when** the same units are measured twice, which needs the [[paired_t_test]]. With 3 or more groups, use [[one_way_anova|ANOVA]] rather than multiple t-tests.

{{example:two_sample_t}}

::: node paired_t_test
name: Paired t-Test
type: Statistical Test
summary: Tests whether the mean difference between paired observations (the same units measured under two conditions, or matched pairs) is zero, by applying a one-sample t-test to the differences. Pairing removes unit-to-unit variation and greatly increases power.
aliases: Paired t, dependent samples t-test, matched pairs t-test
part_of: topic_tests_means
phase: Analyze, Improve
uses: one_sample_t_test
alternative_to: wilcoxon_signed_rank_test
contrasts_with: two_sample_t_test
bok: ASQ CSSBB VI.B.4 · IASSC 3.4
requires: one_sample_t_test
:::
```formula
dᵢ = x₁ᵢ − x₂ᵢ      t = d̄ / (s_d / √n),   df = n − 1
```
**Typical uses:** two gages measuring the same parts; the same operators before and after training; the same patients under two treatments; left vs right sides of the same panel.

**Why pairing is powerful:** differences between units (some parts are big, some small) cancel out in dᵢ, so only the treatment effect and the noise in the differences remain.

{{example:paired_t_sleep}}

<!-- ============================================================ VARIANCES -->
::: node one_sample_variance_test
name: One-Sample Variance (χ²) Test
type: Statistical Test
summary: Tests whether a population variance (or standard deviation) equals a specified value using χ² = (n − 1)s²/σ₀² with n − 1 degrees of freedom. It is very sensitive to non-normality.
aliases: Chi-square test for variance, 1 variance test
part_of: topic_tests_variances
uses: chi_square_distribution
bok: ASQ CSSBB VI.B.4 · IASSC 3.4
phase: Analyze
:::
```formula
χ² = (n − 1) s² / σ₀²,   df = n − 1
```
**Example:** the requirement is σ ≤ 0.5. A sample of n = 21 gives s = 0.62. Test H₀: σ² ≤ 0.25 vs H₁: σ² > 0.25.
- χ² = 20 × 0.3844/0.25 = 30.75.
- The critical value χ²₀.₀₅,₂₀ = 31.41, and p = 0.059.
- Fail to reject at α = 0.05. But s is 24% above target and the evidence is borderline, so collect more data or improve anyway.

**Caution:** with non-normal data this test is unreliable. Use a bootstrap interval or Levene-type comparisons.

::: node f_test
name: F-Test for Two Variances
type: Statistical Test
summary: Tests whether two normal populations have equal variances using F = s₁²/s₂² with (n₁ − 1, n₂ − 1) degrees of freedom. It is very sensitive to non-normality; Levene's test is the robust alternative.
aliases: F test, two variances test, variance ratio test
part_of: topic_tests_variances
uses: f_distribution
alternative_to: levenes_test
bok: ASQ CSSBB VI.B.4 · IASSC 3.4
requires: f_distribution, hypothesis_testing
phase: Analyze, Improve
:::
```formula
F = s₁² / s₂²  (larger over smaller for a two-sided test),   df = (n₁ − 1, n₂ − 1)
```
**Uses:** has the new process reduced variation? Do two machines differ in consistency? Before a pooled t-test (although Welch's t avoids the need).

{{example:variance_tests}}

::: node bartletts_test
name: Bartlett's Test
type: Statistical Test
summary: Tests the equality of variances across two or more groups, assuming normality. It is powerful for normal data but highly sensitive to departures from normality.
aliases: Bartlett test
part_of: topic_tests_variances
alternative_to: levenes_test
related: one_way_anova
bok: ASQ CSSBB VI.B.4
phase: Analyze
:::
The statistic is approximately χ² with k − 1 degrees of freedom under H₀: σ₁² = σ₂² = … = σₖ². If a normality check fails, prefer [[levenes_test|Levene's test]]. A significant Bartlett test on skewed data may only reflect non-normality, not unequal spreads. See the computed comparison in [[f_test]].

::: node levenes_test
name: Levene's Test (Brown-Forsythe)
type: Statistical Test
summary: A robust test for equality of variances across two or more groups that performs an ANOVA on the absolute deviations of each observation from its group centre (median in the Brown-Forsythe variant). It works well for non-normal data.
aliases: Levene test, Brown-Forsythe test, robust variance test
part_of: topic_tests_variances
alternative_to: f_test, bartletts_test
related: test_assumptions, welch_anova
bok: ASQ CSSBB VI.B.8 · IASSC 3.5
requires: one_way_anova
phase: Analyze, Improve
:::
**Procedure:** compute zᵢⱼ = |xᵢⱼ − median_j| for each observation (the Brown-Forsythe form), then run a one-way ANOVA on the z values. A significant F means the spreads differ.

**Uses:** checking the equal-variance assumption for ANOVA and pooled t-tests; confirming variance reduction ("did our project reduce variation?") without assuming normality. It is the default variance test in much software. See [[f_test]] for the computed example.

<!-- ========================================================== PROPORTIONS -->
::: node one_proportion_test
name: One-Proportion Test
type: Statistical Test
summary: Tests whether a population proportion (for example the defect rate) equals a specified value, using the exact binomial distribution or, for large samples, the normal approximation Z = (p̂ − p₀)/√(p₀(1 − p₀)/n).
aliases: 1-proportion test, binomial test, exact binomial test
part_of: topic_tests_proportions
uses: binomial_distribution
bok: ASQ CSSBB VI.B.4 · IASSC 3.5
requires: binomial_distribution, hypothesis_testing
phase: Analyze, Improve
:::
```formula
Exact: p-value from Binomial(n, p₀)       Approx.: Z = (p̂ − p₀) / √(p₀(1 − p₀)/n)
```
**Example:** a supplier claims ≤ 2% defective. Incoming inspection finds 14 defectives in 400 (3.5%). H₀: p ≤ 0.02 vs H₁: p > 0.02.
- **Exact binomial:** P(X ≥ 14 | n = 400, p = 0.02) = **0.033**, so reject at α = 0.05.
- The normal approximation gives Z = 2.14 and p = 0.016. It is noticeably different, because np₀ = 8 is small. **Prefer the exact test** when np₀ or n(1 − p₀) is below about 10.
- 95% Wilson CI for p: 2.1% to 5.8%.

::: node two_proportion_test
name: Two-Proportion Test
type: Statistical Test
summary: Tests whether two independent proportions (defect rates, conversion rates, mortality rates) differ, using a pooled-proportion Z statistic or, for small counts, Fisher's exact test.
aliases: 2-proportion test, two proportions z test, difference of proportions
part_of: topic_tests_proportions
phase: Analyze, Improve
alternative_to: fishers_exact_test
related: chi_square_test_of_independence, case_semmelweis
bok: ASQ CSSBB VI.B.4 · IASSC 3.5
requires: binomial_distribution, hypothesis_testing
:::
```formula
p̄ = (x₁ + x₂)/(n₁ + n₂)        Z = (p̂₁ − p̂₂) / √( p̄(1 − p̄)(1/n₁ + 1/n₂) )
CI for p₁ − p₂: (p̂₁ − p̂₂) ± z√( p̂₁q̂₁/n₁ + p̂₂q̂₂/n₂ )
```
A 2×2 [[chi_square_test_of_independence|χ² test]] gives the same result (χ² = Z²).

{{example:two_proportion_semmelweis}}

::: node poisson_rate_test
name: Poisson Rate Test (1- and 2-Sample)
type: Statistical Test
summary: Tests a count-based rate (defects per unit, events per time) against a target, or compares two rates, using the Poisson distribution. For two samples it conditions on the total count, which gives an exact binomial test.
aliases: Poisson test, rate test, 2-sample Poisson rate, comparing defect rates
part_of: topic_tests_proportions
uses: poisson_distribution
related: c_chart, u_chart, dpu
phase: Analyze
:::
**Two-sample exact method:** with equal exposure, given a total of N = x₁ + x₂ events, x₂ ~ Binomial(N, 0.5) under H₀. With unequal exposure t₁ and t₂, use p₀ = t₂/(t₁ + t₂).

**Example:** 52 defects in 20 days before the change, 30 defects in 20 days after. N = 82, and x₂ = 30.
- P(X ≤ 30 | Binomial(82, 0.5)) = 0.0099 (one-sided). The two-sided p = **0.020**.
- The rate fell significantly, from 2.6 to 1.5 per day (−42%).

::: node fishers_exact_test
name: Fisher's Exact Test
type: Statistical Test
summary: An exact test of association in a 2×2 contingency table based on the hypergeometric distribution. It is the right choice when expected cell counts are small (below about 5), where the χ² approximation fails.
aliases: Fisher exact test, exact test 2x2
part_of: topic_gof_contingency
developed_by: person_fisher
alternative_to: chi_square_test_of_independence, two_proportion_test
uses: hypergeometric_distribution
related: case_lady_tasting_tea
phase: Analyze
:::
**Example:** a new sealing method had 1 leaker in 12 trials, versus 6 leakers in 12 for the old method.
- Fisher's exact two-sided p = **0.069**, so not significant at 0.05, despite 8% vs 50% leakers.
- With such small samples, more trials are needed. Power is low.
- The χ² test would be unreliable here (expected counts < 5).

Fisher devised the test with the famous [[case_lady_tasting_tea|lady tasting tea]] experiment in mind.

<!-- ================================================================= ANOVA -->
::: node one_way_anova
name: One-Way ANOVA
type: Statistical Test
summary: Tests whether the means of three or more groups (levels of one factor) are equal by comparing the variation between group means with the variation within groups, F = MS_between/MS_within. It is followed by post-hoc tests to find which groups differ.
aliases: ANOVA, one-way analysis of variance, single-factor ANOVA
part_of: topic_anova
phase: Analyze, Improve
uses: anova_table, f_distribution, post_hoc_tests
extends: two_sample_t_test
alternative_to: kruskal_wallis_test, welch_anova
developed_by: person_fisher
bok: ASQ CSSBB VI.B.5 · IASSC 3.4
requires: two_sample_t_test, f_distribution
:::
```formula
SS_total = SS_between + SS_within
SS_between = Σ nⱼ (x̄ⱼ − x̄)²     SS_within = Σ Σ (xᵢⱼ − x̄ⱼ)²
F = [SS_between/(k − 1)] / [SS_within/(N − k)]
```
**Assumptions:** independent observations; approximately normal residuals; equal variances (check with [[levenes_test|Levene]]; if they differ, use [[welch_anova|Welch's ANOVA]]).

**Why not several t-tests?** With 4 groups there are 6 pairwise tests, and the false-alarm risk balloons to about 26% ([[multiple_comparisons_problem]]). ANOVA tests all the means at once at α.

**Effect size:** η² = SS_between/SS_total (the share of the variation explained by the factor).

{{example:one_way_anova_plants}}

::: node two_way_anova
name: Two-Way ANOVA
type: Statistical Test
summary: Analyzes the effects of two categorical factors (and their interaction) on a continuous response, partitioning the variation into factor A, factor B, the A×B interaction and error. It is the basis of factorial DOE and Gage R&R analysis.
aliases: Two-factor ANOVA, factorial ANOVA, interaction ANOVA
part_of: topic_anova
phase: Analyze, Improve
extends: one_way_anova
related: interaction_effect, full_factorial_design, gage_rr, randomized_block_design
bok: ASQ CSSBB VI.B.5
requires: one_way_anova, interaction_effect
:::
```formula
SS_total = SS_A + SS_B + SS_AB + SS_error
F_A = MS_A/MS_E,  F_B = MS_B/MS_E,  F_AB = MS_AB/MS_E    (fixed effects, with replication)
```
**Interpret the interaction first.** If A×B is significant, the effect of A depends on the level of B, so main effects alone can mislead. Plot the [[interaction_plot]].

**Without replication** (one observation per cell), the interaction cannot be separated from the error. Treat it as a randomized block design with an additivity assumption.

{{example:two_way_anova}}

::: node anova_table
name: ANOVA Table
type: Concept
summary: The standard summary of an analysis of variance, listing for each source of variation its sum of squares (SS), degrees of freedom (df), mean square (MS = SS/df), F ratio and p-value. Reading and completing ANOVA tables is a core Black Belt skill.
aliases: Analysis of variance table, sums of squares table, mean squares
part_of: topic_anova
related: one_way_anova, two_way_anova, multiple_linear_regression, degrees_of_freedom
:::
| Source | SS | df | MS = SS/df | F | p |
|---|---|---|---|---|---|
| Factor (between) | SS_B | k − 1 | MS_B | MS_B/MS_W | from F(k − 1, N − k) |
| Error (within) | SS_W | N − k | MS_W | | |
| Total | SS_T | N − 1 | | | |

### Exam-style completion example
4 groups, N = 20, SS_B = 84, SS_T = 164.
- SS_W = 164 − 84 = 80.
- df: 3, 16, 19.
- MS_B = 28, MS_W = 5.
- **F = 5.6**, p ≈ 0.008: significant.
- η² = 84/164 = 51%.

MS_W estimates σ² (the pure error), so √MS_W = √5 = 2.24 is the pooled within-group standard deviation.

::: node post_hoc_tests
name: Post-Hoc Multiple Comparison Tests
type: Statistical Test
summary: Procedures used after a significant ANOVA to determine which group means differ while controlling the overall error rate: Tukey's HSD (all pairs), Fisher's LSD (unprotected, liberal), Dunnett (each vs a control), Bonferroni and Games-Howell (unequal variances).
aliases: Tukey HSD, Fisher LSD, Dunnett test, Games-Howell, pairwise comparisons
part_of: topic_anova
uses: multiple_comparisons_problem
related: one_way_anova
requires: one_way_anova, multiple_comparisons_problem
phase: Analyze, Improve
:::
| Method | Use when | Error control |
|---|---|---|
| **Tukey HSD** | All pairwise comparisons, equal variances | Family-wise (exact for balanced designs) |
| **Fisher LSD** | Few comparisons, after a significant F | Per-comparison (liberal) |
| **Dunnett** | Each treatment vs one control | Family-wise; more power than Tukey for this purpose |
| **Bonferroni** | A few planned comparisons | Conservative |
| **Games-Howell** | Unequal variances / sizes | Family-wise |
| **Hsu's MCB** | Identify the best group | Family-wise |

**Output:** confidence intervals for the differences (an interval excluding 0 means a significant difference) or a "grouping letters" table (means sharing a letter do not differ significantly). See the Tukey output in the [[one_way_anova]] example.

::: node welch_anova
name: Welch's ANOVA
type: Statistical Test
summary: A version of one-way ANOVA that does not assume equal variances across groups. It weights groups by their precision and uses adjusted degrees of freedom. It is preferred when Levene's test indicates unequal spreads, especially with unequal group sizes.
aliases: Welch ANOVA, unequal variances ANOVA
part_of: topic_anova
alternative_to: one_way_anova
related: levenes_test, two_sample_t_test, post_hoc_tests
phase: Analyze
:::
It is the multi-group analogue of the Welch two-sample t-test. Pair it with **Games-Howell** post-hoc comparisons. Many statisticians recommend it as the default when the variances may differ, since it loses little power when they are in fact equal.

::: node analysis_of_means
name: Analysis of Means (ANOM)
type: Statistical Test
summary: A graphical alternative to ANOVA, developed by Ellis Ott, that compares each group mean with the overall mean using decision limits (like a control chart), showing directly which groups are significantly above or below average.
aliases: ANOM, analysis of means
part_of: topic_anova
alternative_to: one_way_anova
related: control_chart, p_chart
phase: Analyze
:::
```formula
Decision limits:  x̿ ± h_{α; k, df} · s_p · √((k − 1)/(k·n))     (balanced case)
```
**Why it is useful:** managers can read it like a control chart. Points outside the decision lines are groups that differ from the overall mean. ANOVA only says "at least one differs". There are versions for proportions (binomial ANOM) and rates (Poisson ANOM).

**Example:** comparing complaint rates across 8 branches. ANOM flags branch 5 above the upper decision line and branch 2 below the lower one. Visit branch 2 to learn what it does well.

<!-- ============================================= GOF, NORMALITY, CONTINGENCY -->
::: node chi_square_goodness_of_fit
name: Chi-Square Goodness-of-Fit Test
type: Statistical Test
summary: Tests whether observed category frequencies match the frequencies expected under a hypothesized distribution (uniform, a specified mix, Poisson…), using χ² = Σ(O − E)²/E with k − 1 − m degrees of freedom.
aliases: Goodness of fit, chi-square GOF, χ² GOF
part_of: topic_gof_contingency
uses: chi_square_distribution
related: chi_square_test_of_independence, normality_tests
bok: ASQ CSSBB VI.B.6 · IASSC 3.5
requires: chi_square_distribution, hypothesis_testing
phase: Analyze
:::
```formula
χ² = Σ (Oᵢ − Eᵢ)² / Eᵢ,   df = k − 1 − (number of parameters estimated from the data)
```
**Rule of thumb:** expected counts Eᵢ ≥ 5 (combine sparse categories).

**Uses:** are defects uniformly distributed across days of the week or across cavities? Do arrivals follow a Poisson distribution? Does the defect mix match the historical proportions?

{{example:chi_square_gof}}

::: node chi_square_test_of_independence
name: Chi-Square Test of Independence
type: Statistical Test
summary: Tests whether two categorical variables are associated, using an r × c contingency table of counts. It compares observed counts with those expected under independence: χ² = Σ(O − E)²/E with (r − 1)(c − 1) degrees of freedom.
aliases: Chi-square test of association, contingency table test, χ² test
part_of: topic_gof_contingency
phase: Analyze
uses: contingency_table, chi_square_distribution
alternative_to: fishers_exact_test
related: two_proportion_test, conditional_probability
bok: ASQ CSSBB VI.B.7 · IASSC 3.5
requires: chi_square_distribution, contingency_table, hypothesis_testing
:::
```formula
Eᵢⱼ = (row total × column total) / grand total
χ² = Σ (Oᵢⱼ − Eᵢⱼ)² / Eᵢⱼ,    df = (r − 1)(c − 1)
```
**Uses:** is defect type associated with shift? Does the complaint category depend on the region? Is pass/fail associated with the supplier?

**After a significant result,** examine the **cell contributions** (O − E)²/E or the standardized residuals to see *which* cells drive the association.

**Assumptions:** independent observations; expected counts ≥ 5 in most cells (otherwise combine categories or use an exact test).

{{example:chi_square_independence}}

::: node contingency_table
name: Contingency Table (Cross-Tabulation)
type: Tool
summary: A table showing the frequency counts for combinations of two (or more) categorical variables, with row and column totals. It is used to compute conditional proportions and as the input for χ² tests of independence.
aliases: Cross-tab, crosstabulation, two-way table
part_of: topic_gof_contingency
related: conditional_probability, chi_square_test_of_independence
phase: Analyze
:::
| | Scratch | Dent | Stain | Total |
|---|---|---|---|---|
| Shift A | 45 | 12 | 23 | 80 |
| Shift B | 52 | 28 | 20 | 100 |
| Shift C | 33 | 41 | 26 | 100 |
| Total | 130 | 81 | 69 | 280 |

Read it by converting the counts to **row percentages**. Shift C has 41% dents vs 15% for shift A, which is a clue. Then test it ([[chi_square_test_of_independence]]). Watch for [[stratification|Simpson's paradox]] when a third variable is aggregated away.

::: node normality_tests
name: Normality Tests
type: Statistical Test
summary: Tests of whether data plausibly come from a normal distribution: Anderson-Darling (sensitive in the tails), Shapiro-Wilk (powerful for small samples), Ryan-Joiner (correlation-based), Kolmogorov-Smirnov and Lilliefors. H₀ is normality, so a small p-value indicates non-normal data.
aliases: Normality test, test for normality, Kolmogorov-Smirnov, Lilliefors, Ryan-Joiner
part_of: topic_gof_contingency
phase: Measure, Analyze
uses: normal_probability_plot
related: anderson_darling_test, shapiro_wilk_test, test_assumptions, non_normal_capability
bok: IASSC 2.2
:::
| Test | Notes |
|---|---|
| [[anderson_darling_test|Anderson-Darling]] | Default in many quality packages; weights the tails, which is important for capability |
| [[shapiro_wilk_test|Shapiro-Wilk]] | Very powerful, especially for n < 50 |
| Ryan-Joiner | Correlation of the data with normal scores; similar to Shapiro-Wilk |
| Kolmogorov-Smirnov / Lilliefors | Based on the maximum CDF distance; less powerful; Lilliefors corrects for estimated parameters |

### Interpreting them sensibly
- **Small samples:** tests have little power, so "p > 0.05" does not prove normality. Look at the plot.
- **Large samples:** tests flag trivial departures. Judge whether the departure matters for your purpose (means are robust; tail-based capability is not).
- Non-normality often has a process cause (mixtures, special causes, bounds). Investigate before transforming.

::: node anderson_darling_test
name: Anderson-Darling Test
type: Statistical Test
summary: A goodness-of-fit test, most often used for normality, that measures the weighted squared distance between the empirical and hypothesized cumulative distributions, with extra weight in the tails. A p-value below 0.05 indicates the data are unlikely to be normal.
aliases: AD test, Anderson Darling, A-squared
part_of: topic_gof_contingency
is_a: normality_tests
related: normal_probability_plot, non_normal_capability
phase: Measure, Analyze
:::
Software reports the AD statistic (A²) and a p-value. Smaller A² means a better fit. It is also used to **compare fits of different distributions** (normal, lognormal, Weibull…) in non-normal capability analysis: choose the distribution with the smallest AD (and a high p-value).

{{example:normality_ad}}

::: node shapiro_wilk_test
name: Shapiro-Wilk Test
type: Statistical Test
summary: A normality test based on the correlation between the ordered data and the expected normal order statistics (the W statistic). It is among the most powerful normality tests, particularly for small to moderate samples.
aliases: Shapiro Wilk, W test
part_of: topic_gof_contingency
is_a: normality_tests
alternative_to: anderson_darling_test
phase: Measure, Analyze
:::
W is close to 1 for normal data. Originally for n ≤ 50, it has been extended to large n (Royston). Pair it with a normal probability plot, and remember that the test's sensitivity grows with sample size.

<!-- ======================================================== NONPARAMETRIC -->
::: node nonparametric_tests
name: Nonparametric Tests (Overview)
type: Concept
summary: Distribution-free tests that use ranks or signs instead of raw values, and so make weaker assumptions about the population's shape. They test medians or distributions and are useful for skewed data, ordinal data, outliers and small samples.
aliases: Distribution-free tests, rank tests, non-parametric statistics
part_of: topic_nonparametric
related: test_selection_roadmap, test_assumptions
bok: ASQ CSSBB VI.B.8 · IASSC 3.5
requires: hypothesis_testing, median
:::
| Parametric test | Nonparametric counterpart |
|---|---|
| 1-sample t | [[one_sample_sign_test|Sign test]], [[wilcoxon_signed_rank_test|Wilcoxon signed-rank]] |
| Paired t | Wilcoxon signed-rank on the differences |
| 2-sample t | [[mann_whitney_test|Mann-Whitney]], [[moods_median_test|Mood's median]] |
| One-way ANOVA | [[kruskal_wallis_test|Kruskal-Wallis]], Mood's median |
| Randomized block ANOVA | [[friedman_test|Friedman]] |
| Pearson correlation | [[spearman_rank_correlation|Spearman]] |
| F / Bartlett | [[levenes_test|Levene]] (robust) |

**Trade-offs:** if the data really are normal, nonparametric tests lose some power (the Mann-Whitney test is about 95% as efficient as t). For heavy-tailed or skewed data they can be **more** powerful. Many still assume similar distribution shapes across groups when interpreted as tests of medians.

{{example:nonparametric_suite}}

::: node one_sample_sign_test
name: One-Sample Sign Test
type: Statistical Test
summary: The simplest nonparametric test of a median. It counts the observations above and below the hypothesized median and uses the binomial distribution with p = 0.5. It assumes only independence.
aliases: Sign test
part_of: topic_nonparametric
alternative_to: one_sample_t_test, wilcoxon_signed_rank_test
uses: binomial_distribution
phase: Analyze
:::
**Example:** the median response time target is ≤ 4 h. Of 15 tickets, 12 took more than 4 h. Under H₀ (median = 4 h), X ~ Binomial(15, 0.5), and P(X ≥ 12) = **0.018**, so reject: the median exceeds 4 h.

It is robust to any shape and to outliers, but uses only the direction of each value, so it has low power. Values equal to the median are dropped.

::: node wilcoxon_signed_rank_test
name: Wilcoxon Signed-Rank Test
type: Statistical Test
summary: A nonparametric test of whether the median of a symmetric distribution (or of paired differences) equals a hypothesized value. It ranks the absolute deviations and sums the ranks of the positive ones, which uses both sign and magnitude.
aliases: 1-sample Wilcoxon, Wilcoxon signed rank, paired Wilcoxon
part_of: topic_nonparametric
alternative_to: one_sample_t_test, paired_t_test, one_sample_sign_test
phase: Analyze
:::
**Example (paired differences, new − old cycle time savings in minutes):** 1.8, −0.4, 2.6, 1.1, 0.9, 3.2, −0.7, 1.5, 2.2, 0.6.
- Wilcoxon statistic = 4 (the sum of the ranks of the negative differences).
- Exact two-sided p = **0.014**, so there is a significant improvement.
- The paired t-test gives p = 0.010 on the same data.

It assumes the differences are symmetric around their median. It is more powerful than the sign test.

::: node mann_whitney_test
name: Mann-Whitney U Test
type: Statistical Test
summary: A nonparametric test comparing two independent groups by ranking all observations together and testing whether one group tends to have larger values. It is often interpreted as a test of equal medians when the distributions have similar shapes.
aliases: Mann-Whitney, Wilcoxon rank-sum test, U test
part_of: topic_nonparametric
phase: Analyze, Improve
alternative_to: two_sample_t_test, moods_median_test
bok: ASQ CSSBB VI.B.8 · IASSC 3.5
requires: nonparametric_tests
:::
```formula
U₁ = R₁ − n₁(n₁ + 1)/2       (R₁ = sum of ranks of group 1);  large samples: Z = (U − n₁n₂/2) / √(n₁n₂(n₁ + n₂ + 1)/12)
```
**Uses:** comparing skewed cycle times or waiting times between two sites; before vs after with independent samples; ordinal ratings from two groups. See the computed comparison in [[nonparametric_tests]].

::: node kruskal_wallis_test
name: Kruskal-Wallis Test
type: Statistical Test
summary: The nonparametric equivalent of one-way ANOVA. It ranks all observations from three or more independent groups and tests whether the mean ranks differ, using H ≈ χ² with k − 1 degrees of freedom.
aliases: Kruskal Wallis, H test, rank ANOVA
part_of: topic_nonparametric
alternative_to: one_way_anova, moods_median_test
requires: mann_whitney_test
phase: Analyze
:::
```formula
H = [12 / (N(N + 1))] · Σ (Rⱼ² / nⱼ) − 3(N + 1)
```
It is more powerful than Mood's median test for most distributions, but sensitive to outliers' ranks less than ANOVA is to their values. Follow up a significant result with pairwise Mann-Whitney tests (with a multiplicity correction) or Dunn's test.

::: node moods_median_test
name: Mood's Median Test
type: Statistical Test
summary: A nonparametric test of whether two or more groups have equal medians. It classifies each observation as above or below the overall median and applies a χ² test to the resulting contingency table. It is very robust to outliers but less powerful.
aliases: Mood's median, median test
part_of: topic_nonparametric
alternative_to: kruskal_wallis_test, mann_whitney_test
uses: chi_square_test_of_independence, median
bok: ASQ CSSBB VI.B.8 · IASSC 3.5
phase: Analyze
:::
**When to use it:** data with extreme outliers, or very different distribution shapes, where Kruskal-Wallis might mislead. It is also simple to explain: "what fraction of each group is above the overall median?"

::: node friedman_test
name: Friedman Test
type: Statistical Test
summary: The nonparametric equivalent of a randomized block (two-way, no-interaction) ANOVA. It ranks the treatments within each block (for example each operator or each day) and tests whether the treatments differ consistently.
aliases: Friedman, Friedman rank test
part_of: topic_nonparametric
alternative_to: randomized_block_design, two_way_anova
phase: Analyze
:::
**Example:** 4 work methods are each tried by 5 operators (the blocks), measuring throughput.
- Ranking the methods within each operator gives the same order every time (method 1 best, method 4 worst).
- Friedman χ² = **15.0**, df = 3, p = **0.0018**, so the methods differ significantly.
- The analysis removes the large differences between operators without assuming normality.

::: node runs_test
name: Runs Test
type: Statistical Test
summary: A test of randomness for time-ordered data. It counts runs (consecutive points on the same side of the median) and checks for too few runs (clustering, shifts, trends) or too many (oscillation, mixtures).
aliases: Wald-Wolfowitz runs test, runs about the median, test for randomness
part_of: topic_nonparametric
related: run_chart, control_chart, test_assumptions
phase: Measure, Control
:::
```formula
Expected runs μ_r = 2n₁n₂/(n₁ + n₂) + 1        σ_r² = 2n₁n₂(2n₁n₂ − n₁ − n₂) / ((n₁ + n₂)²(n₁ + n₂ − 1))
Z = (r − μ_r)/σ_r     (n₁, n₂ = points above / below the median)
```
**Uses:** checking independence and randomness before applying tests that assume it, and as the statistical engine of [[run_chart|run charts]] (clustering vs mixtures). See the computed run chart example.
