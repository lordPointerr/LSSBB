---
id: measure
type: Domain
domain: "Measure Phase"
aliases: ["Measure", "M in DMAIC"]
tags: [lssbb/Domain, domain/measure]
bok: "ASQ CSSBB V · IASSC 2.0"
---
# Measure Phase

> Second DMAIC phase: map the process, define and collect trustworthy data (after validating the measurement system), and establish the baseline performance and capability of the project Y.

### Purpose
Quantify **how the process performs today** with data you can trust, and narrow the list of candidate causes (Xs) to investigate.

### Key questions
- How does the process actually work? (process map, value stream map, gemba)
- What is the operational definition of each metric and defect?
- Can we trust the measurement system? (MSA / Gage R&R)
- What is the baseline: mean, variation, defect rate, sigma level, capability?
- Is the process stable? (control chart)
- Which Xs are worth investigating? (C&E matrix, FMEA)

### Typical steps
1. Map the process in detail: [[Process Mapping]], [[Swimlane Map (Cross-Functional Flowchart)]], [[Value Stream Map (VSM)]], [[Spaghetti Diagram]], [[Gemba Walk]].
2. Collect [[Process Flow Metrics|flow metrics]]: [[Cycle Time]], [[Lead Time]], [[Work in Process (WIP)|WIP]], [[Takt Time]], [[Process Cycle Efficiency (PCE)|PCE]].
3. Write [[Operational Definition|operational definitions]] and a [[Data Collection Plan]]. Choose [[Sampling Methods]].
4. Validate the measurement system: [[Gage Repeatability & Reproducibility (GR&R)]] for continuous data, [[Attribute Agreement Analysis]] for attribute data.
5. Collect the data. Check stability with a [[Control Chart]] or [[Run Chart]], and check distribution shape ([[Normality Tests]]).
6. Establish the baseline: [[Defects per Million Opportunities (DPMO)]], [[Rolled Throughput Yield (RTY)|RTY]], [[Sigma Level (Process Sigma)]], [[Cp (Process Capability Ratio)]], [[Cpk (Process Capability Index)]], [[Pp (Process Performance Ratio)]], [[Ppk (Process Performance Index)]].
7. Prioritize candidate Xs with a [[Cause-and-Effect Matrix (XY Matrix)]] and an initial [[Failure Mode and Effects Analysis (FMEA)]].
8. Refine the charter goal and benefits with the real baseline, then hold the Measure [[Tollgate Review]].

### Deliverables
Detailed process map / VSM · data collection plan · MSA results · baseline and capability · stability assessment · prioritized Xs.

### Tollgate checklist
- Is the Y operationally defined, with a measurement system that passed MSA (for example %GR&R < 10–30% and ndc ≥ 5)?
- Is the baseline sample representative (enough time, all shifts, products and sources)?
- Is the process stable? If not, what special causes were seen?
- Has the goal been confirmed against the baseline?

### Common pitfalls
- Collecting data before validating the measurement system (see [[Hubble Space Telescope Mirror Flaw (1990)]]).
- Computing Cpk on an unstable process.
- A convenience sample that misses shifts, products or seasons ([[Sampling Bias]]).
- Skipping the gemba and mapping the process "as it should be" instead of "as it is".

## Relationships

- **is part of**: [[Lean Six Sigma Black Belt]]
- **is followed by**: [[Analyze Phase]]
- **is related to**: [[DMAIC]]
- **follows**: [[Define Phase]]
- **includes**: [[Data Types & Data Collection]], [[Defect, Yield & Sigma Metrics]], [[Measurement System Analysis]], [[Process Analysis & Mapping Tools]], [[Process Capability & Performance]], [[Process Flow Metrics]]
- **uses**: [[Accelerated Life Testing (ALT) & HALT]], [[Anderson-Darling Test]], [[Attribute Agreement Analysis]], [[Availability]], [[Bias]], [[Box Plot (Box-and-Whisker)]], [[Box-Cox Transformation]], [[CUSUM Chart (Cumulative Sum)]], [[Cause-and-Effect (Fishbone - Ishikawa) Diagram]], [[Cause-and-Effect Matrix (XY Matrix)]], [[Check Sheet]], [[Coefficient of Variation (CV)]], [[Control Chart Selection]], [[Control Chart]], [[Cp (Process Capability Ratio)]], [[Cpk (Process Capability Index)]], [[Cpm (Taguchi Capability Index)]], [[Critical to Quality (CTQ)]], [[Cycle Time]], [[Data Coding]], [[Data Collection Plan]], [[Data Integrity & Accuracy]], [[Data Transformation]], [[Data Types (Continuous vs Discrete)]], [[Defects per Million Opportunities (DPMO)]], [[Defects per Opportunity (DPO)]], [[Defects per Unit (DPU)]], [[Dot Plot - Individual Value Plot]], [[EWMA Chart (Exponentially Weighted Moving Average)]], [[Failure Mode and Effects Analysis (FMEA)]], [[Failure Rate (Hazard Rate)]], [[First Pass Yield (FPY)]], [[Flowchart]], [[Gage Repeatability & Reproducibility (GR&R)]], [[Gemba Walk]], [[Histogram]], [[Hotelling T² Chart (Multivariate SPC)]], [[Individuals & Moving Range (I-MR) Chart]], [[Johnson Transformation]], [[Kappa Statistic (Cohen's - Fleiss')]], [[Kurtosis]], [[Laney p′ - u′ Charts (Overdispersion)]], [[Lead Time]], [[Linearity]], [[Little's Law]], [[MTBF - MTTF]], [[MTTR (Mean Time to Repair)]], [[Matrix Diagram]], [[Mean (Arithmetic Average)]], [[Measurement Stability (Drift)]], [[Measurement System Analysis (MSA)]], [[Median Chart]], [[Median]], [[Mode]], [[Moving Average Chart]], [[Multi-Vari Analysis]], [[Nested Gage R&R (Destructive Testing)]], [[Normal Probability Plot]], [[Normality Tests]], [[Normalized Yield]], [[Number of Distinct Categories (ndc)]], [[Operational Definition]], [[Overall Equipment Effectiveness (OEE)]], [[Pareto Chart]], [[Pp (Process Performance Ratio)]], [[Ppk (Process Performance Index)]], [[Process Capability]], [[Process Cycle Efficiency (PCE)]], [[Process FMEA (PFMEA)]], [[Process Mapping]], [[Quartiles, Percentiles & Interquartile Range]], [[Range]], [[Reliability Block Diagram (RBD)]], [[Repeatability (Equipment Variation)]], [[Reproducibility (Appraiser Variation)]], [[Rolled Throughput Yield (RTY)]], [[Run Chart]], [[Runs Test]], [[SIPOC]], [[Sample Size Determination]], [[Sampling Methods]], [[Shapiro-Wilk Test]], [[Short-Run SPC (DNOM, Z-MR Charts)]], [[Sigma Conversion Table (DPMO ↔ σ)]], [[Sigma Level (Process Sigma)]], [[Skewness]], [[Spaghetti Diagram]], [[Standard Deviation]], [[Standard Error (SE)]], [[Statistical Process Control (SPC)]], [[Stem-and-Leaf Plot]], [[Stratification]], [[Survey Design]], [[Swimlane Map (Cross-Functional Flowchart)]], [[Takt Time]], [[Three-Way Chart (I-MR-R-S)]], [[Throughput]], [[Time Series Plot]], [[Time Study (Time Observation)]], [[Touch Time]], [[Type 1 Gage Study (Cg, Cgk)]], [[Value Stream Map (VSM)]], [[Variance]], [[Waste Analysis]], [[Weibull Analysis (Life Data Analysis)]], [[Work Instructions]], [[Work in Process (WIP)]], [[Work in Queue (WIQ)]], [[X̄-R Chart (Average and Range Chart)]], [[X̄-S Chart (Average and Standard Deviation Chart)]], [[Yamazumi Chart]], [[Z-Bench (Benchmark Z)]], [[c Chart (Count of Defects)]], [[g Chart & t Chart (Rare Events)]], [[np Chart (Number Defective)]], [[p Chart (Proportion Defective)]], [[u Chart (Defects per Unit)]]
- **is used by**: [[DMAIC]]
