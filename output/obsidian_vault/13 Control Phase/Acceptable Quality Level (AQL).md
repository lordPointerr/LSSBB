---
id: aql
type: Metric
domain: "Control Phase"
aliases: ["AQL", "acceptable quality limit"]
tags: [lssbb/Metric, domain/control, phase/control]
---
# Acceptable Quality Level (AQL)

> In acceptance sampling standards, the quality level (percent defective or defects per hundred units) that is the worst tolerable process average for lots to be routinely accepted. Plans are designed so that lots at the AQL are accepted most of the time (typically about 95%).

**Common misunderstanding:** an AQL of 1.0% is **not** a target or a permission to ship 1% defective. It is a parameter of the sampling scheme. Lots that are worse than the AQL can still be accepted, sometimes with high probability. Customers increasingly specify **zero-defect (c = 0) plans** and capability requirements instead.

The producer's risk α is associated with the AQL: Pa(AQL) ≈ 1 − α.

## Relationships

- **is part of**: [[Acceptance Sampling]]
- **is related to**: [[ANSI-ASQ Z1.4 & Z1.9 (ISO 2859 - 3951)]], [[LTPD - RQL (Lot Tolerance Percent Defective)]], [[Operating Characteristic (OC) Curve]], [[Producer's Risk (α) & Consumer's Risk (β)]]
- **is used in**: [[Control Phase]]
