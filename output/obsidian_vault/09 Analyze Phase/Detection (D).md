---
id: detection_rating
type: Metric
domain: "Analyze Phase"
aliases: ["Detection rating", "D rating", "detectability"]
tags: [lssbb/Metric, domain/analyze, phase/analyze, phase/improve, phase/control]
---
# Detection (D)

> The FMEA rating (typically 1–10) of how likely current detection controls are to detect the cause or failure mode before the product leaves the process or design stage. 10 means no detection; 1 means detection is certain, or the failure is prevented by design or mistake-proofing.

| Rating | Detection method (generic process example) |
|---|---|
| 10 | No detection control, or it cannot detect |
| 9 | Random audits only |
| 7–8 | Visual or manual inspection |
| 5–6 | Manual gauging; variables SPC with an operator reaction |
| 3–4 | Automated in-station gauging with automatic stop or quarantine |
| 2 | Error detection at the source, preventing the defect from being made |
| 1 | Error-proofed by design: the failure mode cannot occur or cannot pass |

**Insight:** 100% visual inspection is typically only about 80–90% effective, because of fatigue and look-alikes. It is a weak control, which is why mistake-proofing ([[Poka-Yoke (Mistake-Proofing)]]) is preferred.

## Relationships

- **is part of**: [[Failure Mode & Effects Analysis]]
- **is a type of**: [[Failure Mode and Effects Analysis (FMEA)]]
- **is related to**: [[Design for Testability (DfT)]], [[Occurrence (O)]], [[Poka-Yoke (Mistake-Proofing)]], [[Severity (S)]], [[Source Inspection]]
- **is used in**: [[Analyze Phase]], [[Control Phase]], [[Improve Phase]]
- **is used by**: [[Action Priority (AP)]], [[Failure Mode and Effects Analysis (FMEA)]], [[Risk Priority Number (RPN)]]
- **is a prerequisite for**: [[Risk Priority Number (RPN)]]
- **is illustrated by**: [[Therac-25 Radiation Overdoses (1985–1987)]]
