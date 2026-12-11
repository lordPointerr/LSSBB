---
id: specification_limits
type: Concept
domain: "Measure Phase"
aliases: ["Specs", "USL", "LSL", "tolerance", "nominal", "target value"]
tags: [lssbb/Concept, domain/measure]
---
# Specification Limits (USL, LSL, Target)

> The customer- or engineering-defined boundaries of acceptable output for a characteristic (upper and lower specification limits, plus a target or nominal value). They express the voice of the customer and are distinct from control limits.

- **Two-sided:** for example a diameter of 25.00 ± 0.05 mm (LSL 24.95, USL 25.05, target 25.00).
- **One-sided:** for example a cycle time ≤ 48 h (USL only), or a strength ≥ 400 MPa (LSL only). Use Cpu or Cpl ([[Cpk (Process Capability Index)]]).
- **Tolerance** = USL − LSL.
- Specifications come from **customers, function and engineering** ([[Tolerance Design (tolerance_design)]]), not from what the process happens to do.

**Mistake to avoid:** drawing specification limits on an X̄ chart (averages vary less than individuals, so the comparison is meaningless). See [[Control Limits vs Specification Limits]].

## Relationships

- **is part of**: [[Process Capability & Performance]]
- **contrasts with**: [[Control Limits]]
- **is related to**: [[Control Limits vs Specification Limits]], [[Critical to Quality (CTQ)]], [[Pre-Control]], [[Tolerance Design (tolerance_design)]], [[Voice of the Customer (VOC)]], [[Voice of the Process (VOP)]]
- **is a prerequisite for**: [[Process Capability]]
- **is used by**: [[Cp (Process Capability Ratio)]], [[Cpk (Process Capability Index)]]
