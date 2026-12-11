---
id: critical_chain_project_management
type: Methodology
domain: "Lean Enterprise & Lean Tools"
aliases: ["CCPM", "critical chain", "buffer management", "fever chart"]
tags: [lssbb/Methodology, domain/lean_enterprise]
---
# Critical Chain Project Management (CCPM)

> Goldratt's project management method (1997) that schedules around the resource-constrained critical chain, removes hidden safety from individual task estimates and pools it into project, feeding and resource buffers, discourages multitasking, and manages execution by buffer consumption.

### Ideas
- Individual task estimates include large safety margins, which are then wasted by **Parkinson's law** (work expands to fill the time), **student syndrome** (starting late), and the fact that early finishes are not passed on.
- **Cut the task estimates** (to about a 50% likelihood duration) and **aggregate the safety** into a **project buffer** at the end and **feeding buffers** where non-critical chains join the critical chain.
- The critical **chain** accounts for resource dependencies, not just task dependencies.
- **Avoid bad multitasking.** Switching between projects stretches all of them.
- Track a **fever chart:** % of the critical chain completed vs % of the buffer consumed (green, yellow, red zones).

**For LSS deployments:** limiting the number of active projects per belt (a WIP limit) and finishing projects before starting new ones applies the same logic to the [[Project Pipeline (Portfolio)]].

## Relationships

- **is part of**: [[Theory of Constraints]]
- **is a type of**: [[Theory of Constraints (TOC)]]
- **contrasts with**: [[Critical Path Method (CPM)]]
- **is related to**: [[Critical Path Method (CPM)]], [[Obeya (-Big Room-)]], [[PERT (Program Evaluation and Review Technique)]], [[Project Pipeline (Portfolio)]]
