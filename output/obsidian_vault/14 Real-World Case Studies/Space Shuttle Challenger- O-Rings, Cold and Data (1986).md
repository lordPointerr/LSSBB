---
id: case_challenger_oring
type: Case Study
domain: "Real-World Case Studies"
tags: [lssbb/CaseStudy, domain/case_studies]
---
# Space Shuttle Challenger: O-Rings, Cold and Data (1986)

> On 28 January 1986, Challenger broke apart 73 seconds after launch when an O-ring seal in a solid rocket booster failed in unusually cold weather. The night before, engineers had warned about cold; managers reversed the no-launch recommendation; and the data presented had omitted the flights without O-ring problems, which hid the clear temperature relationship.

### What happened
- Launch-day temperature was far colder than for any previous shuttle launch. The Rogers Commission reported about 36 °F (2 °C). The previous coldest launch was 53 °F.
- In a teleconference the night before, Morton Thiokol engineers, including Roger Boisjoly, recommended not launching below 53 °F, citing O-ring resilience concerns. Under pressure from NASA, Thiokol management reconsidered and recommended launching. The Rogers Commission recorded a manager being urged to "take off his engineering hat and put on his management hat".
- The joint's O-rings failed to seal; hot gas escaped and led to the vehicle's breakup. All seven crew members died.

### The data lesson
The charts discussed the night before focused on flights **with** O-ring damage, which seemed to show no clear pattern with temperature. Including **all** flights, especially the many warm-weather flights without problems, shows a strong relationship: every flight below about 65 °F had experienced O-ring thermal distress. Analyses such as Dalal, Fowlkes & Hoadley (1989) and Edward Tufte's critiques of the charts used logistic models and better graphics to show it.

During the Rogers Commission hearings, physicist Richard Feynman famously dipped a piece of O-ring material in ice water to show its loss of resilience.

### Organizational lessons
- **[[Groupthink|Groupthink]]** and schedule pressure overrode engineering judgment.
- **Normalization of deviance** (Diane Vaughan's term): erosion seen on earlier flights had gradually been accepted as normal.
- The burden of proof was inverted: engineers had to prove it was *unsafe*, rather than managers proving it was *safe*.


> [!example] Computed worked example: Logistic regression on real data: O-ring thermal distress vs launch temperature (Challenger)

> **Real data:** the 23 Space Shuttle launches before Challenger with recovered boosters. For each: launch temperature (°F), and whether any field-joint O-ring showed thermal distress (1 = yes), as commonly analysed following Dalal, Fowlkes & Hoadley (1989).
>
> **Raw pattern:** 4 of 4 launches below 65 °F had O-ring distress, vs 3 of 19 launches at 65 °F or above.
>
> | Logistic model: logit(p) = β₀ + β₁·T | Estimate |
> | :--- | ---: |
> | β₀ (intercept) | 15.043 |
> | β₁ (per °F) | −0.2322 (p = 0.0320) |
> | Odds ratio for a 10 °F *drop* | e^(10 × 0.2322) = **10.2×** higher odds of distress |
> | McFadden pseudo-R² | 0.281 |
>
> Predicted probability of O-ring thermal distress:
>
> | Launch temperature | P(distress) |
> | :--- | ---: |
> | 81 °F | 2.3% |
> | 70 °F | 23.0% |
> | 65 °F | 48.8% |
> | 60 °F | 75.3% |
> | 53 °F | 93.9% |
> | **36 °F (Challenger launch)** | **99.88%** |
>
> **Caveats:** 36 °F is far below every previous launch (53–81 °F), so this is a large extrapolation, and the model predicts distress, not catastrophic failure. But every reasonable model fitted to the **complete** data points the same way: the risk rises sharply as temperature falls. The charts discussed the night before showed only the flights *with* damage, which hid the pattern.
>
> ![[logistic_challenger_57.svg]]


## Relationships

- **is part of**: [[Statistics & Data That Changed History]]
- **illustrates**: [[Failure Mode and Effects Analysis (FMEA)]], [[Groupthink]], [[Logistic Regression]], [[Sampling Bias]], [[Scatter Diagram]]
- **is related to**: [[Boeing 737 MAX and MCAS (2018–2019)]], [[Correlation vs Causation]], [[Groupthink]], [[Logistic Regression]], [[Space Shuttle Columbia and Normalization of Deviance (2003)]]
