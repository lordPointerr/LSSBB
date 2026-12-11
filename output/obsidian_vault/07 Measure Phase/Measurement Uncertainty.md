---
id: measurement_uncertainty
type: Concept
domain: "Measure Phase"
aliases: ["GUM", "uncertainty budget", "expanded uncertainty", "Type A Type B uncertainty"]
tags: [lssbb/Concept, domain/measure]
---
# Measurement Uncertainty

> A parameter characterizing the dispersion of values that could reasonably be attributed to the measured quantity. It is evaluated per the GUM by combining Type A (statistical) and Type B (other) uncertainty components and is reported as an expanded uncertainty (for example ± U at k = 2, about 95%).

### Uncertainty budget
```formula
u_c = √( Σ (cᵢ · uᵢ)² )        (independent components, cᵢ = sensitivity coefficients)
U   = k · u_c                  (k = 2 ≈ 95% coverage)
```
**Example: measuring a 10 mm gauge block with a micrometer**
| Source | Type | Standard uncertainty (mm) |
|---|---|---|
| Repeatability (s of 10 readings) | A | 0.0015 |
| Calibration of the micrometer (certificate U = 0.002, k = 2) | B | 0.0010 |
| Resolution 0.001 mm (rectangular: 0.001/√12) | B | 0.0003 |
| Temperature effects | B | 0.0008 |
| **Combined u_c** | | √(0.0015² + 0.0010² + 0.0003² + 0.0008²) = **0.0020** |
| **Expanded U (k = 2)** | | **± 0.0040 mm** |

**Use in conformance decisions:** near a specification limit, the result ± U may straddle the limit. **Guard banding** (shrinking the acceptance zone by U) reduces the risk of accepting nonconforming product.

## Relationships

- **is part of**: [[Measurement System Analysis]]
- **is related to**: [[Calibration]], [[Impact of Measurement Error]], [[Metrology & Traceability]], [[Uniform Distribution]]
