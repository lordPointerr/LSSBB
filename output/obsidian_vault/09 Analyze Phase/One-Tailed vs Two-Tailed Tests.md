---
id: one_vs_two_tailed
type: Concept
domain: "Analyze Phase"
aliases: ["One-sided test", "two-sided test", "directional hypothesis"]
tags: [lssbb/Concept, domain/analyze]
---
# One-Tailed vs Two-Tailed Tests

> A two-tailed test detects a difference in either direction (H₁: ≠). A one-tailed test detects a difference in only one specified direction (H₁: < or >) and has more power in that direction, but must be justified before seeing the data.

| | Two-tailed | One-tailed |
|---|---|---|
| H₁ | μ ≠ μ₀ | μ < μ₀ *or* μ > μ₀ |
| Critical Z at α = 0.05 | ±1.96 | 1.645 (one side) |
| Use when | Any change matters, or the direction is unknown | Only one direction matters (for example "is the new process *faster*?") |

**Rule:** decide the direction from the business question before seeing the data. Switching to one-tailed after seeing results halves the p-value artificially.

## Relationships

- **is part of**: [[Hypothesis Testing Fundamentals]]
- **is related to**: [[Null & Alternative Hypotheses]], [[Statistical Power (1 − β)]]
