---
id: statistical_process_control
type: Methodology
domain: "Control Phase"
aliases: ["SPC", "statistical process control"]
tags: [lssbb/Methodology, domain/control, phase/measure, phase/control]
bok: "ASQ CSSBB VIII.A · IASSC 5.2"
---
# Statistical Process Control (SPC)

> Using statistical methods, chiefly control charts, to monitor a process over time, distinguish common-cause from special-cause variation, signal when action is needed (and when it is not), and so maintain stability, prevent defects and provide data for improvement.

### Objectives
- **Monitor** process performance in real time and detect shifts, trends and unusual events quickly.
- **Separate signal from noise:** react to special causes, and leave common-cause variation alone (avoiding [[Tampering (Over-adjustment)]]).
- **Prevent** defects by catching the process drifting before it produces out-of-specification output.
- **Reduce variation**, since each investigated signal is a learning opportunity.
- **Provide evidence** of stability, which is a prerequisite for capability claims and sustained gains.

### Deploying SPC in a Control phase
1. Choose what to chart: the critical **Xs** (process inputs, for prevention) and the key **Ys** (outputs, for verification), from the FMEA and control plan.
2. Validate the measurement system ([[Measurement System Re-Analysis]]).
3. Design [[Rational Subgrouping|rational subgroups]] and the sampling frequency.
4. Select the chart ([[Control Chart Selection]]).
5. Compute limits from stable data ([[Phase I vs Phase II SPC|Phase I]]); agree on the run rules.
6. Write the [[Out-of-Control Action Plan (OCAP)|out-of-control action plan]] and train the people who plot and react.
7. Monitor (Phase II), review the charts in tiered meetings, and recalculate the limits only after verified process changes.

## Relationships

- **is part of**: [[SPC Fundamentals]]
- **was developed / popularized by**: [[Walter A. Shewhart]]
- **uses**: [[Control Chart Selection]], [[Control Chart]], [[Out-of-Control Action Plan (OCAP)]], [[Rational Subgrouping]], [[Western Electric Rules]]
- **detects**: [[Special Cause Variation]]
- **is related to**: [[1931 · Economic Control of Quality of Manufactured Product]], [[Control Plan]], [[Process Stability (Statistical Control)]], [[Tampering (Over-adjustment)]], [[Variation]]
- **is used in**: [[Control Phase]], [[Measure Phase]]
- **is used by**: [[Control Plan]], [[Sustaining Improvements]]
- **is a prerequisite for**: [[Control Plan]]
