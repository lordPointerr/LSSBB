---
id: ltpd
type: Metric
domain: "Control Phase"
aliases: ["LTPD", "RQL", "rejectable quality level", "lot tolerance percent defective", "LQ"]
tags: [lssbb/Metric, domain/control, phase/control]
---
# LTPD / RQL (Lot Tolerance Percent Defective)

> The lot quality level considered unacceptable (the rejectable quality level), at which a sampling plan should have a low probability of acceptance equal to the consumer's risk β (often 10%).

**Example:** with the plan n = 50, c = 1, Pa(p = 7.6%) ≈ 0.10. The LTPD at β = 10% is therefore about **7.6%**. Lots that bad are still accepted 1 time in 10.

Consumers designing plans start from the LTPD they must protect against. The Dodge-Romig LTPD tables are designed this way.

## Relationships

- **is part of**: [[Acceptance Sampling]]
- **is related to**: [[Acceptable Quality Level (AQL)]], [[Operating Characteristic (OC) Curve]], [[Producer's Risk (α) & Consumer's Risk (β)]]
- **is used in**: [[Control Phase]]
