---
id: phase_i_phase_ii
type: Concept
domain: "Control Phase"
aliases: ["Phase 1 phase 2 SPC", "trial limits", "retrospective vs prospective"]
tags: [lssbb/Concept, domain/control]
---
# Phase I vs Phase II SPC

> Phase I is the retrospective analysis of historical data to establish whether the process was stable and to compute reliable control limits (removing explained special causes). Phase II is prospective, real-time monitoring of new data against those fixed limits.

### Phase I
1. Collect 20–25+ subgroups.
2. Compute trial limits and look for signals.
3. Investigate each signal. If an assignable cause is found and fixed, remove the point and recompute.
4. Repeat until the remaining data are stable. Unexplained signals stay in.

### Phase II
- Freeze the limits. Plot new data as it arrives. React to signals with the [[Out-of-Control Action Plan (OCAP)|OCAP]].
- Revise the limits only after a documented, verified process change (show a new phase on the chart).

**In DMAIC:** Measure is mostly Phase I (baseline stability). Control is Phase II, using limits from the improved process after the pilot or verification.

## Relationships

- **is part of**: [[SPC Fundamentals]]
- **is related to**: [[Average Run Length (ARL)]], [[Control Limits]]
