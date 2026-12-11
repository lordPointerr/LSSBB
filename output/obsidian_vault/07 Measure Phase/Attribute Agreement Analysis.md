---
id: attribute_agreement_analysis
type: Tool
domain: "Measure Phase"
aliases: ["Attribute MSA", "attribute gage R&R", "AAA", "attribute agreement"]
tags: [lssbb/Tool, domain/measure, phase/measure, phase/control]
bok: "ASQ CSSBB V.C · IASSC 2.3"
---
# Attribute Agreement Analysis

> The MSA method for pass/fail or categorical judgments (visual inspection, call classification, defect coding). Several appraisers rate known items repeatedly, and the study measures agreement within each appraiser, between appraisers and against a known standard, using percentages and kappa.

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
| **Kappa** | Agreement corrected for chance ([[Kappa Statistic (Cohen's - Fleiss')]]) |

Ordinal ratings (for example severity 1–5) use **Kendall's coefficient of concordance** (and correlation with the standard), which credits near-misses.

### Typical improvements
A clear [[Operational Definition]] with photos of limit samples (boundary samples), better lighting and magnification, training, or replacing judgment with measurement or automation.


> [!example] Computed worked example: Attribute agreement analysis with kappa (3 inspectors, 30 parts, 2 trials)

> Thirty parts (18 good, 12 bad according to the expert standard, including 6 deliberately borderline parts) were judged pass/fail twice by each inspector, in random order (simulated, seed 77).
>
> | Appraiser | Within (repeat) agreement | κ within | Both trials = standard | κ vs standard | Miss rate (bad passed) | False alarm (good rejected) |
> | :--- | ---: | ---: | ---: | ---: | ---: | ---: |
> | Inspector A | 97% | 0.93 | 97% | 0.97 | 4% | 0% |
> | Inspector B | 70% | 0.39 | 67% | 0.62 | 21% | 17% |
> | Inspector C | 87% | 0.70 | 80% | 0.71 | 25% | 6% |
>
> - **Between appraisers:** all 6 ratings agree on 50% of parts; Fleiss' κ = **0.58**.
> - **All appraisers vs standard:** 50% of parts were judged correctly by everyone, every time.
> - **Diagnosis:** **Inspector A** meets the 90% effectiveness target; **Inspector B** is inconsistent with themself (repeatability 70%), so the criteria are unclear to them; **Inspector C** is lenient: they pass 25% of bad parts (consumer risk).
> - **Actions:** boundary samples with photos of the reject criteria, better lighting, retraining with the samples; long term, replace visual judgment with a measurement.
>
> ![[attribute_kappa_11.svg]]


## Relationships

- **is part of**: [[Measurement System Analysis]]
- **uses**: [[Kappa Statistic (Cohen's - Fleiss')]]
- **is related to**: [[Bayes' Theorem]], [[Discrete (Attribute) Data]], [[Kappa Statistic (Cohen's - Fleiss')]], [[MSA Acceptance Criteria]], [[Operational Definition]]
- **is used in**: [[Control Phase]], [[Measure Phase]]
- **is used by**: [[Example Project 2- Reducing Invoice Errors (Transactional DMAIC)]], [[Measurement System Analysis (MSA)]], [[Measurement System Re-Analysis]]
