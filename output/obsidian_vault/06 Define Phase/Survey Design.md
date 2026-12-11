---
id: survey_design
type: Tool
domain: "Define Phase"
aliases: ["Questionnaire design", "Likert scale", "survey sample size"]
tags: [lssbb/Tool, domain/define, phase/define, phase/measure]
---
# Survey Design

> Designing questionnaires that yield valid, reliable customer data: clear objectives, a representative sampling frame, adequate sample size, neutral single-concept questions, appropriate scales, piloting, and checks for non-response bias.

### Steps
1. Define the objectives and the decisions the survey will inform.
2. Define the population and the **sampling frame**; choose a sampling method ([[Sampling Methods]]).
3. Determine the **sample size** (proportion estimate): n = z²·p(1−p) ÷ E². For a ±5% margin at 95% confidence with p = 0.5, n = 1.96² × 0.25 ÷ 0.05² ≈ **385** completed responses. Inflate for the expected response rate (385 ÷ 0.25 = 1,540 invitations).
4. Write the questions: simple, specific, one concept per question, neutral wording.
5. Choose the scales: Likert (5 or 7 points: strongly disagree → strongly agree), 0–10 ([[Net Promoter Score (NPS)|NPS]]), semantic differential, ranking, open-ended.
6. **Pilot** with 5–10 people; fix confusing items.
7. Administer, track the response rate, send reminders.
8. Analyze: check non-response bias (compare early vs late respondents, or respondents vs population), and treat ordinal data properly ([[Measurement Scales (NOIR)]]).

### Bad vs good questions
| Bad | Problem | Better |
|---|---|---|
| "How satisfied are you with our fast and friendly service?" | Leading, double-barrelled | "How satisfied are you with the speed of service?" + a separate question on friendliness |
| "Don't you agree the new portal is easier?" | Leading | "How easy or difficult was it to place your order on the portal?" |
| "Do you never not receive late deliveries?" | Double negative | "In the last 3 months, how many deliveries arrived late?" |

## Relationships

- **is part of**: [[Voice of the Customer]]
- **uses**: [[Sample Size Determination]], [[Sampling Methods]]
- **is related to**: [[Measurement Scales (NOIR)]], [[Net Promoter Score (NPS)]], [[Sample Size Determination]], [[The Literary Digest Poll Disaster (1936)]], [[VOC Data Collection Methods]]
- **is used in**: [[Define Phase]], [[Measure Phase]]
- **is used by**: [[VOC Data Collection Methods]]
