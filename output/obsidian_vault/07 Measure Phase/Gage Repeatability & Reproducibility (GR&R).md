---
id: gage_rr
type: Tool
domain: "Measure Phase"
aliases: ["GR&R", "Gage R&R", "Gauge R&R", "Gage R and R", "crossed gage R&R", "ANOVA gage study"]
tags: [lssbb/Tool, domain/measure, phase/measure, phase/control]
bok: "ASQ CSSBB V.C · IASSC 2.3"
---
# Gage Repeatability & Reproducibility (GR&R)

> The standard MSA study for continuous measurements. Typically 10 parts spanning the process range are measured 2–3 times each by 3 appraisers in random, blind order. Variance components separate repeatability, reproducibility and part-to-part variation, reported as %Contribution, %Study Variation, %Tolerance and the number of distinct categories.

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
See [[MSA Acceptance Criteria]]: %Study Var or %Tolerance < 10% is good, 10–30% is marginal, > 30% is unacceptable, and ndc ≥ 5.

### Reading the graphs
- **Components of variation:** most of the variation should be part-to-part.
- **R chart by operator:** should be in control; an out-of-control range means an inconsistent appraiser.
- **X̄ chart by operator:** should be mostly **out of control**. The limits come from measurement error, so a good gage distinguishes the parts.
- **By-operator box plots / interaction plot:** reveal offsets between operators or interactions.

### Which denominator?
Use **%Study Var** (process variation) when the gage is used for **process control and improvement**, and **%Tolerance** when it is used to **accept or reject product**. A gage can pass one and fail the other.


> [!example] Computed worked example: Crossed Gage R&R by the ANOVA method (10 parts × 3 operators × 3 trials)

> Ten parts covering the process range were measured 3 times each by operators A, B and C in random, blind order (90 measurements, illustrative data, seed 321). Tolerance = 0.6 mm.
>
> **Two-way ANOVA with interaction.** Part and operator are tested against the interaction mean square (random effects):
>
> | Source | df | SS | MS | F | p |
> | :--- | ---: | ---: | ---: | ---: | ---: |
> | Part | 9 | 0.75548 | 0.083943 | 210.1 | < 0.0001 |
> | Operator | 2 | 0.02480 | 0.012402 | 31.03 | < 0.0001 |
> | Part × Operator | 18 | 0.00719 | 0.000400 | 0.83 | 0.6582 |
> | Repeatability | 60 | 0.02886 | 0.000481 |  |  |
> | Total | 89 | 0.81634 |  |  |  |
>
> The Part × Operator interaction has p = 0.6582, which is above 0.25, so it is **pooled into repeatability** (reduced model).
>
> | Source | Var. comp. | %Contribution | StdDev | Study Var (6σ) | %Study Var | %Tolerance |
> | :--- | ---: | ---: | ---: | ---: | ---: | ---: |
> | Total Gage R&R | 0.0008602 | 8.49 | 0.02933 | 0.1760 | 29.13 | 29.33 |
> |   Repeatability | 0.0004622 | 4.56 | 0.02150 | 0.1290 | 21.35 | 21.50 |
> |   Reproducibility | 0.0003980 | 3.93 | 0.01995 | 0.1197 | 19.82 | 19.95 |
> |     Operator | 0.0003980 | 3.93 | 0.01995 | 0.1197 | 19.82 | 19.95 |
> |     Operator × Part | 0.0000000 | 0.00 | 0.00000 | 0.0000 | 0.00 | 0.00 |
> | Part-to-part | 0.0092756 | 91.51 | 0.09631 | 0.5779 | 95.66 | 96.31 |
> | Total variation | 0.0101358 | 100.00 | 0.10068 | 0.6041 | 100.00 | 100.68 |
>
> **Verdict:** %Study Var = **29.1%**, %Tolerance = **29.3%**, ndc = **4**, so the measurement system is **marginal (conditionally acceptable)**. Repeatability (equipment) is the larger component, so look at the gage, fixture and part locating; operator B also reads on average 23 µm higher than A (a significant operator effect). **Actions:** improve the fixture and measuring method (contact force, measurement location), retrain the operators, then re-run the study.
>
> ![[gage_rr_anova_10.svg]]
> *Most variation should come from parts. Parallel operator lines mean no interaction; an offset line (B) means a reproducibility issue.*


## Relationships

- **is part of**: [[Measurement System Analysis]]
- **uses**: [[Repeatability (Equipment Variation)]], [[Reproducibility (Appraiser Variation)]], [[Two-Way ANOVA]], [[Variance Components Analysis]]
- **is related to**: [[AIAG MSA Reference Manual]], [[MSA Acceptance Criteria]], [[Number of Distinct Categories (ndc)]], [[Repeatability (Equipment Variation)]], [[Reproducibility (Appraiser Variation)]], [[Resolution & Discrimination (Rule of Ten)]], [[Two-Way ANOVA]], [[Type 1 Gage Study (Cg, Cgk)]], [[Variance Components Analysis]]
- **requires (prerequisite)**: [[Measurement System Analysis (MSA)]], [[Two-Way ANOVA]], [[Variance Components Analysis]]
- **is used in**: [[Control Phase]], [[Measure Phase]]
- **is used by**: [[Measurement System Analysis (MSA)]], [[Measurement System Re-Analysis]], [[Number of Distinct Categories (ndc)]]
- **has subtype**: [[Nested Gage R&R (Destructive Testing)]]
- **is illustrated by**: [[Example Project 1- Reducing Shaft Diameter Variation (Manufacturing DMAIC)]]
