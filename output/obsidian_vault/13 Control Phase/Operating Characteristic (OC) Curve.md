---
id: oc_curve
type: Chart
domain: "Control Phase"
aliases: ["OC curve", "operating characteristic curve"]
tags: [lssbb/Chart, domain/control, phase/control]
---
# Operating Characteristic (OC) Curve

> The curve showing a sampling plan's probability of accepting a lot (Pa) as a function of the lot's true fraction defective. It shows the plan's discrimination, its producer's risk at the AQL and its consumer's risk at the LTPD.

```formula
Single plan (n, c):  Pa(p) = Σ_{d=0..c} C(n, d) pᵈ (1 − p)ⁿ⁻ᵈ       (binomial; hypergeometric for small lots)
```
**Reading it:** the ideal OC curve is a vertical step (accept every good lot, reject every bad one), which only 100% perfect inspection achieves. Larger n makes the curve steeper (more discriminating). Larger c shifts it to the right (more lenient).


> [!example] Computed worked example: OC curves, AQL/LTPD and AOQ for single sampling plans

> Probability of acceptance Pa(p) = P(defectives in the sample ≤ c), binomial model. Each plan is evaluated at an AQL of 1%:
>
> | Plan | Pa at 1% defective | Producer's risk at 1% | p with Pa = 95% | LTPD (p with Pa = 10%) |
> | :--- | ---: | ---: | ---: | ---: |
> | n = 50, c = 1 | 91.1% | 8.9% | 0.72% | 7.56% |
> | n = 100, c = 2 | 92.1% | 7.9% | 0.82% | 5.23% |
> | n = 50, c = 0 | 60.5% | 39.5% | 0.10% | 4.50% |
>
> **AOQ with rectifying inspection** (plan n = 50, c = 1; lots of N = 1000; rejected lots are 100% screened): AOQ(p) = p·Pa(p)·(N − n)/N. The **AOQL** is **1.59%**, reached at an incoming quality of about 3.2%. Long-run outgoing quality is never worse than this on average.
>
> **Reading it:** with n = 50, c = 1, a lot that is 7–8% defective is still accepted 10% of the time. The c = 0 plan protects the customer better (lower LTPD) but rejects more acceptable lots (higher producer's risk). Only a larger n makes the OC curve steeper on both sides.
>
> ![[oc_curve_example_56.svg]]


## Relationships

- **is part of**: [[Acceptance Sampling]]
- **uses**: [[Binomial Distribution]]
- **is related to**: [[Acceptable Quality Level (AQL)]], [[Hypergeometric Distribution]], [[LTPD - RQL (Lot Tolerance Percent Defective)]], [[Producer's Risk (α) & Consumer's Risk (β)]], [[Sampling Plan Types]]
- **is used in**: [[Control Phase]]
- **is used by**: [[AOQ & AOQL (Average Outgoing Quality)]], [[Acceptance Sampling (acceptance_sampling)]]
