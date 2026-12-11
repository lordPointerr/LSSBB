---
id: net_promoter_score
type: Metric
domain: "Organizational Process Management & Measures"
aliases: ["NPS", "net promoter"]
tags: [lssbb/Metric, domain/business_measures, phase/define, phase/control]
---
# Net Promoter Score (NPS)

> A loyalty metric based on the question "How likely are you to recommend us?" (0–10). NPS = % promoters (9–10) − % detractors (0–6), ranging from −100 to +100.

```formula
NPS = %Promoters (9–10) − %Detractors (0–6)        Passives (7–8) count only in the denominator
```
Introduced by Fred Reichheld (HBR, 2003, "The One Number You Need to Grow").

### Worked example with margin of error
1,000 responses: 520 promoters, 300 passives, 180 detractors.

- NPS = 52% − 18% = **+34**.
- Treat each response as +1 / 0 / −1. The variance per response is p_P + p_D − (p_P − p_D)² = 0.52 + 0.18 − 0.34² = 0.5844.
- SE = √(0.5844 / 1000) = 0.0242, so the 95% CI is 34 ± 1.96 × 2.42 ≈ **34 ± 4.7 points**.
- A month-to-month move from 34 to 37 on this sample size is **not** a significant change.

### Black Belt use
- Use detractor comments as a [[Voice of the Customer (VOC)|VOC]] source and categorize them with an [[Affinity Diagram]] and [[Pareto Chart]].
- Drill down from NPS to operational CTQs (delivery time, first-contact resolution) that can be improved.
- Criticisms: a single question, high sampling error, cultural differences in scale use, and gaming if it is tied to bonuses.

## Relationships

- **is part of**: [[Performance Measures & KPIs]]
- **is a type of**: [[Customer Loyalty & Satisfaction Metrics]]
- **is related to**: [[Customer Loyalty & Satisfaction Metrics]], [[Survey Design]], [[Voice of the Customer (VOC)]]
- **is used in**: [[Control Phase]], [[Define Phase]]
