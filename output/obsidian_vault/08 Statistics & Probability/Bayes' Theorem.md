---
id: bayes_theorem
type: Concept
domain: "Statistics & Probability"
aliases: ["Bayes rule", "Bayesian updating", "posterior probability", "positive predictive value"]
tags: [lssbb/Concept, domain/statistics]
---
# Bayes' Theorem

> The rule for updating probabilities with new evidence, P(A | B) = P(B | A) · P(A) ÷ P(B). In quality work it shows why, when defects are rare, most items flagged by an imperfect inspection can be good.

```formula
P(A | B) = P(B | A) · P(A) / P(B),     P(B) = P(B | A)P(A) + P(B | not A)P(not A)
```
**Why it matters:** in a process with very few defects, even a good inspection produces many false alarms relative to the true detections. People routinely overestimate P(defective | flagged), a mistake known as base-rate neglect.


> [!example] Computed worked example: Bayes' theorem: how reliable is a 'reject' from an inspection system?

> A vision system detects **95%** of defective parts (sensitivity) and falsely rejects **3%** of good parts. The process makes **2%** defectives. Out of 10,000 parts:
>
> |  | Flagged (reject) | Passed | Total |
> | :--- | ---: | ---: | ---: |
> | Truly defective | 190 | 10 | 200 |
> | Truly good | 294 | 9,506 | 9,800 |
> | Total | 484 | 9,516 | 10,000 |
>
> P(defective | flagged) = 190 / 484 = **39.3%**. By Bayes' theorem: (0.95 × 0.02) / (0.95 × 0.02 + 0.03 × 0.98).
>
> Most rejected parts are actually good, because good parts vastly outnumber bad ones. P(good | passed) = **99.89%**. **Implications:** re-inspect rejects before scrapping them, tighten false-alarm rates, and above all reduce the defect rate at the source.
>
> ![[bayes_inspection_17.svg]]


## Relationships

- **is part of**: [[Probability Concepts]]
- **uses**: [[Conditional Probability]]
- **is related to**: [[Attribute Agreement Analysis]], [[Conditional Probability]], [[Impact of Measurement Error]]
- **requires (prerequisite)**: [[Conditional Probability]]
