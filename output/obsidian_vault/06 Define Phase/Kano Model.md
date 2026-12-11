---
id: kano_model
type: Tool
domain: "Define Phase"
aliases: ["Kano analysis", "Kano diagram", "must-be one-dimensional attractive", "delighters"]
tags: [lssbb/Tool, domain/define, phase/define]
bok: "ASQ CSSBB IV.A.3"
---
# Kano Model

> Noriaki Kano's model classifying customer requirements by how their fulfilment affects satisfaction. Must-be (basic) needs cause dissatisfaction when absent; one-dimensional (performance) needs scale linearly; attractive needs (delighters) cause delight when present; plus indifferent and reverse attributes.

### Categories
| Category | If present | If absent | Example (hotel) |
|---|---|---|---|
| **Must-be (basic)** | Taken for granted, no extra satisfaction | Strong dissatisfaction | Clean room, working shower |
| **One-dimensional (performance)** | More is better | Less is worse | Wi-Fi speed, check-in speed |
| **Attractive (delighter)** | Delight | No dissatisfaction (not expected) | Personalized welcome, free upgrade |
| **Indifferent** | No effect | No effect | Brand of the pen on the desk |
| **Reverse** | Dissatisfaction (for some segments) | Satisfaction | Intrusive "smart" room voice assistant |

**Dynamics:** attributes decay over time, from delighter to performance to must-be. Free Wi-Fi in hotels was once a delighter and is now a must-be.

### Kano questionnaire
For each feature, ask a **functional** question ("How do you feel if the hotel has fast Wi-Fi?") and a **dysfunctional** one ("…if it does not?"). Answers: Like / Expect (must-be) / Neutral / Can live with / Dislike. Classify with the evaluation table:

| Functional ↓ / Dysfunctional → | Like | Expect | Neutral | Live with | Dislike |
|---|---|---|---|---|---|
| **Like** | Q | A | A | A | O |
| **Expect** | R | I | I | I | M |
| **Neutral** | R | I | I | I | M |
| **Live with** | R | I | I | I | M |
| **Dislike** | R | R | R | R | Q |

A = attractive, O = one-dimensional, M = must-be, I = indifferent, R = reverse, Q = questionable answer.

**Satisfaction coefficients** (Berger et al.): better = (A + O) ÷ (A + O + M + I); worse = −(O + M) ÷ (A + O + M + I).

### Implications for Six Sigma
- Must-be CTQs need very high conformance (high sigma). Failures are punished hard, and success earns no praise.
- Performance CTQs justify continuous improvement.
- Delighters differentiate, and are usually a DFSS / innovation topic.


> [!example] Computed worked example: Kano model: curves and a survey classification

> Illustrative hotel survey: 40 guests answered the functional/dysfunctional question pair for each feature, classified with the Kano evaluation table.
>
> | Feature | A | O | M | I | R | Q | Category | Better (CS+) | Worse (CS−) |
> | :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- | ---: | ---: |
> | Clean, well-maintained room | 1 | 6 | 28 | 4 | 0 | 1 | **Must-be** | 0.18 | −0.87 |
> | Fast, reliable Wi-Fi | 5 | 22 | 8 | 5 | 0 | 0 | **One-dimensional** | 0.68 | −0.75 |
> | Personalized welcome note | 21 | 3 | 1 | 14 | 1 | 0 | **Attractive** | 0.62 | −0.10 |
> | Brand of pen on the desk | 3 | 1 | 1 | 33 | 2 | 0 | **Indifferent** | 0.11 | −0.05 |
>
> **Reading the coefficients:** *Better* near 1 means delivering the feature delights. *Worse* near −1 means missing it causes dissatisfaction. Must-be features have high |Worse| and low Better; attractive features the reverse.
>
> ![[kano_figure_4.svg]]


## Relationships

- **is part of**: [[Voice of the Customer]]
- **was developed / popularized by**: [[Noriaki Kano]]
- **feeds into**: [[Critical to Quality (CTQ)]], [[Quality Function Deployment (QFD) - House of Quality]]
- **is related to**: [[Customer Loyalty & Satisfaction Metrics]], [[Definitions of Quality]], [[Voice of the Customer (VOC)]], [[Waste of Overprocessing (Extra Processing)]]
- **is used in**: [[Define Phase]]
- **receives input from**: [[Voice of the Customer (VOC)]]
- **is used by**: [[DMADV]], [[Quality Function Deployment (QFD) - House of Quality]]
