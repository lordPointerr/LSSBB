---
id: attribute_capability
type: Concept
domain: "Measure Phase"
aliases: ["Binomial capability", "Poisson capability", "attribute process capability"]
tags: [lssbb/Concept, domain/measure]
bok: "ASQ CSSBB V.F.5 · IASSC 2.4"
---
# Capability for Attribute Data

> Capability for pass/fail or count data, expressed as the average proportion defective, PPM, DPU or DPMO from a stable p, np, c or u chart, and converted to an equivalent Z or sigma level.

### Defectives (binomial)
1. Confirm stability on a [[p Chart (Proportion Defective)|p chart]].
2. Capability = p̄ (average proportion defective), with a confidence interval. PPM = p̄ × 10⁶.
3. Process Z = Φ⁻¹(1 − p̄) (a long-term Z). Add 1.5 to get the conventional sigma level.

**Example:** p̄ = 0.0125 (1.25% defective, 12,500 PPM) gives Z = Φ⁻¹(0.9875) = 2.24 (long-term), about **3.74σ** with the 1.5 shift.

### Defects (Poisson)
Stable [[u Chart (Defects per Unit)|u chart]] → DPU = ū → DPMO (with opportunities) → sigma.

**Limitation:** attribute capability says nothing about *how close* to the limits the units are, and it needs large samples. Measure the underlying continuous characteristic if possible.

## Relationships

- **is part of**: [[Process Capability & Performance]]
- **uses**: [[Defects per Million Opportunities (DPMO)]], [[Standard Normal Distribution & Z-Scores]], [[p Chart (Proportion Defective)]], [[u Chart (Defects per Unit)]]
- **is related to**: [[Discrete (Attribute) Data]], [[Process Capability]], [[Sigma Level (Process Sigma)]], [[p Chart (Proportion Defective)]]
