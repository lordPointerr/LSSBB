---
id: is_is_not_analysis
type: Tool
domain: "Analyze Phase"
aliases: ["Is-Is Not", "Kepner-Tregoe problem analysis", "KT analysis", "problem specification"]
tags: [lssbb/Tool, domain/analyze, phase/define, phase/analyze]
---
# Is / Is Not Analysis

> A problem-specification technique (from Kepner-Tregoe problem analysis) that contrasts where, when, what and how much the problem IS observed with where it logically could be but IS NOT. The distinctions and changes point toward the true cause.

### Template
| Dimension | IS | IS NOT (but could be) | Distinction | Change? |
|---|---|---|---|---|
| **What** (object / defect) | Cracks in housing model B | Model A (same line) | B has thinner wall at boss | New mold insert for B in March |
| **Where** (location) | At screw boss #2 | Bosses #1, #3 | #2 is near the gate | – |
| **When** (first seen / pattern) | Since 14 March, mostly 1st hour of shift | Before March; rest of shift | Mold is cold at start-up | Insert change on 12 March |
| **Extent** (how many / trend) | 3.5% of B | > 5%; increasing | – | – |

**Likely cause:** the new insert plus a cold mold at start-up causes weak weld lines at boss #2.

**Test each candidate cause:** does it explain every IS **and** every IS NOT? A good candidate explains all the facts. Then verify it experimentally (run a warm mold vs a cold mold).

## Relationships

- **is part of**: [[Root Cause Analysis]]
- **is related to**: [[8D Problem Solving]], [[Problem Statement]], [[Root Cause Verification]]
- **is used in**: [[Analyze Phase]], [[Define Phase]]
- **is used by**: [[8D Problem Solving]], [[Root Cause Analysis (RCA)]]
- **is illustrated by**: [[Semmelweis and Hand-Washing (Vienna, 1847)]]
