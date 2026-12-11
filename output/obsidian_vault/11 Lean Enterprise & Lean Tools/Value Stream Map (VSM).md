---
id: value_stream_map
type: Tool
domain: "Lean Enterprise & Lean Tools"
aliases: ["VSM", "value stream mapping", "current state map", "future state map", "Learning to See"]
tags: [lssbb/Tool, domain/lean_enterprise, phase/define, phase/measure, phase/analyze, phase/improve]
bok: "ASQ CSSBB V.A.2 · IASSC 2.1"
---
# Value Stream Map (VSM)

> A Lean mapping tool that shows the material and information flows needed to bring a product family from supplier to customer, with process data (cycle time, changeover, uptime), inventory and a timeline comparing total lead time with value-added time. It is used to design a leaner future state.

### Building the current-state map (Rother & Shook, *Learning to See*, 1998)
1. Choose one **product family** (similar processing steps).
2. Draw the **customer** (demand, takt) in the top right and the **supplier** in the top left.
3. Walk the actual flow from shipping back upstream. Draw **process boxes** with **data boxes**: cycle time (C/T), changeover (C/O), uptime, operators, batch size, scrap.
4. Draw the **inventory triangles** with quantities, and convert them to days (inventory ÷ daily demand).
5. Draw the **information flow:** production control, forecasts, schedules, push arrows vs kanban.
6. Draw the **timeline** at the bottom: waiting days (from inventory) vs processing times. Sum them to get **lead time** and **VA time**, and compute PCE.

### Example timeline summary
| Inventory before | Days | Process | C/T |
|---|---|---|---|
| Raw steel | 5.0 | Stamping | 1 s |
| Stamped parts | 4.6 | Welding | 39 s |
| Welded | 1.1 | Assembly 1 | 62 s |
| Sub-assemblies | 1.6 | Assembly 2 | 40 s |
| Finished goods | 2.7 | Ship | – |
| **Lead time** | **15 days** | **VA time** | **142 s** |

### Future-state questions
What is the takt? Where can we use continuous flow? Where do we need supermarkets? Which single point do we schedule (the pacemaker)? How do we level the mix? Which improvements are needed (the **kaizen bursts**, starburst icons)?

### Common icons
Process box · data box · inventory triangle · push arrow (striped) · supermarket (E-shape) · kanban post · FIFO lane · truck shipment · electronic and manual information arrows · timeline · kaizen burst.

## Relationships

- **is part of**: [[Kaizen & Lean Problem-Solving]]
- **was developed / popularized by**: [[Lean Enterprise Institute (LEI)]]
- **uses**: [[Lead Time]], [[Process Cycle Efficiency (PCE)]], [[Takt Time]]
- **is related to**: [[Gemba Walk]], [[Kaizen Event (Rapid Improvement Event)]], [[Lead Time]], [[Lean Enterprise Institute (LEI)]], [[Lean in Services & Office (Lean Office)]], [[Pacemaker Process]], [[Process Cycle Efficiency (PCE)]], [[Process Mapping]], [[Project Identification (Sources of Projects)]], [[SIPOC]], [[Swimlane Map (Cross-Functional Flowchart)]], [[Systems Thinking]], [[The Eight Wastes (TIMWOODS - DOWNTIME)]], [[The Five Lean Principles]], [[Value-Added vs Non-Value-Added Activities]]
- **requires (prerequisite)**: [[Lead Time]], [[Process Mapping]], [[Takt Time]]
- **is used in**: [[Analyze Phase]], [[Define Phase]], [[Improve Phase]], [[Measure Phase]]
- **is used by**: [[Kaizen Event (Rapid Improvement Event)]], [[Lean]], [[Waste Analysis]]
- **is illustrated by**: [[Example Project 3- Reducing Emergency Department Waiting (Healthcare Lean Six Sigma)]]
