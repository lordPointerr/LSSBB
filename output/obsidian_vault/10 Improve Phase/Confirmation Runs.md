---
id: confirmation_runs
type: Tool
domain: "Improve Phase"
aliases: ["Confirmation experiment", "verification runs", "validation runs"]
tags: [lssbb/Tool, domain/improve, phase/improve]
bok: "IASSC 4.4"
---
# Confirmation Runs

> Additional experimental runs at the chosen optimal settings to verify that the response matches the model's prediction (it falls within the prediction interval). They validate the model before full implementation.

**Procedure:** run 3–10 (or more) trials at the recommended settings under normal conditions, with normal operators and materials. Compare the average with the model's prediction and **prediction interval**.

- **Within the interval:** the model is confirmed. Proceed to the pilot and implementation.
- **Outside the interval:** the model is inadequate (missing interaction or curvature, an aliased effect, uncontrolled noise, or a changed process). Investigate before rolling out.

Confirmation runs protect against acting on chance findings, especially after screening many effects ([[Multiple Comparisons Problem]]).

<!-- ======================================================= IMPLEMENTATION -->

## Relationships

- **is part of**: [[Analyzing Experiments]]
- **is related to**: [[Confidence vs Prediction Intervals (Regression)]], [[Pilot Study]]
- **is used in**: [[Improve Phase]]
- **follows**: [[Analyzing a Designed Experiment (Step by Step)]]
