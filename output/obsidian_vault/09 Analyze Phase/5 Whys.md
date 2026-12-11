---
id: five_whys
type: Tool
domain: "Analyze Phase"
aliases: ["Five whys", "why-why analysis", "5 why"]
tags: [lssbb/Tool, domain/analyze, phase/analyze]
bok: "IASSC 2.1"
---
# 5 Whys

> A questioning technique that repeatedly asks "why?" (typically about five times) to drill from a problem's symptom down to its root cause. It originated at Toyota and is credited to Sakichi Toyoda and popularized by Taiichi Ohno.

### Ohno's classic example (Toyota Production System, 1978)
1. *Why did the machine stop?* There was an overload and the fuse blew.
2. *Why was there an overload?* The bearing was not sufficiently lubricated.
3. *Why was it not lubricated sufficiently?* The lubrication pump was not pumping enough.
4. *Why was it not pumping enough?* The pump shaft was worn and rattling.
5. *Why was the shaft worn?* There was no strainer attached, and metal scrap got in.

**Countermeasure:** attach a strainer. Replacing the fuse or the pump shaft would only have treated symptoms.

### Doing it well
- Start from a precise problem statement, grounded in facts at the gemba.
- Each answer must be **factual and verifiable**, not a guess. Check it before asking the next "why".
- Branch when several causes contribute, which turns it into a why-why tree.
- Stop when you reach a cause you can control that would prevent recurrence. "Five" is a guide, not a rule.
- Ask "why did we not detect it?" too (the escape point), as in [[8D Problem Solving|8D]].

### Pitfalls
A single linear chain for a multi-causal problem · stopping at "operator error" · answers driven by opinion or politics · different people reaching different "root causes" from the same start (low repeatability) · no data verification.

## Relationships

- **is part of**: [[Root Cause Analysis]]
- **was developed / popularized by**: [[Sakichi Toyoda]], [[Taiichi Ohno]]
- **is a type of**: [[Root Cause Analysis (RCA)]]
- **is related to**: [[A3 Report (A3 Problem Solving)]], [[Cause-and-Effect (Fishbone - Ishikawa) Diagram]], [[Tree Diagram]]
- **is used in**: [[Analyze Phase]]
- **is used by**: [[8D Problem Solving]], [[A3 Report (A3 Problem Solving)]], [[Root Cause Analysis (RCA)]]
