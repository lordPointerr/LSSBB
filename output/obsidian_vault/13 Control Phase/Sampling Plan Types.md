---
id: sampling_plans
type: Concept
domain: "Control Phase"
aliases: ["Single sampling", "double sampling", "sequential sampling", "variables sampling", "c=0 plans", "skip lot", "CSP-1"]
tags: [lssbb/Concept, domain/control]
---
# Sampling Plan Types

> The forms of acceptance sampling plans: single (n, c), double, multiple and sequential plans for attributes; variables plans based on sample means and standard deviations; c = 0 plans; skip-lot and continuous sampling plans; and switching rules between normal, tightened and reduced inspection.

| Plan | Mechanism | Pros / cons |
|---|---|---|
| **Single** (n, c) | Inspect n; accept if defectives ≤ c | Simple; fixed sample size |
| **Double** | Inspect n₁; accept, reject, or take a second sample n₂ | Smaller average sample; more complex |
| **Multiple / sequential** | Several small samples, or item-by-item (Wald's SPRT) | Smallest average sample; complex administration |
| **Variables** (ANSI/ASQ Z1.9) | Use x̄ and s against the specifications | Much smaller n for the same protection; assumes normality, one characteristic at a time |
| **c = 0** (zero acceptance number) | Accept only if no defectives are found | Aligns with zero-defect expectations; more lots rejected at low defect levels |
| **Skip-lot** | Inspect only a fraction of lots after a good history | Rewards good suppliers |
| **Continuous** (Dodge CSP-1) | 100% inspection until i consecutive good units, then a fraction f | For continuous production flows |

**Switching rules** (in Z1.4): move to tightened inspection after poor results, and to reduced inspection after a sustained good history. These are essential to the protection the scheme offers.

## Relationships

- **is part of**: [[Acceptance Sampling]]
- **is related to**: [[ANSI-ASQ Z1.4 & Z1.9 (ISO 2859 - 3951)]], [[Acceptance Sampling (acceptance_sampling)]], [[Operating Characteristic (OC) Curve]]
- **is used by**: [[Acceptance Sampling (acceptance_sampling)]]
