---
id: case_samsung_note7
type: Case Study
domain: "Real-World Case Studies"
tags: [lssbb/CaseStudy, domain/case_studies]
---
# Samsung Galaxy Note 7 Battery Fires (2016)

> Samsung recalled the Galaxy Note 7 in 2016 after battery fires, replaced the batteries with ones from a second supplier, and then had to discontinue the phone when replacement units also failed. In January 2017 investigations attributed the fires to two different battery defects, one a design issue and one a manufacturing issue, at the two suppliers.

### Timeline
- **August 2016:** launch.
- **Early September:** reports of fires lead to a global recall. The batteries from one supplier are replaced with batteries from another.
- **October:** replacement phones also catch fire. Production is halted and the model is permanently discontinued.

### Root causes (Samsung's January 2017 announcement, with independent investigators)
- **Battery A:** a design problem. The battery's upper corner area did not leave enough space, so the electrodes could bend or deform, causing short circuits.
- **Battery B:** manufacturing problems. Abnormal welding burrs on the electrode could penetrate the separator, and insulation tape was missing in some cells, again causing short circuits.

Samsung then introduced an "8-point battery safety check" and other process changes.

### Lessons for Black Belts
- **The first corrective action assumed a single cause** (supplier A), and replacing it did not solve the problem. Verify root causes **before** wide corrective action ([[Root Cause Verification]]).
- **Different failure mechanisms can produce the same symptom.** Stratify by supplier and analyze each population ([[Stratification]]).
- **Design margin vs aggressive packaging:** a DFMEA should flag severity-10 effects with little margin.
- External failure costs were enormous (widely estimated in the billions of dollars), plus brand damage ([[External Failure Costs]]).

## Relationships

- **is part of**: [[Failures, Disasters & Root Causes]]
- **illustrates**: [[8D Problem Solving]], [[Design FMEA (DFMEA)]], [[External Failure Costs]], [[Root Cause Analysis (RCA)]], [[Root Cause Verification]]
- **is related to**: [[Boeing 737 MAX and MCAS (2018–2019)]], [[External Failure Costs]], [[Takata Airbag Inflator Ruptures]]
