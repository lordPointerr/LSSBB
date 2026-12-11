---
id: axiomatic_design
type: Methodology
domain: "Design for Six Sigma (DFSS)"
aliases: ["Axiomatic design", "Suh", "independence axiom", "information axiom", "design matrix"]
tags: [lssbb/Methodology, domain/dfss]
---
# Axiomatic Design

> Nam Suh's design framework, which maps functional requirements (FRs) to design parameters (DPs) and process variables (PVs) across domains, and evaluates designs with two axioms: maintain the independence of FRs (an uncoupled or decoupled design matrix), and minimize the information content.

### Domains
Customer needs (CAs) → **Functional requirements (FRs)** → **Design parameters (DPs)** → **Process variables (PVs)**, decomposed top-down by "zigzagging" between the domains.

### Axiom 1: Independence
In the design equation {FR} = [A]{DP}:
- **Uncoupled design:** diagonal matrix. Each DP affects one FR. Best.
- **Decoupled design:** triangular matrix. The DPs can be adjusted in a sequence. Acceptable.
- **Coupled design:** a full matrix. Changing one DP disturbs several FRs. Avoid.

### Classic example: water faucet
FR1 = control the flow rate, FR2 = control the temperature.
- **Two-handle faucet** (hot and cold valves): each handle affects both flow and temperature, a **coupled** design. Users must iterate.
- **Single-lever mixer:** lifting controls the flow, rotating controls the temperature, an **uncoupled** design.

### Axiom 2: Information
Among designs that satisfy Axiom 1, choose the one with the highest probability of meeting the FRs (minimum information content), which links directly to process capability.

## Relationships

- **is part of**: [[Concept Design Tools]]
- **was developed / popularized by**: [[Nam P. Suh]]
- **uses**: [[Functional Requirements (FRs)]]
- **is related to**: [[Design for Six Sigma (DFSS)]], [[Functional Requirements (FRs)]], [[Quality Function Deployment (QFD) - House of Quality]], [[TRIZ (Theory of Inventive Problem Solving)]]
