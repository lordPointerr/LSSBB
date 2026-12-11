---
id: case_therac25
type: Case Study
domain: "Real-World Case Studies"
tags: [lssbb/CaseStudy, domain/case_studies]
---
# Therac-25 Radiation Overdoses (1985–1987)

> The Therac-25 radiation therapy machine delivered massive overdoses to several patients in at least six accidents (some fatal) between 1985 and 1987. Software errors, the removal of hardware safety interlocks present in earlier models, cryptic error messages and inadequate incident investigation combined to cause the accidents.

### Contributing causes (Leveson & Turner's 1993 analysis)
- **Software race conditions:** a fast operator editing the treatment settings could leave the machine in an unsafe configuration (high-power beam without the proper target in place).
- **Removed hardware interlocks:** earlier Therac models had independent hardware interlocks. The Therac-25 relied on software alone.
- **Poor human-machine interface:** cryptic messages (such as "Malfunction 54") that operators learned to override.
- **Inadequate response:** early reports were dismissed, and fixes addressed symptoms rather than root causes.

### Lessons
- **Independent, physical mistake-proofing** ([[Poka-Yoke (Mistake-Proofing)]]) for severity-10 hazards. Never rely on a single layer of protection.
- An error message the operator can routinely bypass is not a control. It is a weak warning-type device.
- Treat incident reports as special-cause signals that require root-cause analysis.

## Relationships

- **is part of**: [[Failures, Disasters & Root Causes]]
- **illustrates**: [[Detection (D)]], [[Failure Mode and Effects Analysis (FMEA)]], [[Poka-Yoke (Mistake-Proofing)]], [[Root Cause Analysis (RCA)]]
- **is related to**: [[Boeing 737 MAX and MCAS (2018–2019)]]
