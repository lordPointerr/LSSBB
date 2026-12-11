---
id: capability_study_steps
type: Methodology
domain: "Measure Phase"
aliases: ["Capability study procedure", "capability sixpack"]
tags: [lssbb/Methodology, domain/measure]
bok: "ASQ CSSBB V.F.4"
---
# Conducting a Capability Study

> The step-by-step procedure for a valid capability study: verify the measurement system, define the characteristic and specifications, plan rational sampling over representative conditions, confirm stability, check the distribution, compute indices with confidence intervals, and interpret and act.

1. **Select the characteristic** (a CTQ) and confirm the specifications (USL, LSL, target).
2. **Validate the measurement system** ([[Gage Repeatability & Reproducibility (GR&R)]] with %Study Var and %Tol, and ndc).
3. **Plan the data collection:** rational subgroups (for example 25 subgroups of 5 consecutive parts) spread across shifts, operators, material lots and days, or 100+ individuals over a representative period.
4. **Collect the data** with a time order and stratification information.
5. **Check stability** with a control chart (X̄-R, X̄-S or I-MR). Remove and explain special causes, or stop and stabilize first.
6. **Check the distribution:** histogram, [[Normal Probability Plot]], [[Anderson-Darling Test|Anderson-Darling]]. If not normal, find out why (mixture? natural bound?) and use [[Capability for Non-Normal Data]] methods.
7. **Compute** Cp, Cpk, Pp, Ppk (Cpm if a target matters), the expected PPM within and overall, and **confidence intervals**.
8. **Interpret:** compare with the requirement; compare within vs overall; is the problem centring, spread, or stability?
9. **Act and document:** centre, reduce variation, or tighten control, then re-study. Report with a "capability sixpack" (control charts, histogram with specifications, probability plot, last subgroups, indices).

## Relationships

- **is part of**: [[Process Capability & Performance]]
- **uses**: [[Control Chart]], [[Cpk (Process Capability Index)]], [[Measurement System Analysis (MSA)]], [[Normality Tests]], [[Ppk (Process Performance Index)]]
- **is related to**: [[Capability for Non-Normal Data]], [[Process Capability]]
