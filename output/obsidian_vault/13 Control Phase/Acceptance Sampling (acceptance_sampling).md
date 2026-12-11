---
id: acceptance_sampling
type: Methodology
domain: "Control Phase"
aliases: ["Lot acceptance sampling", "sampling inspection", "LASP"]
tags: [lssbb/Methodology, domain/control]
---
# Acceptance Sampling

> Deciding whether to accept or reject a lot by inspecting a random sample and comparing the number of defectives (attributes plans) or the sample statistics (variables plans) with acceptance criteria. Its statistical risks are characterized by the operating characteristic curve.

### When it is appropriate
Destructive testing; large volumes where 100% inspection is costly or error-prone (inspection fatigue); supplier lots without process data; contractual requirements.

### Limitations
- It does **not** improve quality: it only sorts lots, with risk.
- It accepts some bad lots and rejects some good lots.
- Deming criticized routine acceptance sampling. He argued that, under stable conditions, the economical choice is usually either **no inspection or 100% inspection**, depending on the ratio of inspection cost to the cost of a defect escaping (his "all-or-none" rule).

**The modern approach:** require **process control and capability evidence** from suppliers (SPC, Cpk, PPAP). Use sampling as a transitional or audit tool, and move toward skip-lot or dock-to-stock as confidence grows.

Dodge and Romig developed many classic sampling plans at Bell Telephone Laboratories in the 1920s–40s.

## Relationships

- **is part of**: [[Acceptance Sampling]]
- **uses**: [[Binomial Distribution]], [[Hypergeometric Distribution]], [[Operating Characteristic (OC) Curve]], [[Sampling Plan Types]]
- **is related to**: [[ANSI-ASQ Z1.4 & Z1.9 (ISO 2859 - 3951)]], [[AOQ & AOQL (Average Outgoing Quality)]], [[Appraisal Costs]], [[Hypergeometric Distribution]], [[Producer's Risk (α) & Consumer's Risk (β)]], [[Sampling Plan Types]], [[Western Electric & Bell Telephone Laboratories]], [[Zero Quality Control (ZQC)]]
- **was developed / popularized by**: [[Western Electric & Bell Telephone Laboratories]]
