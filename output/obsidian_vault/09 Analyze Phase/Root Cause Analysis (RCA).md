---
id: root_cause_analysis
type: Methodology
domain: "Analyze Phase"
aliases: ["RCA", "root cause", "causal analysis"]
tags: [lssbb/Methodology, domain/analyze, phase/analyze]
bok: "ASQ CSSBB VI.D.2"
---
# Root Cause Analysis (RCA)

> A structured process for identifying the fundamental, controllable cause(s) of a problem (the cause which, if removed, prevents recurrence) rather than treating symptoms. It moves from generating possible causes to verifying them with data.

### Symptom → direct cause → root cause
- **Symptom:** a customer received the wrong part.
- **Direct (physical) cause:** the picker took a part from the wrong bin.
- **Contributing cause:** two look-alike parts are stored in adjacent bins with similar labels.
- **Root cause (system level):** there is no rule or poka-yoke for storing look-alike parts, and location assignment ignores similarity.

"Human error" is **never** an acceptable root cause. Ask *why* the system allowed the error ([[Poka-Yoke (Mistake-Proofing)]]).

### Process
1. Define the problem precisely ([[Problem Statement]], [[Is - Is Not Analysis]]).
2. Gather data and evidence (gemba, records, failed parts).
3. Generate possible causes ([[Cause-and-Effect (Fishbone - Ishikawa) Diagram]], [[5 Whys]], [[Fault Tree Analysis (FTA)]], process analysis).
4. Narrow them down ([[Cause-and-Effect Matrix (XY Matrix)]], [[Multivoting]], [[Multi-Vari Analysis]]).
5. **Verify** with data or experiments ([[Root Cause Verification]]).
6. Define corrective actions that address the root cause, and confirm they work.

### Levels of cause (useful in safety and service)
**Physical** (what failed) · **human** (what people did or did not do) · **latent / organizational** (the policies, designs, incentives and training that allowed it). Lasting fixes target latent causes.

## Relationships

- **is part of**: [[Root Cause Analysis]]
- **uses**: [[5 Whys]], [[Cause-and-Effect (Fishbone - Ishikawa) Diagram]], [[Fault Tree Analysis (FTA)]], [[Is - Is Not Analysis]], [[Root Cause Verification]]
- **is related to**: [[8D Problem Solving]], [[Genchi Genbutsu (Go and See)]], [[Hypothesis Testing]], [[Root Cause Verification]], [[TOC Thinking Processes]]
- **is used in**: [[Analyze Phase]]
- **has subtype**: [[5 Whys]], [[8D Problem Solving]]
- **is illustrated by**: [[Hubble Space Telescope Mirror Flaw (1990)]], [[Hyatt Regency Walkway Collapse (1981)]], [[Mars Climate Orbiter- Lost to Units (1999)]], [[Samsung Galaxy Note 7 Battery Fires (2016)]], [[Therac-25 Radiation Overdoses (1985–1987)]], [[Toyota Recalls & Quality Crisis (2009–2011)]]
