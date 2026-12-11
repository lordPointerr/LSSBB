---
id: heijunka
type: Tool
domain: "Lean Enterprise & Lean Tools"
aliases: ["Production leveling", "load leveling", "heijunka box", "level scheduling", "mixed-model scheduling", "EPEI"]
tags: [lssbb/Tool, domain/lean_enterprise, phase/improve]
---
# Heijunka (Production Leveling)

> Leveling the volume and mix of production over time (for example, making a little of every product every day in a repeating sequence instead of large batches of each), so that upstream processes and suppliers see stable, predictable demand. It is often implemented with a heijunka box.

### Example
Weekly demand is 200 A, 120 B and 80 C (400 units, 5 days).
- **Batch schedule:** Mon–Tue A, Wed–Thu B, Fri C. Upstream sees wild swings, and finished-goods inventory is high.
- **Leveled daily:** 40 A, 24 B and 16 C every day, in a repeating sequence such as A-B-A-C-A-B-A-B-A-C… (mix leveling).

### Heijunka box
A wall cabinet with columns for time intervals (the "pitch", for example 20 minutes = takt × pack quantity) and rows for products. Kanban cards placed in the slots release the work at a steady pace.

**EPEI (every part every interval)** measures how often every part can be made. Shorter changeovers ([[SMED (Single-Minute Exchange of Die)]]) shorten EPEI and allow more leveling.

## Relationships

- **is part of**: [[Flow, Pull & Leveling]]
- **uses**: [[Pacemaker Process]], [[Takt Time]]
- **reduces / eliminates**: [[Muda, Mura, Muri (the 3 Ms)]]
- **is related to**: [[Batch Size Reduction]], [[Kanban]], [[Muda, Mura, Muri (the 3 Ms)]], [[Pacemaker Process]], [[SMED (Single-Minute Exchange of Die)]], [[Takt Time]], [[The TPS House]]
- **is used in**: [[Improve Phase]]
- **is used by**: [[Toyota Production System (TPS)]]
- **is illustrated by**: [[Example Project 3- Reducing Emergency Department Waiting (Healthcare Lean Six Sigma)]]
