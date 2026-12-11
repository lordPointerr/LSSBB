---
id: case_boeing_737max
type: Case Study
domain: "Real-World Case Studies"
tags: [lssbb/CaseStudy, domain/case_studies]
---
# Boeing 737 MAX and MCAS (2018–2019)

> Two Boeing 737 MAX crashes, Lion Air 610 (October 2018) and Ethiopian Airlines 302 (March 2019), killing 346 people, were linked to the MCAS flight-control software. Relying on a single angle-of-attack sensor, it repeatedly commanded nose-down trim when that sensor failed. Investigations pointed to design assumptions, single points of failure, inadequate disclosure and training, and organizational and certification issues.

### Key technical issues identified by investigations
- MCAS used input from **one** angle-of-attack sensor. A faulty sensor could trigger repeated, powerful nose-down stabilizer commands, a **single point of failure** for a catastrophic effect.
- The design assumed pilots would recognize and counter an erroneous MCAS activation within a few seconds. The accidents showed that this assumption about the human response was unrealistic in a confusing, alarm-filled cockpit.
- Pilots were not initially informed about MCAS in their manuals and training.

### Outcome
The 737 MAX was grounded worldwide from March 2019 until regulators began approving its return in late 2020, after software changes (cross-checking both AoA sensors, limiting MCAS authority) and new training. The US House committee report (2020) and other investigations criticized production and schedule pressure, the certification process and safety culture.

### Lessons for FMEA and risk analysis
- **Severity 9–10 effects must not depend on a single sensor or component** (redundancy, a plausibility check). See [[Fault Tree Analysis (FTA)|single-event cut sets]].
- **"Detection by the operator"** is a weak control. Human-response assumptions need validation (human factors).
- Organizational pressure can erode engineering judgment ([[Groupthink]], normalization of deviance).

## Relationships

- **is part of**: [[Failures, Disasters & Root Causes]]
- **illustrates**: [[Failure Mode and Effects Analysis (FMEA)]], [[Fault Tree Analysis (FTA)]], [[Groupthink]], [[Risk Analysis & Mitigation (Solutions)]], [[Severity (S)]]
- **is related to**: [[Failure Mode and Effects Analysis (FMEA)]], [[Hyatt Regency Walkway Collapse (1981)]], [[Samsung Galaxy Note 7 Battery Fires (2016)]], [[Space Shuttle Challenger- O-Rings, Cold and Data (1986)]], [[Therac-25 Radiation Overdoses (1985–1987)]]
