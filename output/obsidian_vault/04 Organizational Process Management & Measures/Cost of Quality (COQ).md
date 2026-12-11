---
id: cost_of_quality
type: Metric
domain: "Organizational Process Management & Measures"
aliases: ["COQ", "PAF model", "quality costs", "prevention appraisal failure"]
tags: [lssbb/Metric, domain/business_measures, phase/define, phase/control]
bok: "ASQ CSSBB II.C.2 · IASSC 1.2"
---
# Cost of Quality (COQ)

> The total cost of achieving quality and of failing to achieve it, classified in the prevention–appraisal–failure (PAF) model: prevention, appraisal, internal failure and external failure costs.

```formula
COQ = Cost of good quality (Prevention + Appraisal) + Cost of poor quality (Internal failure + External failure)
```
| Category | Definition | Examples |
|---|---|---|
| [[Prevention Costs|Prevention]] | Preventing defects from occurring | Training, FMEA, design reviews, capability studies, poka-yoke, supplier development |
| [[Appraisal Costs|Appraisal]] | Finding defects by measuring and evaluating | Inspection, testing, audits, calibration, test equipment |
| [[Internal Failure Costs|Internal failure]] | Defects found **before** delivery | Scrap, rework, re-inspection, downgrades, downtime, failure analysis |
| [[External Failure Costs|External failure]] | Defects found **after** delivery | Warranty, returns, complaints, recalls, liability, lost customers |

### Worked example (annual, mid-size manufacturer, sales $80M)
| Category | Items | $ |
|---|---|---|
| Prevention | Training $120k, FMEA/APQP $60k, PM $90k | 270,000 |
| Appraisal | Inspectors $650k, lab tests $210k, calibration $40k | 900,000 |
| Internal failure | Scrap $1.1M, rework $700k, downtime $300k | 2,100,000 |
| External failure | Warranty $1.3M, returns handling $250k, penalties $150k | 1,700,000 |
| **Total COQ** | | **4,970,000 (6.2% of sales)** |

Failure costs ($3.8M) are about 76% of COQ. Shifting money into prevention typically lowers the total. That is the modern view: the **optimum is near zero defects**, not at some "acceptable quality level".

### Typical magnitude
Published estimates of COQ vary widely, often from a few percent to over 20% of sales, and are usually underestimated because hidden costs are left out. A frequently quoted Six Sigma rule of thumb links COPQ to sigma level (very roughly 25–40% of sales at 3σ and under 1% at 6σ). Treat it as an illustration, not a law.

## Relationships

- **is part of**: [[Cost of Quality]]
- **was developed / popularized by**: [[Armand V. Feigenbaum]]
- **is related to**: [[1979 · Crosby's Quality Is Free]], [[Cost of Poor Quality (COPQ)]], [[Crosby's Four Absolutes of Quality]], [[Deming Chain Reaction]], [[Feigenbaum's Total Quality Control]], [[Hidden Factory]], [[Juran Trilogy]]
- **is used in**: [[Control Phase]], [[Define Phase]]
- **has subtype**: [[Appraisal Costs]], [[Cost of Poor Quality (COPQ)]], [[External Failure Costs]], [[Internal Failure Costs]], [[Prevention Costs]]
