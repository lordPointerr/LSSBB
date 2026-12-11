---
id: producers_consumers_risk
type: Concept
domain: "Control Phase"
aliases: ["Producer risk", "consumer risk", "alpha beta risk sampling"]
tags: [lssbb/Concept, domain/control]
---
# Producer's Risk (α) & Consumer's Risk (β)

> In acceptance sampling, the producer's risk α is the probability of rejecting a lot of acceptable quality (at the AQL), and the consumer's risk β is the probability of accepting a lot of unacceptable quality (at the LTPD). They are the sampling counterparts of Type I and Type II errors.

| Risk | Definition | Typical value | Who bears it |
|---|---|---|---|
| **Producer's risk α** | P(reject \| lot quality = AQL) | 5% | The supplier: good lots are returned |
| **Consumer's risk β** | P(accept \| lot quality = LTPD) | 10% | The customer: bad lots get through |

A plan is designed by choosing (n, c) so that its OC curve passes through the two points (AQL, 1 − α) and (LTPD, β). Measurement error ([[Impact of Measurement Error]]) adds further misclassification risk on top of the sampling risk.

## Relationships

- **is part of**: [[Acceptance Sampling]]
- **is related to**: [[Acceptable Quality Level (AQL)]], [[Acceptance Sampling (acceptance_sampling)]], [[Impact of Measurement Error]], [[LTPD - RQL (Lot Tolerance Percent Defective)]], [[Operating Characteristic (OC) Curve]], [[Type I Error (α, False Positive)]], [[Type II Error (β, False Negative)]]
