---
id: measurement_error_impact
type: Concept
domain: "Measure Phase"
aliases: ["Effect of gage error", "misclassification", "observed vs actual capability"]
tags: [lssbb/Concept, domain/measure]
---
# Impact of Measurement Error

> How measurement variation distorts decisions. It inflates observed variation (lowering apparent capability), causes misclassification of parts near specification limits (false accepts and rejects), and reduces the power of control charts and hypothesis tests.

### Effect on capability
```formula
σ_obs² = σ_actual² + σ_ms²    ⇒    Cp_actual = Cp_obs / √(1 − (%GRR_studyvar/100)²)
```
With %GRR = 30% of study variation, the actual Cp is about **1.05 ×** the observed Cp. With %GRR = 50%, it is about **1.15 ×**. A poor gage makes a good process look worse.

### Misclassification near the specification limits
Parts whose true value lies within a few σ_ms of a limit can be measured on the wrong side of it:
- **False reject** (good part scrapped): producer's risk, which costs money.
- **False accept** (bad part shipped): consumer's risk, which risks failures and complaints.

### Effect on analysis
Measurement noise adds to the error term, which lowers the power of [[Hypothesis Testing|tests]] and [[Design of Experiments (DOE)|DOE]] and widens control limits, so real shifts go undetected. A gross **bias** can make everything look fine while it is not (see [[Hubble Space Telescope Mirror Flaw (1990)]]).

<!-- ========================================================= CAPABILITY -->

## Relationships

- **is part of**: [[Measurement System Analysis]]
- **is related to**: [[Bayes' Theorem]], [[Cp (Process Capability Ratio)]], [[Measurement System Analysis (MSA)]], [[Measurement Uncertainty]], [[Producer's Risk (α) & Consumer's Risk (β)]]
- **is illustrated by**: [[Hubble Space Telescope Mirror Flaw (1990)]]
