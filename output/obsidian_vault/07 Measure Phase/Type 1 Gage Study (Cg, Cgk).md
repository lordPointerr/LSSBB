---
id: type_1_gage_study
type: Tool
domain: "Measure Phase"
aliases: ["Type 1 study", "Cg Cgk", "gage capability", "VDA 5 type 1"]
tags: [lssbb/Tool, domain/measure, phase/measure]
---
# Type 1 Gage Study (Cg, Cgk)

> A quick gage-capability study in which one operator measures a single reference part many times (typically 25–50). It yields Cg (precision relative to tolerance) and Cgk (precision plus bias), usually required to be ≥ 1.33 before a full GR&R.

```formula
Cg  = (0.2 × T) / (6 × s)                  T = tolerance (USL − LSL)
Cgk = (0.1 × T − |x̄ − x_ref|) / (3 × s)    requirement typically ≥ 1.33
```
This is the common automotive form (Bosch, VDA 5), using 20% of the tolerance and a 6s spread. Some company standards use other percentages.

**Example:** T = 0.20 mm, 50 readings of a reference (x_ref = 10.000) give x̄ = 10.002 and s = 0.0015.
- Cg = 0.04 ÷ 0.009 = **4.44**.
- Cgk = (0.02 − 0.002) ÷ 0.0045 = **4.00**.

The gage is capable, so proceed to the GR&R with appraisers. A Type 1 study only checks gage repeatability and bias; it tells you nothing about appraiser effects or performance across the part range.

## Relationships

- **is part of**: [[Measurement System Analysis]]
- **is related to**: [[Bias]], [[Gage Repeatability & Reproducibility (GR&R)]], [[Repeatability (Equipment Variation)]]
- **is used in**: [[Measure Phase]]
- **is used by**: [[Measurement System Analysis (MSA)]]
