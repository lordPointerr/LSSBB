---
id: pacemaker_process
type: Concept
domain: "Lean Enterprise & Lean Tools"
aliases: ["Pacemaker", "scheduling point"]
tags: [lssbb/Concept, domain/lean_enterprise]
---
# Pacemaker Process

> The single process in a value stream that is scheduled by customer orders and sets the pace for the whole stream. Processes downstream of it flow in FIFO, and processes upstream are pulled by it (supermarkets and kanban).

**Choosing it:** usually the most downstream process that runs in continuous flow (often final assembly). Scheduling one point only, instead of every process, simplifies control and reduces mura. The **heijunka box** levels the work released to the pacemaker. In custom (make-to-order) streams the pacemaker may be further upstream, followed by FIFO lanes.

## Relationships

- **is part of**: [[Flow, Pull & Leveling]]
- **is related to**: [[FIFO Lane]], [[Heijunka (Production Leveling)]], [[Push vs Pull Systems]], [[Supermarket (Pull System Store)]], [[Takt Time]], [[Value Stream Map (VSM)]]
- **is used by**: [[Heijunka (Production Leveling)]]
