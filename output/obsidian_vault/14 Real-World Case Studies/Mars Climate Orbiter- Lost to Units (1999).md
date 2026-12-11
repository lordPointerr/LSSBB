---
id: case_mars_climate_orbiter
type: Case Study
domain: "Real-World Case Studies"
tags: [lssbb/CaseStudy, domain/case_studies]
---
# Mars Climate Orbiter: Lost to Units (1999)

> NASA's Mars Climate Orbiter was lost in September 1999 during Mars orbit insertion because ground software from one team produced thruster impulse data in imperial units (pound-force seconds) where the navigation software expected metric units (newton-seconds). The trajectory errors accumulated undetected.

### Root cause (Mishap Investigation Board, 1999)
A contractor's ground software supplied small-forces (thruster firing) data in pound-force seconds, contrary to the interface specification, which required newton-seconds. The navigation team used the values as if they were metric, underestimating the effect of the thruster firings by a factor of about 4.45 (1 lbf ≈ 4.45 N). Over months of cruise, the small errors accumulated. The spacecraft approached Mars far lower than planned and was lost.

**Contributing factors** identified: inadequate verification of the interface data, anomalies in the navigation data not fully investigated, insufficient communication between teams, and reduced staffing and oversight under a "faster, better, cheaper" approach.

### Lessons
- **Operational definitions include units.** Every interface needs explicit, verified data definitions ([[Operational Definition]]).
- **Small persistent deviations** (a drift) deserve investigation, as a CUSUM-type signal would. They are not noise.
- The failure modes of handoffs between organizations belong in the FMEA.

## Relationships

- **is part of**: [[Failures, Disasters & Root Causes]]
- **illustrates**: [[Data Integrity & Accuracy]], [[Failure Mode and Effects Analysis (FMEA)]], [[Operational Definition]], [[Root Cause Analysis (RCA)]]
- **is related to**: [[Hubble Space Telescope Mirror Flaw (1990)]], [[Operational Definition]]
