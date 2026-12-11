---
id: non_normal_capability
type: Concept
domain: "Measure Phase"
aliases: ["Non-normal capability", "Clements method", "percentile method", "ISO 22514"]
tags: [lssbb/Concept, domain/measure]
bok: "ASQ CSSBB V.F.6"
---
# Capability for Non-Normal Data

> Methods for assessing capability when data are not normal: find and remove the causes of non-normality (mixtures, special causes), transform the data (Box-Cox, Johnson), fit a suitable distribution (Weibull, lognormal, gamma), or use percentile-based indices (ISO 22514 / Clements method).

### First ask: why is it non-normal?
- **Natural bounds:** zero-bounded characteristics (flatness, runout, roundness, impurity concentration, cycle time, waiting time) are naturally right-skewed.
- **Mixtures:** two machines, cavities or suppliers in one dataset give bimodal or flat-topped shapes. Stratify instead of transforming.
- **Special causes** or outliers: fix the process.
- **Poor resolution:** discrete steps. Fix the gage.
- **Truncation:** inspection sorted out the bad parts, so the specifications cut the tails.

### Methods
1. **Transform** data and specifications ([[Box-Cox Transformation|Box-Cox]], [[Johnson Transformation|Johnson]]), then compute normal indices on the transformed scale.
2. **Fit a distribution** ([[Weibull Distribution|Weibull]], [[Lognormal Distribution|lognormal]], gamma…) by maximum likelihood, choosing by probability plot or AD statistic. Compute P(X > USL) and P(X < LSL) directly, then convert to equivalent indices or Z.
3. **Percentile (ISO 22514-2 / Clements) indices:**

```formula
Pp  = (USL − LSL) / (X₀.₉₉₈₆₅ − X₀.₀₀₁₃₅)
Ppk = min( (USL − X₀.₅) / (X₀.₉₉₈₆₅ − X₀.₅),  (X₀.₅ − LSL) / (X₀.₅ − X₀.₀₀₁₃₅) )
```
These use the fitted distribution's 0.135%, 50% and 99.865% points, which play the role of μ − 3σ, μ and μ + 3σ.

**Never** report normal-based Cpk on clearly skewed data: it can badly mis-state the PPM out of specification, especially in the long tail.

## Relationships

- **is part of**: [[Process Capability & Performance]]
- **uses**: [[Box-Cox Transformation]], [[Johnson Transformation]], [[Lognormal Distribution]], [[Weibull Distribution]]
- **is related to**: [[Anderson-Darling Test]], [[Box-Cox Transformation]], [[Conducting a Capability Study]], [[Data Transformation]], [[Johnson Transformation]], [[Lognormal Distribution]], [[Normality Tests]], [[Skewness]], [[Weibull Distribution]]
