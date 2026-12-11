---
id: ansi_asq_z14
type: Standard
domain: "Control Phase"
aliases: ["Z1.4", "Z1.9", "MIL-STD-105", "ISO 2859-1", "ISO 3951", "sampling tables"]
tags: [lssbb/Standard, domain/control]
---
# ANSI/ASQ Z1.4 & Z1.9 (ISO 2859 / 3951)

> The widely used sampling standards. Z1.4 covers attribute inspection (derived from MIL-STD-105E, equivalent to ISO 2859-1); Z1.9 covers variables inspection (from MIL-STD-414, akin to ISO 3951). Sample sizes come from the lot size, the inspection level and the AQL, with switching rules.

### Using Z1.4 (single sampling, normal inspection)
1. Lot size → table → **sample size code letter** (at general inspection level II, the default; levels I and III, and special levels S-1 to S-4, also exist).
2. Code letter + AQL → table → **sample size n, acceptance number Ac, rejection number Re**.

**Example:** lot size 2,000 at level II gives code letter **K** (n = 125). With AQL 1.0%: **Ac = 3, Re = 4**. Accept the lot if ≤ 3 defectives are found in 125.

MIL-STD-105E was cancelled by the US Department of Defense in 1995 in favour of commercial standards such as Z1.4.

## Relationships

- **is part of**: [[Acceptance Sampling]]
- **is related to**: [[Acceptable Quality Level (AQL)]], [[Acceptance Sampling (acceptance_sampling)]], [[Sampling Plan Types]]
