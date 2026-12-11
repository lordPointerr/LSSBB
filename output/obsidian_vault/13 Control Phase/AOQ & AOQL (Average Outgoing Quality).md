---
id: aoq_aoql
type: Metric
domain: "Control Phase"
aliases: ["AOQ", "AOQL", "average outgoing quality limit", "rectifying inspection"]
tags: [lssbb/Metric, domain/control, phase/control]
---
# AOQ & AOQL (Average Outgoing Quality)

> For rectifying inspection (rejected lots are 100% screened and defectives replaced), the average outgoing quality AOQ is the expected defect level shipped as a function of the incoming quality. The AOQL is its maximum, the worst average quality the plan can let through in the long run.

```formula
AOQ(p) ≈ p · Pa(p) · (N − n) / N        AOQL = max over p of AOQ(p)
```
**Intuition:** at very good incoming quality, AOQ is low because there are few defects. At very bad incoming quality, AOQ is also low, because most lots are rejected and screened. In between, AOQ peaks: that peak is the AOQL. The Dodge-Romig AOQL tables design plans to guarantee a maximum AOQL while minimizing total inspection. See the AOQ curve in [[Operating Characteristic (OC) Curve]].

## Relationships

- **is part of**: [[Acceptance Sampling]]
- **uses**: [[Operating Characteristic (OC) Curve]]
- **is related to**: [[Acceptance Sampling (acceptance_sampling)]]
- **is used in**: [[Control Phase]]
