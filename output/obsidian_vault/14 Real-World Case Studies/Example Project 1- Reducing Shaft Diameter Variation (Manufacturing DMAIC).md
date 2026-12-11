---
id: project_cnc_shaft_variation
type: Example Project
domain: "Real-World Case Studies"
tags: [lssbb/ExampleProject, domain/case_studies]
---
# Example Project 1: Reducing Shaft Diameter Variation (Manufacturing DMAIC)

> An illustrative Black Belt DMAIC project on a CNC turning cell producing shafts (Ø 25.00 ± 0.05 mm) with roughly 1–2% oversize scrap. MSA, capability, multi-vari, regression and a 2³ DOE show coolant temperature and tool-wear compensation as the critical Xs; the improved process reaches Cpk above 2 and is held with X̄-R charts and a control plan.

*Illustrative project: the company and data are invented for teaching. The data are generated and analyzed by code, so the numbers are internally consistent.*

### Define
- **Problem statement:** over the last 6 months, about **1.3% of shafts** from CNC cell 4 have been scrapped at final inspection, almost all of them **oversize** (diameter > 25.050 mm), costing about $6,000 a month and causing two late customer deliveries.
- **Goal:** reduce the out-of-specification rate to < 0.1% (Ppk ≥ 1.33) within 4 months, without increasing cycle time.
- **Scope:** cell 4, shaft family S-25; out of scope: heat treatment and the other cells (candidates for replication).
- **SIPOC** start and end: bar stock received at the cell → shaft packed. **CTQ:** diameter 25.000 ± 0.050 mm.
- **Team:** BB (lead), process engineer, two operators (one per shift), maintenance technician, quality technician. Sponsor: plant manager. Finance partner agreed the scrap-cost baseline.

### Measure
1. **MSA:** the first [[Gage Repeatability & Reproducibility (GR&R)|GR&R]] on the bench micrometer gave %Study Var ≈ 35%, which was unacceptable. Root cause: an inconsistent measuring position on a slightly tapered shaft. After a fixture and a documented method (a measuring point marked at 20 mm from the shoulder), the GR&R improved to ≈ 12% and ndc ≥ 5, which is acceptable for the study.
2. **Baseline:** 25 subgroups of 5 consecutive shafts over 5 days, on all shifts. The process is roughly normal and the X̄ chart shows drifts between subgroups.
3. **Capability:** **Cpk ≈ 0.9** but **Ppk ≈ 0.7**. The gap between within and overall σ ([[Within vs Overall Standard Deviation (Short- vs Long-Term)]]) shows that a large share of the variation is **between subgroups** (drift over time), and the mean sits above nominal.

### Analyze
- A **multi-vari study** (positional: 3 points along the shaft; cyclical: consecutive parts; temporal: hourly) showed the **temporal** family dominating: diameters grow during the first two hours after start-up and after each tool change.
- **Hypotheses:** thermal growth of the spindle and part (coolant temperature) and insert wear, with infrequent offset compensation.
- **Regression** of the diameter on the coolant temperature (logged by the machine) showed a significant slope (larger diameter at higher coolant temperature), explaining a large share of the drift.
- An **FMEA** update ranked "coolant temperature uncontrolled" and "manual, infrequent wear offset" highest.

### Improve
- A **2³ full factorial** (factors: coolant chiller on/off, wear-offset interval 25 vs 100 parts, insert grade A vs B), with 2 replicates, found strong effects for the **chiller** and the **offset interval**, a small interaction between them, and no significant insert-grade effect.
- **Solution:** a coolant chiller holding 20 ± 1 °C, automatic in-process gauging with wear compensation every 25 parts, a warm-up cycle at start-up, and the nominal setpoint re-centred.
- **Pilot:** 2 weeks. Re-measured capability **Cpk > 2** and **Ppk > 2** (see the computed summary), with no scrap.

### Control
- An [[X̄-R Chart (Average and Range Chart)|X̄-R chart]] on the diameter (5 parts per hour) and an [[Individuals & Moving Range (I-MR) Chart|I-MR]] chart on the coolant temperature, with an [[Out-of-Control Action Plan (OCAP)|OCAP]] for each.
- A [[Control Plan|control plan]] covering the chiller set-point alarm (interlock), the gauging and compensation verification at each shift start, and quarterly GR&R.
- Updated standard work and training; handoff to the cell's process owner.
- **Benefits:** scrap fell from ≈ 1.3% to ≈ 0. Finance validated savings of about **$70k a year** (scrap, rework and expediting), plus on-time delivery restored.
- **Replication:** cells 2 and 5 run the same shaft families (yokoten plan).


> [!example] Computed worked example: Project 1 data: before/after capability and the 2³ DOE

> **Capability before (baseline, Measure) vs after (pilot, Improve)**, 25 subgroups of 5 each (simulated):
>
> | Metric | Before | After |
> | :--- | ---: | ---: |
> | Mean (mm) | 25.0166 | 24.9994 |
> | σ within (mm) | 0.0125 | 0.0080 |
> | σ overall (mm) | 0.0151 | 0.0081 |
> | Cp | 1.34 | 2.08 |
> | Cpk | 0.90 | 2.06 |
> | Pp | 1.10 | 2.05 |
> | Ppk | 0.74 | 2.02 |
> | Expected PPM out of spec (overall) | 13,358 | 0 |
>
> Statistical confirmation: the mean moved to target (Welch t, p < 0.0001) and the variation fell significantly (Levene, p < 0.0001).
>
> **2³ DOE (Improve):** A = coolant chiller (off/on), B = wear-offset interval (100 / 25 parts), C = insert grade (A/B). Response = diameter drift over the first 2 hours of a shift (µm), 2 replicates:
>
> | Term | Effect (µm) | p |
> | :--- | ---: | ---: |
> | A | −20.75 | < 0.0001 |
> | B | −13.95 | < 0.0001 |
> | C | 0.60 | 0.5142 |
> | A×B | 7.93 | < 0.0001 |
> | A×C | 1.13 | 0.2365 |
> | B×C | 1.13 | 0.2365 |
> | A×B×C | −0.50 | 0.5851 |
>
> The chiller (A) and the frequent offset compensation (B) both cut drift strongly. Their positive AB interaction means the second measure adds less once the first is in place, but together they give the minimum drift (≈ 15 µm vs ≈ 52 µm). Insert grade does not matter, so keep the cheaper grade.
>
> ![[project_shaft_summary_58.svg]]


## Relationships

- **is part of**: [[End-to-End Example Projects]]
- **illustrates**: [[Control Plan]], [[Cpk (Process Capability Index)]], [[DMAIC]], [[Full Factorial Design (2ᵏ)]], [[Gage Repeatability & Reproducibility (GR&R)]], [[Multi-Vari Analysis]], [[Ppk (Process Performance Index)]], [[Simple Linear Regression]], [[X̄-R Chart (Average and Range Chart)]]
- **uses**: [[Benefits Validation & Tracking]], [[Design of Experiments (DOE)]], [[Measurement System Analysis (MSA)]], [[Out-of-Control Action Plan (OCAP)]], [[Project Charter]], [[SIPOC]], [[Within vs Overall Standard Deviation (Short- vs Long-Term)]]
