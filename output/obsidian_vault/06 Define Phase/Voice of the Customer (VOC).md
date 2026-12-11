---
id: voice_of_customer
type: Concept
domain: "Define Phase"
aliases: ["VOC", "voice of customer", "customer requirements"]
tags: [lssbb/Concept, domain/define, phase/define]
bok: "ASQ CSSBB IV.A · IASSC 1.1"
---
# Voice of the Customer (VOC)

> The customers' stated and unstated needs, expectations and preferences, captured systematically and translated into measurable critical-to-quality requirements (CTQs) that drive project goals and designs.

### The VOC process
1. **Identify and segment customers** ([[Customer Identification]], [[Customer Segmentation]]).
2. **Collect VOC** with reactive and proactive methods ([[VOC Data Collection Methods]]).
3. **Organize** verbatim comments into themes ([[Affinity Diagram]]).
4. **Translate** each theme into a customer need, then into measurable **[[Critical to Quality (CTQ)|CTQs]]** with targets and specification limits ([[CTQ Tree]]).
5. **Prioritize** the needs ([[Kano Model]], importance ratings, [[Quality Function Deployment (QFD) - House of Quality|QFD]]).
6. **Validate** with customers ("did we hear you right?").

### VOC translation table (example: B2B invoicing)
| Customer verbatim | Key issue | Need | CTQ (measurable) | Specification |
|---|---|---|---|---|
| "Your invoices are a nightmare to reconcile." | Invoice accuracy | Invoices match our PO exactly | % invoices with ≥1 field mismatch vs PO | ≤ 0.5% |
| "We never know when it'll arrive." | Predictability | Know the delivery date at order | Promise-date accuracy (days late) | 95% within ±1 day |
| "Calling you takes forever." | Responsiveness | Quick answers | Time to answer + first-contact resolution | ≤ 60 s; FCR ≥ 85% |

### Pitfalls
- Assuming you know what customers want: talk to them and observe them.
- Listening only to complainers. Complaint data under-represents silent, defecting customers.
- Collecting verbatims but never converting them into measurable CTQs.

## Relationships

- **is part of**: [[Voice of the Customer]]
- **feeds into**: [[CTQ Tree]], [[Kano Model]], [[Quality Function Deployment (QFD) - House of Quality]]
- **uses**: [[Affinity Diagram]], [[VOC Data Collection Methods]]
- **is related to**: [[Affinity Diagram]], [[Customer (Internal & External)]], [[Customer Loyalty & Satisfaction Metrics]], [[Customer Segmentation]], [[Definitions of Quality]], [[Kano Model]], [[Net Promoter Score (NPS)]], [[Project Identification (Sources of Projects)]], [[Specification Limits (USL, LSL, Target)]], [[VOC Data Collection Methods]], [[Voice of the Business (VOB)]]
- **is used in**: [[Define Phase]]
- **contrasts with**: [[Voice of the Business (VOB)]], [[Voice of the Process (VOP)]]
- **is used by**: [[CTQ Tree]], [[Example Project 2- Reducing Invoice Errors (Transactional DMAIC)]], [[Example Project 3- Reducing Emergency Department Waiting (Healthcare Lean Six Sigma)]], [[Quality Function Deployment (QFD) - House of Quality]]
- **is a prerequisite for**: [[CTQ Tree]], [[Quality Function Deployment (QFD) - House of Quality]]
- **is illustrated by**: [[Amazon's Customer Service Andon Cord]], [[Home Depot- Six Sigma Meets Service Culture]], [[Toyota Recalls & Quality Crisis (2009–2011)]]
