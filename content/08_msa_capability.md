<!-- domain: measure -->
# Measurement System Analysis & Process Capability

<!-- ================================================================ MSA -->
::: node measurement_system_analysis
name: Measurement System Analysis (MSA)
type: Methodology
summary: A set of studies that quantify how much of the observed variation comes from the measurement system itself (gage, people, method, environment), checking its accuracy (bias, linearity, stability) and precision (repeatability, reproducibility) before its data are trusted for decisions.
aliases: MSA, gauge study, measurement systems analysis
part_of: topic_msa
phase: Measure, Control
uses: gage_rr, attribute_agreement_analysis, bias, linearity, measurement_stability, type_1_gage_study
related: aiag_msa_manual, measurement_error_impact, case_hubble_mirror
requires: variance, standard_deviation
bok: ASQ CSSBB V.C · IASSC 2.3
:::
### Why MSA comes first
```formula
σ²_observed = σ²_process + σ²_measurement
```
If the measurement variation is large, you can wrongly reject good parts and accept bad ones, misjudge capability, miss real improvements, or "see" effects that are only measurement noise. **Every decision in DMAIC rests on data**, so validate the measurement system *before* the baseline.

### What a measurement system includes
The gage or instrument, the people (appraisers), the method or procedure, the parts and fixtures, the environment (temperature, vibration, lighting), the software, and the reference standards. It is a *process* that produces measurements.

### Properties
| Location (accuracy) | Width (precision) |
|---|---|
| [[bias|Bias]]: average offset from the reference | [[repeatability|Repeatability]] (EV): same person, same part, repeated |
| [[linearity|Linearity]]: bias changes across the range | [[reproducibility|Reproducibility]] (AV): differences between people / setups |
| [[measurement_stability|Stability]]: bias changes over time | Combined in [[gage_rr|Gage R&R]] |

### Choosing the study
| Situation | Study |
|---|---|
| Continuous data, non-destructive | Crossed [[gage_rr]] (+ [[bias]], [[linearity]], [[measurement_stability|stability]]) |
| Destructive test | [[gage_rr_nested|Nested GR&R]] |
| Quick check of gage capability on one reference | [[type_1_gage_study]] |
| Pass/fail or categorical judgments (visual inspection, call coding) | [[attribute_agreement_analysis]] |
| Transactional data (system timestamps, codes) | Audit samples against source records; check [[operational_definition|definitions]] |

### When to do MSA
Before collecting baseline data · with new or repaired gages · when a new operator or method is introduced · in Control, to re-verify ([[measurement_system_reanalysis]]) · periodically, per the [[control_plan]].

::: node accuracy_vs_precision
name: Accuracy vs Precision
type: Concept
summary: Accuracy is how close the average measurement is to the true (reference) value (bias). Precision is how close repeated measurements are to each other (variation). A measurement system needs both.
aliases: Accuracy and precision, trueness, precision
part_of: topic_msa
related: bias, repeatability, reproducibility
:::
| | **Precise** (small spread) | **Imprecise** (large spread) |
|---|---|---|
| **Accurate** (centred on truth) | ✔ Ideal | Right on average, but individual readings unreliable |
| **Inaccurate** (offset) | Consistent but wrong; often fixable by calibration | Worst case |

Picture shots on a target: tight clusters are precise, clusters centred on the bull's-eye are accurate. ISO uses **trueness** for closeness of the mean and **accuracy** for the overall closeness of individual results (trueness plus precision).

::: node bias
name: Bias
type: Metric
summary: The difference between the observed average of repeated measurements of a part and its reference (true) value. It is a systematic error, assessed with a bias study and a one-sample t-test.
aliases: Measurement bias, systematic error, offset
part_of: topic_msa
is_a: accuracy_vs_precision
related: linearity, calibration, one_sample_t_test, case_hubble_mirror
bok: ASQ CSSBB V.C
phase: Measure
:::
### Bias study
1. Obtain a reference part with a known value (measured in a metrology lab).
2. One appraiser measures it n ≥ 10 times (more is better), under normal conditions.
3. Compute bias = x̄ − reference. Test H₀: bias = 0 with t = bias ÷ (s ÷ √n), df = n − 1.
4. Judge practical size: %bias = |bias| ÷ process variation (6σ) or ÷ tolerance.

### Example
Reference = 6.000 mm. 15 measurements give x̄ = 6.012 mm and s = 0.008 mm.

- Bias = +0.012 mm, t = 0.012 ÷ (0.008/√15) = 5.81, p < 0.001: statistically significant.
- With a tolerance of 0.20 mm, %bias = 6%.
- Action: recalibrate or correct by −0.012 mm. Investigate the cause (worn anvil, zero setting).

::: node linearity
name: Linearity
type: Metric
summary: The change in measurement bias across the operating range of a gage. It is assessed by measuring several reference parts spanning the range and regressing bias on reference value; a non-zero slope indicates a linearity problem.
aliases: Gage linearity, linearity and bias study
part_of: topic_msa
is_a: accuracy_vs_precision
uses: simple_linear_regression
related: bias, calibration
bok: ASQ CSSBB V.C
phase: Measure
:::
### Study design (AIAG)
At least 5 reference parts covering the gage's operating range, each measured at least 10 times, in random order. Compute the bias for each measurement and regress bias on the reference value:

```formula
bias = a + b × reference
Linearity = |b| × (process variation)      %Linearity = |b| × 100
```
If the slope b is significantly different from 0 (t-test on the slope), the gage has a linearity problem: it reads differently at the low and high ends. Fix it by recalibrating across the range or by restricting use to a sub-range.

{{example:linearity_bias}}

::: node measurement_stability
name: Measurement Stability (Drift)
type: Metric
summary: The change in a measurement system's bias over time. It is assessed by periodically measuring a master (reference) part and plotting the results on a control chart; an in-control chart indicates a stable measurement system.
aliases: Stability, gage drift, gage stability
part_of: topic_msa
uses: control_chart, xbar_r_chart
related: bias, calibration
phase: Measure
:::
**Study:** measure the same master part (for example 3–5 readings) at regular intervals (each shift or day) for 20+ periods. Plot an [[xbar_r_chart|X̄-R chart]] (or I-MR).

- Points beyond the limits or trends mean drift (wear, temperature, contamination). Find the cause and set the calibration interval accordingly.
- The R chart also monitors repeatability over time.

Often combined with the [[control_plan]] as a daily "gage check".

::: node repeatability
name: Repeatability (Equipment Variation)
type: Metric
summary: Variation in measurements obtained when one appraiser measures the same characteristic on the same part repeatedly with the same gage under the same conditions. It reflects the gage's inherent precision (within-system variation).
aliases: EV, equipment variation, within-appraiser variation, test-retest
part_of: topic_msa
is_a: accuracy_vs_precision
related: reproducibility, gage_rr
phase: Measure
:::
In a GR&R ANOVA, σ²_repeatability = MS_error (the residual). In the average-and-range method, EV = R̄ × K₁ (with K₁ = 1/d₂*).

**High repeatability error suggests:** a worn or poorly maintained gage, an unstable fixture, poor part locating, environmental noise, or within-part variation (measuring different spots on a non-round shaft).

::: node reproducibility
name: Reproducibility (Appraiser Variation)
type: Metric
summary: Variation in the average measurements made by different appraisers (or different setups, labs or fixtures) measuring the same parts with the same gage. It reflects differences in method and technique between people or conditions.
aliases: AV, appraiser variation, between-appraiser variation, operator variation
part_of: topic_msa
is_a: accuracy_vs_precision
related: repeatability, gage_rr
phase: Measure
:::
In a GR&R ANOVA, reproducibility = σ²_operator + σ²_operator×part.

**High reproducibility error suggests:** an unclear or unwritten method (where to measure, how much force, how to read the scale), inadequate training, a parallax or scale-reading difference, different fixtures, or a lack of an [[operational_definition]]. An **operator × part interaction** means operators measure some parts differently (for example one operator struggles with small parts).

::: node gage_rr
name: Gage Repeatability & Reproducibility (GR&R)
type: Tool
summary: The standard MSA study for continuous measurements. Typically 10 parts spanning the process range are measured 2–3 times each by 3 appraisers in random, blind order. Variance components separate repeatability, reproducibility and part-to-part variation, reported as %Contribution, %Study Variation, %Tolerance and the number of distinct categories.
aliases: GR&R, Gage R&R, Gauge R&R, Gage R and R, crossed gage R&R, ANOVA gage study
part_of: topic_msa
phase: Measure, Control
uses: repeatability, reproducibility, two_way_anova, variance_components
related: msa_acceptance_criteria, ndc, aiag_msa_manual
bok: ASQ CSSBB V.C · IASSC 2.3
requires: measurement_system_analysis, two_way_anova, variance_components
:::
### Study design (crossed)
1. Select **10 parts** that represent the **full range** of process variation. Do not pick 10 nearly identical parts: that underestimates part variation and makes the gage look bad.
2. Select **3 appraisers** who normally use the gage.
3. Each appraiser measures each part **2–3 times** in **random order**, **blind** (they should not know which part it is or their previous readings).
4. Analyze with the **ANOVA method**, which is preferred because it estimates the operator×part interaction. The **average & range method** is a simpler alternative.

### ANOVA variance components (p parts, o operators, r replicates)
```formula
σ²_repeatability = MS_E
σ²_interaction   = (MS_OP − MS_E) / r
σ²_operator      = (MS_O − MS_OP) / (p·r)
σ²_part          = (MS_P − MS_OP) / (o·r)
σ²_GRR = σ²_repeatability + σ²_operator + σ²_interaction ;  σ²_total = σ²_GRR + σ²_part
```
Negative estimates are set to 0. If the interaction is not significant (commonly p > 0.25), it is pooled into the error term and the model is refitted.

### Metrics
```formula
%Contribution = σ²_GRR / σ²_total × 100
%Study Var    = σ_GRR / σ_total × 100            (ratio of standard deviations, i.e. of 6σ)
%Tolerance    = 6σ_GRR / (USL − LSL) × 100
ndc           = 1.41 × σ_part / σ_GRR  (truncate to integer)
```
See [[msa_acceptance_criteria]]: %Study Var or %Tolerance < 10% is good, 10–30% is marginal, > 30% is unacceptable, and ndc ≥ 5.

### Reading the graphs
- **Components of variation:** most of the variation should be part-to-part.
- **R chart by operator:** should be in control; an out-of-control range means an inconsistent appraiser.
- **X̄ chart by operator:** should be mostly **out of control**. The limits come from measurement error, so a good gage distinguishes the parts.
- **By-operator box plots / interaction plot:** reveal offsets between operators or interactions.

### Which denominator?
Use **%Study Var** (process variation) when the gage is used for **process control and improvement**, and **%Tolerance** when it is used to **accept or reject product**. A gage can pass one and fail the other.

{{example:gage_rr_anova}}

::: node gage_rr_nested
name: Nested Gage R&R (Destructive Testing)
type: Tool
summary: A Gage R&R design for destructive or one-time measurements, where each part can be measured only once. Each appraiser measures different (but assumed homogeneous) parts from a common batch, so parts are nested within appraisers and the operator×part interaction cannot be estimated.
aliases: Nested GR&R, destructive gage study, hierarchical gage R&R
part_of: topic_msa
is_a: gage_rr
uses: variance_components
phase: Measure
:::
### When to use it
Tensile and burst tests, chemical assays, crash tests, taste tests: any measurement that destroys or changes the part.

### Design
- Create batches of very similar "parts", for example consecutive pieces from the same production lot, or splits of one homogeneous sample.
- Each operator gets their own batches, and each batch provides several pieces for "repeated" measurements.
- The model is: measurement = operator + part(operator) + error.

**Key assumption:** pieces within a batch are essentially identical, so within-batch variation is attributed to repeatability. If that is false, repeatability is overestimated (a conservative result).

::: node msa_acceptance_criteria
name: MSA Acceptance Criteria
type: Concept
summary: Commonly used (AIAG) guidelines for judging a measurement system: %GR&R (study variation or tolerance) under 10% acceptable, 10–30% possibly acceptable depending on the application, over 30% unacceptable; %Contribution under 1% / 1–9% / over 9%; number of distinct categories ≥ 5.
aliases: GR&R criteria, 10-30 rule, MSA acceptance, %GRR guidelines
part_of: topic_msa
related: gage_rr, ndc, aiag_msa_manual, attribute_agreement_analysis
:::
| Metric | Acceptable | Marginal (conditional) | Unacceptable |
|---|---|---|---|
| %Study Var or %Tolerance | < 10% | 10–30% | > 30% |
| %Contribution (variance) | < 1% | 1–9% | > 9% |
| ndc | ≥ 5 | 2–4 (gross control only) | 1 (cannot distinguish parts) |
| Attribute effectiveness (vs standard) | ≥ 90% | 80–90% | < 80% |
| Kappa | ≥ 0.9 (excellent) / ≥ 0.75 (good) | 0.40–0.75 | < 0.40 |

**Notes**
- 10% of study variation corresponds to 1% of variance (contribution), and 30% to 9%, because variances are squares of standard deviations.
- "Marginal" acceptance depends on the importance of the characteristic, the cost of a better gage, and how the data will be used.
- Bias, linearity and stability should not be statistically significant, or should be small relative to tolerance.

::: node ndc
name: Number of Distinct Categories (ndc)
type: Metric
summary: The number of non-overlapping groups (with roughly 97% confidence) into which a measurement system can divide the process variation, ndc = 1.41 × σ_part ÷ σ_GRR, truncated. It should be at least 5.
aliases: NDC, distinct categories, discrimination ratio
part_of: topic_msa
uses: gage_rr
related: msa_acceptance_criteria, resolution_discrimination
phase: Measure
:::
```formula
ndc = √2 × (σ_part / σ_GRR) ≈ 1.41 × (PV / GRR)
```
| ndc | Meaning |
|---|---|
| 1 | Cannot distinguish one part from another; useless for process control |
| 2 | Can only sort into two groups ("high/low"), like attribute data |
| 3–4 | Coarse distinctions only |
| ≥ 5 | Adequate for process control and improvement |

**Example:** σ_part = 0.050 mm and σ_GRR = 0.012 mm give ndc = 1.41 × 4.17 = 5.9, so **ndc = 5** (acceptable).

::: node resolution_discrimination
name: Resolution & Discrimination (Rule of Ten)
type: Concept
summary: The smallest change a measurement instrument can detect and display. As a rule of thumb (the rule of ten) the resolution should be no more than one-tenth of the tolerance or of the process spread (6σ), so the instrument can discriminate meaningful differences.
aliases: Rule of ten, 10 to 1 rule, gage resolution, effective resolution, discrimination
part_of: topic_msa
related: ndc, gage_rr, data_integrity
:::
**Example:** tolerance ±0.05 mm (0.10 mm total) needs resolution ≤ 0.01 mm, so a micrometer reading to 0.001 mm is preferred over a caliper reading to 0.02 mm.

**Detecting inadequate resolution:** on a range chart from a GR&R or SPC study, if **fewer than 5 distinct range values** appear within the control limits, or if more than a quarter of the ranges are zero, discrimination is inadequate (AIAG guidance). Data then look "chunky" (stacked values), and capability and control charts become unreliable.

::: node type_1_gage_study
name: Type 1 Gage Study (Cg, Cgk)
type: Tool
summary: A quick gage-capability study in which one operator measures a single reference part many times (typically 25–50). It yields Cg (precision relative to tolerance) and Cgk (precision plus bias), usually required to be ≥ 1.33 before a full GR&R.
aliases: Type 1 study, Cg Cgk, gage capability, VDA 5 type 1
part_of: topic_msa
phase: Measure
related: bias, repeatability, gage_rr
:::
```formula
Cg  = (0.2 × T) / (6 × s)                  T = tolerance (USL − LSL)
Cgk = (0.1 × T − |x̄ − x_ref|) / (3 × s)    requirement typically ≥ 1.33
```
This is the common automotive form (Bosch, VDA 5), using 20% of the tolerance and a 6s spread. Some company standards use other percentages.

**Example:** T = 0.20 mm, 50 readings of a reference (x_ref = 10.000) give x̄ = 10.002 and s = 0.0015.
- Cg = 0.04 ÷ 0.009 = **4.44**.
- Cgk = (0.02 − 0.002) ÷ 0.0045 = **4.00**.

The gage is capable, so proceed to the GR&R with appraisers. A Type 1 study only checks gage repeatability and bias; it tells you nothing about appraiser effects or performance across the part range.

::: node attribute_agreement_analysis
name: Attribute Agreement Analysis
type: Tool
summary: The MSA method for pass/fail or categorical judgments (visual inspection, call classification, defect coding). Several appraisers rate known items repeatedly, and the study measures agreement within each appraiser, between appraisers and against a known standard, using percentages and kappa.
aliases: Attribute MSA, attribute gage R&R, AAA, attribute agreement
part_of: topic_msa
phase: Measure, Control
uses: kappa_statistic
related: msa_acceptance_criteria, discrete_data, operational_definition
bok: ASQ CSSBB V.C · IASSC 2.3
:::
### Study design
- 30–50+ items with a **known standard** decided by an expert or a precise test. Include a good mix of clearly good, clearly bad and **borderline** items, since the borderline ones are where disagreement happens.
- 2–3 appraisers rate every item 2–3 times, in random order and blind.

### Metrics
| Metric | Question |
|---|---|
| Within-appraiser agreement | Does each appraiser agree with themselves? (repeatability) |
| Each appraiser vs standard | Is each appraiser right? (accuracy) |
| Between-appraisers agreement | Do appraisers agree with each other? (reproducibility) |
| All appraisers vs standard | Does the whole system get it right? |
| **Miss rate** | % of bad items accepted (consumer's risk), which should be very low |
| **False alarm rate** | % of good items rejected (producer's risk) |
| **Kappa** | Agreement corrected for chance ([[kappa_statistic]]) |

Ordinal ratings (for example severity 1–5) use **Kendall's coefficient of concordance** (and correlation with the standard), which credits near-misses.

### Typical improvements
A clear [[operational_definition]] with photos of limit samples (boundary samples), better lighting and magnification, training, or replacing judgment with measurement or automation.

{{example:attribute_kappa}}

::: node kappa_statistic
name: Kappa Statistic (Cohen's / Fleiss')
type: Metric
summary: A measure of agreement between raters for categorical data that corrects for agreement expected by chance, κ = (Po − Pe) ÷ (1 − Pe). 1 is perfect agreement and 0 is chance-level agreement.
aliases: Cohen's kappa, Fleiss' kappa, kappa
part_of: topic_msa
related: attribute_agreement_analysis, conditional_probability
phase: Measure
:::
```formula
κ = (Pₒ − Pₑ) / (1 − Pₑ)       Pₒ = observed agreement,  Pₑ = agreement expected by chance
```
**Hand example (two inspectors, 100 parts):** both pass 70, both fail 15, A pass and B fail 10, A fail and B pass 5.
- Pₒ = (70 + 15) ÷ 100 = 0.85.
- A passes 80%, B passes 75%, so Pₑ = 0.80 × 0.75 + 0.20 × 0.25 = 0.65.
- κ = (0.85 − 0.65) ÷ (1 − 0.65) = **0.57**.

85% raw agreement sounds good, but much of it is expected by chance, and kappa reveals only moderate agreement.

**Interpretation (Landis & Koch):** < 0 poor · 0–0.20 slight · 0.21–0.40 fair · 0.41–0.60 moderate · 0.61–0.80 substantial · 0.81–1.00 almost perfect. In MSA practice, κ ≥ 0.75 is usually considered good and ≥ 0.90 excellent.

**Cohen's κ** is for two raters, **Fleiss' κ** for more than two.

::: node calibration
name: Calibration
type: Concept
summary: Comparing a measuring instrument with a reference standard of known (better) accuracy under specified conditions, documenting the deviation and adjusting if necessary. It is performed at defined intervals, with results traceable to national standards.
aliases: Gage calibration, calibration interval, calibration system
part_of: topic_msa
related: metrology_traceability, bias, linearity, measurement_stability
bok: ASQ CSSBB V.C.2
:::
### A calibration system includes
An inventory of gages with unique IDs · calibration procedures · intervals based on usage, risk and stability history · reference standards traceable to national standards ([[metrology_traceability]]) · status labels (calibrated, due date, "do not use") · records · recall and out-of-tolerance investigation (were products measured with a bad gage?) · environmental control.

### Accuracy ratio
The standard should be considerably more accurate than the instrument being calibrated. Historically 10:1 was used. A **4:1 test uncertainty ratio** is a common minimum today.

### Calibration is not MSA
Calibration checks **accuracy at specific points** under controlled conditions. It says nothing about **repeatability with real parts, reproducibility between appraisers, or performance in the shop environment**. A calibrated gage can still fail a GR&R.

::: node metrology_traceability
name: Metrology & Traceability
type: Concept
summary: Metrology is the science of measurement. Traceability is the property of a measurement result whereby it can be related to a reference (ultimately the SI units realized by national metrology institutes) through an unbroken, documented chain of calibrations, each contributing a stated uncertainty.
aliases: Traceability, metrology, SI units, NIST traceable
part_of: topic_msa
related: calibration, measurement_uncertainty
:::
**Chain:** SI definition → national metrology institute (NIST, PTB, NPL…) primary standards → accredited calibration labs (ISO/IEC 17025) → company reference standards → working gages → product measurements. Each link adds uncertainty.

**Real fact:** since the SI redefinition that took effect on 20 May 2019, all seven SI base units are defined by fixed values of physical constants. For example, the kilogram is now defined via the Planck constant instead of a physical artefact kept near Paris.

::: node measurement_uncertainty
name: Measurement Uncertainty
type: Concept
summary: A parameter characterizing the dispersion of values that could reasonably be attributed to the measured quantity. It is evaluated per the GUM by combining Type A (statistical) and Type B (other) uncertainty components and is reported as an expanded uncertainty (for example ± U at k = 2, about 95%).
aliases: GUM, uncertainty budget, expanded uncertainty, Type A Type B uncertainty
part_of: topic_msa
related: metrology_traceability, calibration, measurement_error_impact
:::
### Uncertainty budget
```formula
u_c = √( Σ (cᵢ · uᵢ)² )        (independent components, cᵢ = sensitivity coefficients)
U   = k · u_c                  (k = 2 ≈ 95% coverage)
```
**Example: measuring a 10 mm gauge block with a micrometer**
| Source | Type | Standard uncertainty (mm) |
|---|---|---|
| Repeatability (s of 10 readings) | A | 0.0015 |
| Calibration of the micrometer (certificate U = 0.002, k = 2) | B | 0.0010 |
| Resolution 0.001 mm (rectangular: 0.001/√12) | B | 0.0003 |
| Temperature effects | B | 0.0008 |
| **Combined u_c** | | √(0.0015² + 0.0010² + 0.0003² + 0.0008²) = **0.0020** |
| **Expanded U (k = 2)** | | **± 0.0040 mm** |

**Use in conformance decisions:** near a specification limit, the result ± U may straddle the limit. **Guard banding** (shrinking the acceptance zone by U) reduces the risk of accepting nonconforming product.

::: node measurement_error_impact
name: Impact of Measurement Error
type: Concept
summary: How measurement variation distorts decisions. It inflates observed variation (lowering apparent capability), causes misclassification of parts near specification limits (false accepts and rejects), and reduces the power of control charts and hypothesis tests.
aliases: Effect of gage error, misclassification, observed vs actual capability
part_of: topic_msa
related: measurement_system_analysis, cp, producers_consumers_risk
:::
### Effect on capability
```formula
σ_obs² = σ_actual² + σ_ms²    ⇒    Cp_actual = Cp_obs / √(1 − (%GRR_studyvar/100)²)
```
With %GRR = 30% of study variation, the actual Cp is about **1.05 ×** the observed Cp. With %GRR = 50%, it is about **1.15 ×**. A poor gage makes a good process look worse.

### Misclassification near the specification limits
Parts whose true value lies within a few σ_ms of a limit can be measured on the wrong side of it:
- **False reject** (good part scrapped): producer's risk, which costs money.
- **False accept** (bad part shipped): consumer's risk, which risks failures and complaints.

### Effect on analysis
Measurement noise adds to the error term, which lowers the power of [[hypothesis_testing|tests]] and [[design_of_experiments|DOE]] and widens control limits, so real shifts go undetected. A gross **bias** can make everything look fine while it is not (see [[case_hubble_mirror]]).

<!-- ========================================================= CAPABILITY -->
::: node process_capability
name: Process Capability
type: Concept
summary: The ability of a stable process to produce output within specification limits, quantified by comparing the voice of the customer (specification width) with the voice of the process (natural variation). It is expressed as capability indices (Cp, Cpk, Pp, Ppk, Cpm), defect rates (PPM, DPMO) or Z-values.
aliases: Capability analysis, capability study, process performance
part_of: topic_process_capability
phase: Measure, Improve, Control
requires: process_stability, normal_distribution, specification_limits, measurement_system_analysis
uses: cp, cpk, pp, ppk, cpm, z_bench
related: voice_of_process, sigma_level
bok: ASQ CSSBB V.F · IASSC 2.4
:::
### The indices at a glance
| Index | Formula | Uses σ | Centring considered? | Meaning |
|---|---|---|---|---|
| [[cp|Cp]] | (USL − LSL) / 6σ_w | within (short-term) | No | Potential capability |
| [[cpk|Cpk]] | min(USL − μ, μ − LSL) / 3σ_w | within | Yes | Actual short-term capability |
| [[pp|Pp]] | (USL − LSL) / 6σ_o | overall (long-term) | No | Potential performance |
| [[ppk|Ppk]] | min(USL − μ, μ − LSL) / 3σ_o | overall | Yes | Actual long-term performance |
| [[cpm|Cpm]] | (USL − LSL) / 6√(σ² + (μ − T)²) | – | Distance from **target** | Taguchi-style capability |

### Index ↔ expected defect rate (normal, centred, two-sided)
| Cp = Cpk | Nonconforming PPM | Short-term "sigma" (3 × Cpk) |
|---|---|---|
| 0.67 | 45,500 | 2σ |
| 1.00 | 2,700 | 3σ |
| 1.33 | 63 | 4σ |
| 1.50 | 6.8 | 4.5σ |
| 1.67 | 0.57 | 5σ |
| 2.00 | 0.002 | 6σ |

### Common requirements
Many industries require Cpk ≥ 1.33 for ongoing production. Automotive PPAP has historically asked for Ppk ≥ 1.67 for initial process studies: Ppk between 1.33 and 1.67 may be acceptable, and below 1.33 is not.

### Rules
1. **Stability first.** Capability predicts the future only for an in-control process.
2. **Check the distribution.** Normal-based indices are wrong for skewed data ([[non_normal_capability]]).
3. **Validate the gage** ([[measurement_system_analysis|MSA]]).
4. **Use enough data:** at least 100 individual values (or 25 subgroups of 4–5), and report confidence intervals.
5. Report the **within vs overall** comparison ([[within_vs_overall_sigma]]).

::: node specification_limits
name: Specification Limits (USL, LSL, Target)
type: Concept
summary: The customer- or engineering-defined boundaries of acceptable output for a characteristic (upper and lower specification limits, plus a target or nominal value). They express the voice of the customer and are distinct from control limits.
aliases: Specs, USL, LSL, tolerance, nominal, target value
part_of: topic_process_capability
contrasts_with: control_limits
related: ctq, voice_of_customer, tolerance_design, control_vs_spec_limits
:::
- **Two-sided:** for example a diameter of 25.00 ± 0.05 mm (LSL 24.95, USL 25.05, target 25.00).
- **One-sided:** for example a cycle time ≤ 48 h (USL only), or a strength ≥ 400 MPa (LSL only). Use Cpu or Cpl ([[cpk]]).
- **Tolerance** = USL − LSL.
- Specifications come from **customers, function and engineering** ([[tolerance_design]]), not from what the process happens to do.

**Mistake to avoid:** drawing specification limits on an X̄ chart (averages vary less than individuals, so the comparison is meaningless). See [[control_vs_spec_limits]].

::: node cp
name: Cp (Process Capability Ratio)
type: Metric
summary: Potential short-term capability, Cp = (USL − LSL) ÷ 6σ_within. It compares the specification width with the natural process spread and ignores where the process is centred.
aliases: Cp, process potential index, capability ratio
part_of: topic_process_capability
measures: process_capability
uses: specification_limits, within_vs_overall_sigma
contrasts_with: cpk
related: pp
bok: ASQ CSSBB V.F.1 · IASSC 2.4
requires: process_capability, within_vs_overall_sigma
phase: Measure, Control
:::
```formula
Cp = (USL − LSL) / (6 σ_within)          Capability ratio Cr = 1 / Cp
```
- Cp = 1: the process spread exactly fills the tolerance. Cp = 2: the spread uses half the tolerance (6σ short-term if centred).
- Cp shows the *best possible* Cpk if the process were perfectly centred. If Cp is good but Cpk is poor, **centre the process** (usually easy). If Cp itself is poor, **reduce the variation** (a DMAIC/DOE project).
- It is undefined for one-sided specifications.

**Example:** tolerance 0.10 mm, σ_within = 0.012 mm gives Cp = 0.10 ÷ 0.072 = **1.39**.

::: node cpk
name: Cpk (Process Capability Index)
type: Metric
summary: Actual short-term capability, which accounts for both spread and centring: Cpk = min[(USL − μ) ÷ 3σ_within, (μ − LSL) ÷ 3σ_within]. It measures the distance from the mean to the nearest specification limit in units of 3σ.
aliases: Cpk, Cpu, Cpl, process capability index
part_of: topic_process_capability
measures: process_capability
uses: specification_limits, within_vs_overall_sigma, mean
contrasts_with: ppk
related: cp, z_bench, sigma_level
bok: ASQ CSSBB V.F.1 · IASSC 2.4
requires: cp
phase: Measure, Control
:::
```formula
Cpu = (USL − μ̂) / (3σ̂_w)      Cpl = (μ̂ − LSL) / (3σ̂_w)      Cpk = min(Cpu, Cpl)
Cpk = Cp (1 − k),   k = |m − μ| / ((USL − LSL)/2),   m = midpoint of the specs
Approx. 95% CI (Bissell):  Cpk ± 1.96 √( 1/(9n) + Cpk² / (2(n − 1)) )
```
### Interpretation
- Cpk ≤ Cp always, with equality when the process is centred.
- Cpk < 1: some output is outside specification. Cpk = 1.33: the nearest limit is 4σ away.
- Z_min = 3 × Cpk is the distance to the nearest limit in σ units, so Cpk = 2 corresponds to 6σ short-term.
- Small samples give very uncertain Cpk. With n = 30 and Cpk = 1.33, the 95% CI is roughly 0.97–1.69. Do not over-interpret Cpk computed from 20 parts.

### Worked example (hand)
μ = 25.010, σ_w = 0.012, LSL = 24.95, USL = 25.05.
- Cpu = (25.05 − 25.010) ÷ 0.036 = 1.11 and Cpl = (25.010 − 24.95) ÷ 0.036 = 1.67, so **Cpk = 1.11** (limited by the USL).
- Cp = 0.10 ÷ 0.072 = 1.39. Centring the process would raise Cpk to 1.39.

{{example:capability_shaft}}

::: node pp
name: Pp (Process Performance Ratio)
type: Metric
summary: Potential long-term performance, Pp = (USL − LSL) ÷ 6σ_overall. It uses the overall (total) standard deviation, which includes shifts and drifts between subgroups.
aliases: Pp, process performance index
part_of: topic_process_capability
measures: process_capability
contrasts_with: cp
related: ppk, within_vs_overall_sigma
bok: ASQ CSSBB V.F.2
requires: process_capability, within_vs_overall_sigma
phase: Measure, Control
:::
```formula
Pp = (USL − LSL) / (6 s_overall),    s_overall = √( Σ(xᵢ − x̄)² / (N − 1) )
```
Pp ≈ Cp means there is little between-subgroup variation (a stable process). Pp ≪ Cp reveals shifts and drift over time: the process is unstable or has strong between-subgroup variation, so investigate before claiming capability.

::: node ppk
name: Ppk (Process Performance Index)
type: Metric
summary: Actual long-term performance, Ppk = min[(USL − x̄) ÷ 3s_overall, (x̄ − LSL) ÷ 3s_overall]. It reflects what the customer actually received over the study period, including centring and all sources of variation.
aliases: Ppk, process performance index
part_of: topic_process_capability
measures: process_capability
contrasts_with: cpk
related: pp, within_vs_overall_sigma, sigma_shift
bok: ASQ CSSBB V.F.2
requires: pp, cpk
phase: Measure, Control
:::
```formula
Ppk = min( (USL − x̄) / (3 s_overall),  (x̄ − LSL) / (3 s_overall) )
```
- Ppk ≤ Pp, and usually Ppk ≤ Cpk.
- **Cpk vs Ppk:** Cpk says what the process *could* do if between-subgroup shifts were eliminated. Ppk says what it *did* do. A big gap means stability problems: fix the special causes and drift.
- Often requested in PPAP and supplier initial studies (Ppk ≥ 1.67).

::: node cpm
name: Cpm (Taguchi Capability Index)
type: Metric
summary: A capability index that penalizes deviation of the process mean from the target value T, Cpm = (USL − LSL) ÷ 6√(σ² + (μ − T)²). It is consistent with Taguchi's quadratic loss philosophy.
aliases: Cpm, Taguchi index, Chan-Cheng-Spiring index
part_of: topic_process_capability
measures: process_capability
related: taguchi_loss_function, cpk, case_sony_color_density
requires: cpk, taguchi_loss_function
phase: Measure, Control
:::
```formula
Cpm = (USL − LSL) / ( 6 √( σ² + (μ − T)² ) )  =  Cp / √( 1 + ((μ − T)/σ)² )
```
**Example:** Cp = 1.39 (σ = 0.012) with the mean 0.010 above target T = 25.000 gives Cpm = 1.39 ÷ √(1 + (0.010/0.012)²) = 1.39 ÷ 1.30 = **1.07**.

**Use it** when being on target matters (fit, appearance, performance), not just being inside the specifications. See the Sony example in [[case_sony_color_density]].

::: node z_bench
name: Z-Bench (Benchmark Z)
type: Metric
summary: A capability measure that converts the total probability of nonconformance (both tails) into a single equivalent one-sided Z value, Z_bench = Φ⁻¹(1 − P_total). It enables comparison with the sigma-level scale.
aliases: Z.bench, benchmark Z, Z.USL, Z.LSL, Z score capability
part_of: topic_process_capability
measures: process_capability
uses: standard_normal_z
related: sigma_level, cpk
phase: Measure, Control
:::
```formula
Z_USL = (USL − μ)/σ     Z_LSL = (μ − LSL)/σ
P_total = Φ(−Z_USL) + Φ(−Z_LSL)
Z_bench = Φ⁻¹(1 − P_total)
```
**Example:** Z_USL = 3.33 and Z_LSL = 5.00 give P_total = 0.000434 + 0.0000003 ≈ 0.000434, so Z_bench ≈ **3.33** (≈ 434 PPM).

Z_bench (within) ≈ "short-term Z". Z_bench (overall) ≈ "long-term Z". The difference estimates the real shift (compare with the conventional 1.5, see [[sigma_shift]]).

::: node within_vs_overall_sigma
name: Within vs Overall Standard Deviation (Short- vs Long-Term)
type: Concept
summary: σ_within (short-term) is estimated from variation inside rational subgroups (R̄/d₂, s̄/c₄, pooled s, or MR̄/1.128) and drives Cp and Cpk. σ_overall (long-term) is the standard deviation of all the data and drives Pp and Ppk. The gap between them measures between-subgroup variation such as shifts and drift.
aliases: Short-term vs long-term variation, sigma within, sigma overall, sigma ST LT
part_of: topic_process_capability
uses: control_chart_constants, rational_subgrouping
related: cp, pp, cpk, ppk, sigma_shift
bok: ASQ CSSBB V.F.3
requires: standard_deviation, rational_subgrouping
:::
### Estimators of σ_within
| Data structure | Estimator |
|---|---|
| Subgroups, using ranges | σ̂ = R̄ / d₂ (d₂ depends on subgroup size n; 2.326 for n = 5) |
| Subgroups, using SDs | σ̂ = s̄ / c₄ (c₄ = 0.9400 for n = 5), or the pooled standard deviation |
| Individuals | σ̂ = MR̄ / 1.128 (moving range of 2) |

### Interpreting the ratio
- σ_overall ≈ σ_within: stable; long-term performance matches short-term capability.
- σ_overall ≫ σ_within: between-subgroup variation (shifts in setup, material lots, operators, tool wear). Reducing this gap is often the cheapest improvement, through better setups, controls and standard work.
- The empirical ratio replaces the assumed [[sigma_shift|1.5σ shift]].

**Warning:** the within estimate is only meaningful if the subgroups are **rational** (consecutive units made under the same conditions, see [[rational_subgrouping]]).

::: node capability_study_steps
name: Conducting a Capability Study
type: Methodology
summary: The step-by-step procedure for a valid capability study: verify the measurement system, define the characteristic and specifications, plan rational sampling over representative conditions, confirm stability, check the distribution, compute indices with confidence intervals, and interpret and act.
aliases: Capability study procedure, capability sixpack
part_of: topic_process_capability
uses: measurement_system_analysis, control_chart, normality_tests, cpk, ppk
related: process_capability
bok: ASQ CSSBB V.F.4
:::
1. **Select the characteristic** (a CTQ) and confirm the specifications (USL, LSL, target).
2. **Validate the measurement system** ([[gage_rr]] with %Study Var and %Tol, and ndc).
3. **Plan the data collection:** rational subgroups (for example 25 subgroups of 5 consecutive parts) spread across shifts, operators, material lots and days, or 100+ individuals over a representative period.
4. **Collect the data** with a time order and stratification information.
5. **Check stability** with a control chart (X̄-R, X̄-S or I-MR). Remove and explain special causes, or stop and stabilize first.
6. **Check the distribution:** histogram, [[normal_probability_plot]], [[anderson_darling_test|Anderson-Darling]]. If not normal, find out why (mixture? natural bound?) and use [[non_normal_capability]] methods.
7. **Compute** Cp, Cpk, Pp, Ppk (Cpm if a target matters), the expected PPM within and overall, and **confidence intervals**.
8. **Interpret:** compare with the requirement; compare within vs overall; is the problem centring, spread, or stability?
9. **Act and document:** centre, reduce variation, or tighten control, then re-study. Report with a "capability sixpack" (control charts, histogram with specifications, probability plot, last subgroups, indices).

::: node attribute_capability
name: Capability for Attribute Data
type: Concept
summary: Capability for pass/fail or count data, expressed as the average proportion defective, PPM, DPU or DPMO from a stable p, np, c or u chart, and converted to an equivalent Z or sigma level.
aliases: Binomial capability, Poisson capability, attribute process capability
part_of: topic_process_capability
uses: p_chart, u_chart, dpmo, standard_normal_z
related: process_capability, sigma_level, discrete_data
bok: ASQ CSSBB V.F.5 · IASSC 2.4
:::
### Defectives (binomial)
1. Confirm stability on a [[p_chart|p chart]].
2. Capability = p̄ (average proportion defective), with a confidence interval. PPM = p̄ × 10⁶.
3. Process Z = Φ⁻¹(1 − p̄) (a long-term Z). Add 1.5 to get the conventional sigma level.

**Example:** p̄ = 0.0125 (1.25% defective, 12,500 PPM) gives Z = Φ⁻¹(0.9875) = 2.24 (long-term), about **3.74σ** with the 1.5 shift.

### Defects (Poisson)
Stable [[u_chart|u chart]] → DPU = ū → DPMO (with opportunities) → sigma.

**Limitation:** attribute capability says nothing about *how close* to the limits the units are, and it needs large samples. Measure the underlying continuous characteristic if possible.

::: node non_normal_capability
name: Capability for Non-Normal Data
type: Concept
summary: Methods for assessing capability when data are not normal: find and remove the causes of non-normality (mixtures, special causes), transform the data (Box-Cox, Johnson), fit a suitable distribution (Weibull, lognormal, gamma), or use percentile-based indices (ISO 22514 / Clements method).
aliases: Non-normal capability, Clements method, percentile method, ISO 22514
part_of: topic_process_capability
uses: box_cox_transformation, johnson_transformation, weibull_distribution, lognormal_distribution
related: normality_tests, capability_study_steps
bok: ASQ CSSBB V.F.6
:::
### First ask: why is it non-normal?
- **Natural bounds:** zero-bounded characteristics (flatness, runout, roundness, impurity concentration, cycle time, waiting time) are naturally right-skewed.
- **Mixtures:** two machines, cavities or suppliers in one dataset give bimodal or flat-topped shapes. Stratify instead of transforming.
- **Special causes** or outliers: fix the process.
- **Poor resolution:** discrete steps. Fix the gage.
- **Truncation:** inspection sorted out the bad parts, so the specifications cut the tails.

### Methods
1. **Transform** data and specifications ([[box_cox_transformation|Box-Cox]], [[johnson_transformation|Johnson]]), then compute normal indices on the transformed scale.
2. **Fit a distribution** ([[weibull_distribution|Weibull]], [[lognormal_distribution|lognormal]], gamma…) by maximum likelihood, choosing by probability plot or AD statistic. Compute P(X > USL) and P(X < LSL) directly, then convert to equivalent indices or Z.
3. **Percentile (ISO 22514-2 / Clements) indices:**

```formula
Pp  = (USL − LSL) / (X₀.₉₉₈₆₅ − X₀.₀₀₁₃₅)
Ppk = min( (USL − X₀.₅) / (X₀.₉₉₈₆₅ − X₀.₅),  (X₀.₅ − LSL) / (X₀.₅ − X₀.₀₀₁₃₅) )
```
These use the fitted distribution's 0.135%, 50% and 99.865% points, which play the role of μ − 3σ, μ and μ + 3σ.

**Never** report normal-based Cpk on clearly skewed data: it can badly mis-state the PPM out of specification, especially in the long tail.

::: node box_cox_transformation
name: Box-Cox Transformation
type: Tool
summary: A family of power transformations of positive data, y(λ) = (y^λ − 1)/λ (or ln y when λ = 0), with λ chosen by maximum likelihood to make the data as close to normal (and of constant variance) as possible. It is used in capability analysis and regression.
aliases: Box Cox, power transformation, lambda transformation
part_of: topic_process_capability
developed_by: person_box
related: data_transformation, non_normal_capability, johnson_transformation
phase: Measure, Analyze
:::
```formula
y(λ) = (y^λ − 1) / λ   for λ ≠ 0;      y(0) = ln(y)        (requires y > 0)
```
| λ | Transformation |
|---|---|
| 2 | Square |
| 1 | None |
| 0.5 | Square root |
| 0 | Natural log |
| −0.5 | Reciprocal square root |
| −1 | Reciprocal |

**Practice:** estimate λ, round it to a convenient value within its confidence interval (for example 0 or 0.5), transform the **data and the specification limits**, check normality on the transformed scale, then compute the capability. Results are reported in the original units through the PPM. Box & Cox published it in 1964.

{{example:box_cox_example}}

::: node johnson_transformation
name: Johnson Transformation
type: Tool
summary: A transformation based on Johnson's system of distributions (S_B bounded, S_L lognormal, S_U unbounded) that maps a wide variety of data shapes, including negative values, to the standard normal. It is used in software for non-normal capability analysis.
aliases: Johnson system, Johnson SB SL SU
part_of: topic_process_capability
alternative_to: box_cox_transformation
related: non_normal_capability
phase: Measure, Analyze
:::
```formula
z = γ + δ · f( (x − ξ) / λ )
S_L: f(u) = ln(u)     S_B: f(u) = ln( u / (1 − u) )     S_U: f(u) = sinh⁻¹(u)
```
Software (for example Minitab) searches over the families and parameters and chooses the transformation whose output passes a normality test best (highest AD p-value).

**Pros:** very flexible, handles negative data and bounded data. **Cons:** hard to explain, and with small samples it can over-fit. Fitting a known distribution is often more transparent.
