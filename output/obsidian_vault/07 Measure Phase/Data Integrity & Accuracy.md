---
id: data_integrity
type: Concept
domain: "Measure Phase"
aliases: ["Data quality", "data cleaning", "ALCOA"]
tags: [lssbb/Concept, domain/measure, phase/measure]
bok: "ASQ CSSBB V.B.3"
---
# Data Integrity & Accuracy

> Ensuring data are accurate, complete, consistent, timely and traceable from collection to analysis, through good collection design, validation checks, cleaning and an audit trail (the ALCOA principles: attributable, legible, contemporaneous, original, accurate).

### Common data problems and checks
| Problem | Check / prevention |
|---|---|
| Transcription errors | Electronic capture, double entry, range checks |
| Missing values | Required fields; investigate the pattern of missingness (random or not?) |
| Duplicates | Unique IDs, de-duplication |
| Impossible values (negative time, 30 Feb) | Validation rules |
| Rounding / flinching (values avoid the spec limit) | Look for "notches" in histograms near limits |
| Unit inconsistencies (mm vs inch) | A single unit in the operational definition |
| Out-of-sequence time stamps | Synchronize clocks; audit trail |

**ALCOA** (used in regulated industries): data must be **A**ttributable (who/when), **L**egible, **C**ontemporaneous (recorded at the time), **O**riginal (or a certified copy), **A**ccurate. ALCOA+ adds complete, consistent, enduring and available.

**Never delete "outliers" without a documented assignable cause.** Investigate them ([[Outliers]]).

## Relationships

- **is part of**: [[Data Types & Data Collection]]
- **is related to**: [[Data Collection Plan]], [[Measurement System Analysis (MSA)]], [[Outliers]], [[Resolution & Discrimination (Rule of Ten)]]
- **is used in**: [[Measure Phase]]
- **is illustrated by**: [[Mars Climate Orbiter- Lost to Units (1999)]], [[Takata Airbag Inflator Ruptures]]
