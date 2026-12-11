---
id: project_ed_wait_time
type: Example Project
domain: "Real-World Case Studies"
tags: [lssbb/ExampleProject, domain/case_studies]
---
# Example Project 3: Reducing Emergency Department Waiting (Healthcare Lean Six Sigma)

> An illustrative hospital Lean Six Sigma project. Door-to-provider time (median about 50 minutes) is analyzed with Little's Law, value stream mapping and arrival-versus-staffing analysis. A fast-track stream for low-acuity patients and staffing aligned to demand, tested first in a discrete-event simulation and then a pilot, cut the median wait to under 30 minutes.

*Illustrative project with simulated data.*

### Define
- **Y:** door-to-provider time (minutes from arrival registration to first provider contact). **Baseline:** median ≈ 50 min, 90th percentile about 2 hours. **Goal:** median ≤ 30 min and 90th percentile ≤ 60 min in 6 months.
- **VOC:** patient complaints about waiting; clinicians' concern about the safety of patients waiting for hours; left-without-being-seen (LWBS) rates.
- **Stakeholders:** ED physicians and nurses, registration, the bed-management team, hospital leadership. A strong [[Stakeholder Analysis]] was essential (clinician autonomy).

### Measure
- A **value stream map** of arrival → triage → registration → waiting room → treatment space → provider → disposition. PCE was well under 10%, and most of the time was spent waiting.
- **[[Little's Law|Little's Law]] check:** a daytime arrival rate of about 9 patients per hour and an average wait of about 1 hour imply about 9 patients waiting on average, consistent with head counts in the waiting room (see the computed summary).
- **Arrival pattern by hour vs staffing:** peaks from 10:00 to 14:00 and from 17:00 to 21:00, while provider staffing was flat.

### Analyze
- **Stratification by acuity** (Emergency Severity Index): low-acuity patients (ESI 4–5, about 40% of arrivals) waited longest, queued behind sicker patients for the same treatment spaces. A [[Mann-Whitney U Test|Mann-Whitney test]] confirmed the difference.
- Waiting time increases sharply when the arrivals in the preceding hour exceed provider capacity, which is the queueing effect of utilization approaching 100%.
- **Root causes:** a single queue for all acuities; a staffing pattern not aligned with demand (mura); serial triage and registration.

### Improve
- **Split flow / fast track:** low-acuity patients are seen in a dedicated area by a nurse practitioner during the peaks (a separate value stream).
- Provider-in-triage at peak hours, bedside registration (parallel instead of serial work), and staffing shifted toward the peaks (a form of [[Heijunka (Production Leveling)|capacity leveling]] to match demand).
- A **[[Discrete-Event Simulation|discrete-event simulation]]** of the scenarios predicted the largest gain from fast track plus peak staffing, before any change was made on the floor.
- **Pilot:** 4 weeks. The median door-to-provider time fell to under 30 minutes, a statistically significant change (see the computed summary). The LWBS rate fell, and quality indicators for high-acuity patients were monitored as consequential metrics and did not worsen.

### Control
- A daily [[Run Chart|run chart]] and I-MR chart of the median door-to-provider time, reviewed in the ED's daily huddle (tiered management).
- A **control plan:** fast-track opening criteria (census triggers), a staffing template, an escalation protocol when the waiting census exceeds a threshold ([[Response (Reaction) Plan]]).
- Standard work for the triage nurse and the fast-track provider; visual board of waiting patients by acuity.
- **Results sustained** at 6 months; replication planned in a second hospital's ED.


> [!example] Computed worked example: Project 3 data: demand vs capacity, Little's Law and before/after waiting times

> | Metric (door-to-provider, minutes) | Before (8 weeks) | After pilot (4 weeks) |
> | :--- | ---: | ---: |
> | Median | 49 | 27 |
> | Mean | 59 | 31 |
> | 90th percentile | 106 | 55 |
> | Patients analysed | 8,400 | 4,200 |
>
> **Little's Law check (daytime):** arrival rate ≈ 8.9 patients/h × average wait ≈ 0.99 h ⇒ about **8.8 patients waiting** on average, which matches the head counts taken in the waiting room during the Measure phase.
>
> **Before vs after:** Mann-Whitney (one-sided, 2,000 patients per period) p < 0.0001. The median wait fell from about 49 to 27 minutes, and the 90th percentile fell below the 60-minute goal.
>
> ![[project_ed_summary_60.svg]]


## Relationships

- **is part of**: [[End-to-End Example Projects]]
- **illustrates**: [[Discrete-Event Simulation]], [[Heijunka (Production Leveling)]], [[Lean Healthcare]], [[Little's Law]], [[Mann-Whitney U Test]], [[Run Chart]], [[Value Stream Map (VSM)]]
- **uses**: [[Control Plan]], [[Individuals & Moving Range (I-MR) Chart]], [[Pilot Study]], [[Process Cycle Efficiency (PCE)]], [[Project Charter]], [[Voice of the Customer (VOC)]]
- **is related to**: [[Lean Healthcare]]
