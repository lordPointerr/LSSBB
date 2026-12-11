---
id: statistical_vs_practical_significance
type: Concept
domain: "Analyze Phase"
aliases: ["Practical significance", "business significance", "clinical significance"]
tags: [lssbb/Concept, domain/analyze]
bok: "ASQ CSSBB VI.B.1 · IASSC 3.3"
---
# Statistical vs Practical Significance

> Statistical significance means an effect is unlikely to be due to chance. Practical significance means the effect is large enough to matter to the business or customer. With large samples, trivial effects become statistically significant; with small samples, important effects can be missed.

| Situation | Statistical | Practical | Action |
|---|---|---|---|
| 50,000 calls: handle time down 0.2 min (p < 0.001) | Yes | Probably not | Not worth a costly rollout |
| 12 parts: strength up 15% (p = 0.08) | No | Yes, potentially | Collect more data; the test may be underpowered |
| 200 invoices: errors down from 6% to 1.5% (p < 0.001) | Yes | Yes | Implement |

**Best practice:** define the **minimum practically important difference Δ** in advance, size the study to detect it ([[Sample Size Determination]]), and report the **confidence interval** of the effect, which shows both the statistical and the practical picture.

## Relationships

- **is part of**: [[Hypothesis Testing Fundamentals]]
- **is related to**: [[Confidence Interval]], [[Effect Size]], [[Equivalence Testing (TOST)]], [[p-Value]]
