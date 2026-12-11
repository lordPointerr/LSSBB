---
id: control_limits
type: Concept
domain: "Control Phase"
aliases: ["UCL", "LCL", "natural process limits", "3-sigma limits", "trial control limits"]
tags: [lssbb/Concept, domain/control]
---
# Control Limits

> The boundaries of common-cause variation for a plotted statistic, typically the centre line ± 3 standard errors of that statistic, computed from process data. They represent the voice of the process and are not specification limits.

```formula
General form:   UCL / LCL = Centre line ± 3 × (standard error of the plotted statistic)
X̄ chart:  X̿ ± A₂R̄      I chart: X̄ ± 2.66 MR̄      p chart: p̄ ± 3√(p̄(1 − p̄)/n)
```
### Rules for limits
- Compute them from **20–25+ subgroups** (or 20–30+ individual values) of stable process data. Treat earlier limits as "trial".
- Estimate σ from **within-subgroup** variation (R̄, s̄, MR̄), **not** the overall standard deviation. Otherwise shifts inflate the limits and hide themselves.
- **Recalculate** only when a verified, deliberate process change has occurred (and mark the new phase), not every month by habit.
- A negative LCL is set to 0 (or no LCL) for non-negative quantities.

## Relationships

- **is part of**: [[SPC Fundamentals]]
- **uses**: [[Control Chart Constants (A₂, D₃, D₄, d₂, c₄, A₃, B₃, B₄)]], [[Empirical Rule (68-95-99.7)]]
- **is related to**: [[Control Limits vs Specification Limits]], [[Empirical Rule (68-95-99.7)]], [[Phase I vs Phase II SPC]], [[Voice of the Process (VOP)]]
- **requires (prerequisite)**: [[Empirical Rule (68-95-99.7)]], [[Standard Deviation]]
- **contrasts with**: [[Specification Limits (USL, LSL, Target)]]
- **is used by**: [[Control Chart]]
- **is a prerequisite for**: [[Control Chart]]
