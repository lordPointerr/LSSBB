<!-- domain: team_management -->
# Team Management

<!-- ------------------------------------------------------- formation -->
::: node team_types
name: Types of Teams
type: Concept
summary: The kinds of teams used in improvement work: process improvement (project) teams, cross-functional teams, self-directed work teams, quality circles, natural work groups, kaizen event teams and virtual teams. Each suits a different purpose.
aliases: Team types, improvement teams, self-directed teams, virtual teams
part_of: topic_team_formation
related: team_roles, quality_circles, kaizen_event
bok: ASQ CSSBB III.A.1
:::
| Type | Purpose / features | Example |
|---|---|---|
| **Process improvement (DMAIC) team** | Temporary, chartered, led by a BB/GB, solves one problem | "Reduce invoice errors by 70%" |
| **Cross-functional team** | Members from several functions; for end-to-end processes | Order-to-cash team with Sales, Credit, Logistics, AR |
| **Self-directed / self-managed work team** | Permanent; manages its own daily work, scheduling, improvement | A manufacturing cell team |
| **Natural work group** | People who already work together improve their own area | Lab technicians' 5S |
| **Quality circle** | Voluntary, regular, frontline problem solving ([[quality_circles]]) | Weekly circle in assembly |
| **Kaizen event team** | 3–5 days, full-time, focused on one area ([[kaizen_event]]) | SMED event on press 4 |
| **Virtual team** | Geographically distributed, uses digital collaboration | Global supplier quality team |
| **Task force** | Urgent, temporary, high-level issue | Containment of a field failure |

**Virtual teams** need extra structure: clear charter and roles, overlapping hours, shared tools (online whiteboards, shared data), more explicit communication norms, and occasional face-to-face meetings at key points (kick-off, Analyze workshop).

::: node team_roles
name: Team Roles in an Improvement Project
type: Concept
summary: The roles in a project team (sponsor/champion, team leader, process owner, core members, subject-matter experts, facilitator, scribe/recorder, timekeeper and coach) and what each contributes.
aliases: Project team roles, facilitator, scribe, timekeeper, team leader
part_of: topic_team_formation
related: raci_matrix, belt_system, project_charter
bok: ASQ CSSBB III.A.2
:::
| Role | Responsibilities |
|---|---|
| **Sponsor / champion** | Owns the business result, approves the charter, removes barriers ([[project_sponsor]], [[champion]]) |
| **Team leader (BB/GB)** | Plans and leads the project, applies the methods, reports progress |
| **Process owner** | Knows the process; will own the improved process ([[process_owner]]) |
| **Core team members** | Do the work: map, collect data, analyze, design and implement (about 10–25% of their time) |
| **Ad hoc members / SMEs** | Join for specific tasks (IT, maintenance, Finance, legal) |
| **Facilitator** | Manages the group *process*, often the BB or a neutral person ([[facilitation]]) |
| **Scribe / recorder** | Captures ideas, decisions, action items, minutes |
| **Timekeeper** | Keeps the agenda on schedule |
| **Coach (MBB)** | Advises on method and statistics; reviews tollgates |

Clear roles reduce conflict and duplicated effort. Document them in the charter and a [[raci_matrix]].

::: node team_composition
name: Team Selection & Composition
type: Concept
summary: Choosing team members for the right mix of process knowledge, functional representation, technical skills, influence and availability, usually with 4–8 core members, and adding experts on demand.
aliases: Team selection, team size, team membership
part_of: topic_team_formation
related: team_roles, belbin_team_roles, stakeholder_analysis
bok: ASQ CSSBB III.A.1
:::
### Selection criteria
- **Process knowledge:** include people who actually do the work (operators, clerks, nurses), not only managers.
- **Cross-functional coverage:** upstream and downstream steps, and support functions.
- **Skills:** data handling, technical expertise, creativity, implementation ability.
- **Influence:** people others will listen to, which helps adoption.
- **Availability:** time released by their managers (written in the charter).
- **Diversity of perspectives and styles** ([[belbin_team_roles]]).

### Size
Typically **4–8 core members**. Larger teams lose speed and individual accountability (social loafing). Smaller teams lack perspectives. Use ad hoc experts and sub-teams instead of a big core team.

::: node ground_rules
name: Ground Rules (Team Norms)
type: Tool
summary: Explicit agreements a team makes about how it will work together (attendance, punctuality, decision making, communication, confidentiality, conflict handling) set early to prevent problems and give the facilitator a reference.
aliases: Team norms, team agreements, team charter
part_of: topic_team_formation
related: meeting_management, tuckman_stages, conflict_management
:::
**Example ground rules**
1. Start and end on time; send a delegate or apologies if absent.
2. One conversation at a time; listen to understand.
3. **Data over opinions** ("In God we trust; all others bring data", a saying often attributed to Deming).
4. Decisions by consensus where possible; the sponsor decides if there is a deadlock.
5. Challenge ideas, not people.
6. What is said in the room stays in the room; agreed outcomes are shared.
7. Phones away during working sessions.
8. Every meeting ends with action items (who/what/when) and a plus/delta.

Set the rules at kick-off (forming), revisit them when storming appears, and let the team enforce its own rules.

::: node raci_matrix
name: RACI Matrix
type: Tool
summary: A responsibility assignment chart that lists tasks or decisions against people and marks who is Responsible (does it), Accountable (owns it; exactly one), Consulted (two-way input) and Informed (one-way updates).
aliases: RACI, RASCI, responsibility assignment matrix, RAM
part_of: topic_team_formation
phase: Define, Control
related: team_roles, project_charter, process_owner_handoff
:::
| Task | Black Belt | Process owner | Sponsor | IT | Operators |
|---|---|---|---|---|---|
| Collect baseline data | A | C | I | R | R |
| Run Gage R&R | A/R | C | – | – | R |
| Approve solution | R | C | **A** | C | C |
| Update SOPs | C | **A** | I | – | R |
| Monitor control chart after handoff | I | **A** | I | – | R |

**Rules:** exactly one **A** per row; at least one **R**; avoid too many **C**s, which slow decisions. Variants add **S** (support) or use **DACI** (driver, approver, contributor, informed).

::: node belbin_team_roles
name: Belbin Team Roles
type: Concept
summary: Meredith Belbin's nine behavioural roles that effective teams need: Plant, Resource Investigator, Co-ordinator, Shaper, Monitor Evaluator, Teamworker, Implementer, Completer Finisher and Specialist.
aliases: Belbin, nine team roles
part_of: topic_team_formation
related: team_composition
:::
| Category | Role | Contribution | Allowable weakness |
|---|---|---|---|
| Thinking | **Plant** | Creative, solves difficult problems | Ignores details |
| Thinking | **Monitor Evaluator** | Strategic, discerning, judges accurately | Lacks drive to inspire |
| Thinking | **Specialist** | Provides rare knowledge | Contributes narrowly |
| Action | **Shaper** | Drives, challenges, overcomes obstacles | Can provoke |
| Action | **Implementer** | Turns ideas into practical actions | Inflexible |
| Action | **Completer Finisher** | Painstaking, finds errors, delivers on time | Worries, reluctant to delegate |
| People | **Co-ordinator** | Clarifies goals, delegates well | Can be seen as manipulative |
| People | **Teamworker** | Co-operative, diplomatic, averts friction | Indecisive in crunch situations |
| People | **Resource Investigator** | Explores opportunities, develops contacts | Loses interest after initial enthusiasm |

From Belbin's *Management Teams: Why They Succeed or Fail* (1981). People usually have 2–3 preferred roles. A DMAIC team benefits from a Plant in Improve, a Monitor Evaluator in Analyze, and a Completer Finisher in Control.

<!-- ------------------------------------------------------ facilitation -->
::: node facilitation
name: Facilitation
type: Concept
summary: Guiding a group's process (how it discusses, decides and works) without dictating its content, so the team uses everyone's knowledge, stays on task and reaches sound decisions.
aliases: Team facilitation, facilitator skills
part_of: topic_team_facilitation
uses: meeting_management, ground_rules
related: group_dynamics, team_roles
bok: ASQ CSSBB III.B
:::
### What facilitators do
- Plan the session: objective, agenda, tools, room or virtual setup.
- Manage participation: draw out quiet members, manage dominant ones, keep one conversation at a time.
- Choose structured tools: [[brainstorming]], [[nominal_group_technique]], [[multivoting]], [[affinity_diagram]].
- Keep the group on track: time, a parking lot for off-topic items, summarizing, checking for agreement.
- Intervene in dysfunctions ([[group_dynamics]]) with the least intrusive intervention first: a look → a general comment → a direct question → a private conversation.
- Stay **neutral on content** when acting as facilitator. A BB who must also contribute content should say when they are "switching hats".

### Intervention techniques
Paraphrasing · asking open questions · redirecting questions to the group · "let's hear from someone who hasn't spoken" · gatekeeping (one at a time) · using data to depersonalize disputes · a time-out.

::: node tuckman_stages
name: Tuckman's Stages of Team Development
type: Concept
summary: Bruce Tuckman's model of how teams develop: forming, storming, norming, performing, and (added later) adjourning. Each stage needs a different leadership approach.
aliases: Forming storming norming performing, Tuckman model, stages of team growth
part_of: topic_team_facilitation
developed_by: person_tuckman
related: situational_leadership, conflict_management, ground_rules
bok: ASQ CSSBB III.B.2
:::
| Stage | Team behaviour | Leader / facilitator action |
|---|---|---|
| **Forming** | Polite, uncertain, dependent on the leader; testing boundaries | Give direction: clarify purpose, charter, roles, ground rules (*telling*) |
| **Storming** | Conflict about goals, roles and approach; resistance; frustration | Coach: acknowledge conflict, refocus on data and charter, mediate (*selling*) |
| **Norming** | Agreement on norms, growing trust and cohesion | Support: encourage participation, share leadership (*participating*) |
| **Performing** | Self-directed, effective, focused on results | Delegate, remove barriers, recognize (*delegating*) |
| **Adjourning** | Task complete; closure, sometimes a sense of loss | Celebrate, capture lessons learned, transfer ownership |

Teams can regress, for example when a member joins or the scope changes. Storming is normal and productive if managed; teams that never storm may be suppressing disagreement ([[groupthink]]).

::: node motivation_techniques
name: Motivation Techniques
type: Concept
summary: Practical ways to energize improvement teams (meaningful purpose, autonomy, recognition, visible progress, growth, removal of frustrations) grounded in Maslow, Herzberg, McGregor and intrinsic-motivation research.
aliases: Motivating teams, team motivation, recognition
part_of: topic_team_facilitation
uses: maslow_hierarchy, herzberg_two_factor, mcgregor_theory_xy
related: change_management, respect_for_people
bok: ASQ CSSBB III.B.1
:::
### Techniques
- **Purpose:** connect the project to customers and colleagues ("this cuts patient waiting by 40 minutes").
- **Autonomy and participation:** let the team choose its methods and solutions (Theory Y).
- **Mastery and growth:** learning statistics and Lean is itself motivating; certify progress.
- **Visible progress:** quick wins, charts on the wall, tollgate celebrations.
- **Recognition:** specific, timely and sincere, from leaders; share success stories ([[herzberg_two_factor|motivators]]).
- **Remove demotivators:** unclear goals, no time, sponsor absence, blame ([[herzberg_two_factor|hygiene factors]]).
- **Fairness:** credit the team, not only the belt.

**Caution on extrinsic rewards:** cash rewards for project savings can encourage gaming and narrow focus (Deming's psychology, see [[system_of_profound_knowledge]]). Recognition and growth tend to sustain motivation better.

::: node maslow_hierarchy
name: Maslow's Hierarchy of Needs
type: Concept
summary: Abraham Maslow's (1943) theory that human needs form a hierarchy (physiological, safety, love/belonging, esteem, self-actualization) and that unmet lower needs dominate motivation.
aliases: Maslow, hierarchy of needs
part_of: topic_team_facilitation
related: motivation_techniques, herzberg_two_factor
:::
1. **Physiological:** pay, breaks, a workable environment.
2. **Safety:** job security, safe workplace, predictable rules.
3. **Love / belonging:** team membership, social connection.
4. **Esteem:** recognition, status, competence.
5. **Self-actualization:** growth, creativity, meaningful work.

**Implication:** if people fear that improvement projects will eliminate their jobs (a safety need), appeals to growth (self-actualization) will not work. Address job security explicitly, for example with a commitment that no one will lose their job because of an improvement.

::: node herzberg_two_factor
name: Herzberg's Two-Factor Theory
type: Concept
summary: Frederick Herzberg's (1959) motivation-hygiene theory. Hygiene factors (pay, conditions, policies, supervision) only prevent dissatisfaction; motivators (achievement, recognition, responsibility, the work itself, growth) create satisfaction and motivation.
aliases: Motivation-hygiene theory, Herzberg
part_of: topic_team_facilitation
related: maslow_hierarchy, motivation_techniques
:::
| Hygiene factors (prevent dissatisfaction) | Motivators (create satisfaction) |
|---|---|
| Salary, job security | Achievement |
| Working conditions | Recognition |
| Company policies, administration | The work itself |
| Supervision quality | Responsibility |
| Interpersonal relations | Advancement and growth |

**For Black Belts:** fixing hygiene problems (tools, time, a clear charter) removes complaints but does not motivate. Real engagement comes from giving teams responsibility and recognition for meaningful results.

::: node mcgregor_theory_xy
name: McGregor's Theory X and Theory Y
type: Concept
summary: Douglas McGregor's (1960) contrasting assumptions about people at work. Theory X holds that people dislike work and need control; Theory Y holds that people seek responsibility and can direct themselves when committed to objectives.
aliases: Theory X, Theory Y, Theory Z
part_of: topic_team_facilitation
related: motivation_techniques, respect_for_people
:::
- **Theory X managers:** close supervision, rules, carrots and sticks. These tend to create the passive behaviour they expect.
- **Theory Y managers:** delegation, participation, development. Improvement programmes such as [[kaizen]], [[quality_circles]] and LSS teams assume Theory Y.
- **Theory Z** (William Ouchi, 1981) described Japanese-style management: long-term employment, collective decisions, individual responsibility, holistic concern for employees.

::: node situational_leadership
name: Situational Leadership
type: Concept
summary: The Hersey-Blanchard model in which the leader adapts their style (directing, coaching, supporting, delegating) to the follower's or team's readiness, meaning their competence and commitment for the task.
aliases: Hersey-Blanchard, SLII, leadership styles
part_of: topic_team_facilitation
related: tuckman_stages, coaching_mentoring
:::
| Style | Task behaviour | Relationship behaviour | Fits |
|---|---|---|---|
| S1 Directing / telling | High | Low | New, unsure team (forming) |
| S2 Coaching / selling | High | High | Some skill, low confidence (storming) |
| S3 Supporting / participating | Low | High | Capable but variable commitment (norming) |
| S4 Delegating | Low | Low | Competent and committed (performing) |

A Black Belt coaching Green Belts moves from S1–S2 on their first project to S3–S4 as they become independent.

::: node meeting_management
name: Meeting Management
type: Tool
summary: Practices for productive team meetings: a clear purpose and timed agenda, defined roles, pre-work, structured tools, a parking lot, documented decisions and action items, and a quick evaluation at the end.
aliases: Effective meetings, agenda, parking lot, plus delta
part_of: topic_team_facilitation
related: facilitation, ground_rules, team_communication
:::
### Before
Define the purpose and expected outcome; send an agenda with time boxes and owners; invite only the people needed; share pre-reading and data.

### During
Assign roles (facilitator, scribe, timekeeper) · review the purpose and agenda · use a **parking lot** for off-topic items · use structured tools for idea generation and decisions · summarize decisions as they are made.

### After
Send minutes within 24 hours with **action items (who / what / when)**, decisions and parking-lot items. Run a quick **plus/delta** evaluation (what went well, what to change).

**Sample DMAIC Analyze workshop agenda:** objective and ground rules (5 min) → review the data and Pareto (15) → fishbone brainstorming (30) → multivote on likely causes (10) → plan data collection to verify the top causes (20) → actions and plus/delta (10).

::: node team_communication
name: Team Communication
type: Concept
summary: How team members exchange information and feedback effectively: active listening, clear and data-based messages, constructive feedback (for example the Situation-Behaviour-Impact model), suitable channels, and keeping stakeholders informed.
aliases: Active listening, feedback, SBI feedback
part_of: topic_team_facilitation
related: communication_plan, conflict_management, meeting_management
:::
- **Active listening:** attend, paraphrase, ask clarifying questions, and suspend judgment.
- **Feedback with SBI:** describe the **S**ituation, the specific **B**ehaviour and its **I**mpact. For example: "In yesterday's tollgate (S), you presented the regression without the residual plots (B), so the sponsor questioned the conclusions (I)."
- **Choose the channel:** rich channels (face-to-face, video) for complex or emotional topics; lean channels (email, chat) for simple information.
- **Visual communication:** charts and one-page A3 summaries beat long slide decks.
- **Escalation:** agree in advance how issues are escalated to the sponsor.

<!-- ---------------------------------------------------------- dynamics -->
::: node group_dynamics
name: Group Dynamics & Problem Behaviours
type: Concept
summary: The common dysfunctional behaviours in teams (floundering, dominant or reluctant participants, opinions treated as facts, rush to accomplishment, attribution, discounts and plops, digression, feuding) and how a facilitator intervenes.
aliases: Team problems, difficult behaviours, dominating participants, floundering
part_of: topic_team_dynamics
related: facilitation, groupthink, conflict_management, tuckman_stages
bok: ASQ CSSBB III.C
:::
Based on the ten classic problems described in Peter Scholtes' *The Team Handbook*:

| Problem | Description | Interventions |
|---|---|---|
| **Floundering** | Team unsure how to proceed, false starts | Revisit the charter and plan; clarify the next step |
| **Overbearing participants** | Use authority or expertise to dominate | Establish that all members contribute; ask experts to share their reasoning |
| **Dominating participants** | Talk too much | Structured techniques (round robin, NGT); timekeeper; private feedback |
| **Reluctant participants** | Rarely speak | Ask directly but gently; small-group tasks; written idea generation |
| **Opinions treated as facts** | Assertions accepted without evidence | Ask "how do we know?"; demand data |
| **Rush to accomplishment** | Pressure to finish leads to skipping steps | Remind the team of the method; show the cost of wrong solutions |
| **Attribution** | Explaining motives of others without evidence | Ask for observable facts |
| **Discounts and "plops"** | Ideas ignored or belittled | Acknowledge and record every contribution |
| **Digressions / wanderlust** | Discussion drifts off topic | Written agenda, parking lot |
| **Feuding members** | Personal conflict disrupts the team | Private meeting; agree behaviours; mediate; escalate if needed |

Other phenomena: **social loafing** (less effort in groups), **groupthink** ([[groupthink]]) and the **Abilene paradox**, where a group agrees to an action nobody actually wants because everyone assumes the others want it.

::: node groupthink
name: Groupthink
type: Concept
summary: Irving Janis's (1972) term for a mode of thinking in cohesive groups where the desire for harmony and unanimity overrides realistic appraisal of alternatives. It leads to poor decisions, as in the Bay of Pigs invasion and the Challenger launch decision.
aliases: Group think, Abilene paradox
part_of: topic_team_dynamics
related: group_dynamics, case_challenger_oring, case_columbia_normalization, six_thinking_hats
:::
### Janis's eight symptoms
1. Illusion of invulnerability.
2. Collective rationalization: discounting warnings.
3. Belief in the group's inherent morality.
4. Stereotyped views of outsiders.
5. Direct pressure on dissenters.
6. Self-censorship.
7. Illusion of unanimity: silence read as consent.
8. Self-appointed "mindguards" who shield the group from contrary information.

### Remedies
- The leader withholds their preference at first and invites criticism.
- Assign a **devil's advocate** (rotate the role), or use the "black hat" in [[six_thinking_hats]].
- Bring in outside experts; split into subgroups that work independently.
- Use anonymous input ([[nominal_group_technique]], [[delphi_technique]]).
- Hold a "second-chance" meeting before final decisions.
- **Base decisions on data**, and make it safe to report bad news.

### Real example
Before the 1986 Challenger launch, engineers' concerns about O-ring performance in cold weather were overridden in a teleconference under schedule pressure. The Rogers Commission criticized the flawed decision-making process. See [[case_challenger_oring]].

::: node conflict_management
name: Conflict Management (Thomas-Kilmann Modes)
type: Concept
summary: Approaches to handling disagreement, described by the Thomas-Kilmann model along assertiveness and cooperativeness: competing, collaborating, compromising, avoiding and accommodating. Each has appropriate uses.
aliases: Conflict resolution, Thomas-Kilmann, TKI
part_of: topic_team_dynamics
related: group_dynamics, tuckman_stages, team_communication
bok: ASQ CSSBB III.C
:::
| Mode | Assertive / cooperative | When appropriate | Risk if overused |
|---|---|---|---|
| **Competing** | High / low | Emergencies, safety, unpopular but necessary decisions | Resentment, no learning |
| **Collaborating** | High / high | Important issues needing integrated solutions and commitment | Takes time |
| **Compromising** | Medium / medium | Equal power, time pressure, temporary settlements | Mediocre solutions |
| **Avoiding** | Low / low | Trivial issues, cooling-off, others better placed | Issues fester |
| **Accommodating** | Low / high | Preserve relationships, you are wrong, issue matters more to others | Loss of influence |

**For improvement teams:** most technical disagreements can be settled with **data** (run the test, collect the sample). This turns a conflict of opinions into a shared investigation. Separate task conflict (which is healthy) from relationship conflict (which is harmful).

::: node team_performance_evaluation
name: Team Performance Evaluation & Recognition
type: Concept
summary: Assessing how well a team achieved its objectives and how well it worked together (milestones, results, quality of deliverables, member growth, stakeholder feedback) and recognizing contributions appropriately.
aliases: Team evaluation, team assessment, recognition
part_of: topic_team_dynamics
related: kirkpatrick_model, motivation_techniques, project_closure
:::
**Measure both:**
- **Results:** charter goal achieved? benefits validated? schedule met? control plan in place?
- **Process:** quality of meetings, participation balance, use of data, decision quality, collaboration. Use a short anonymous survey at each tollgate.

**Recognition:** celebrate at closure, present to leadership, write a newsletter story, credit everyone by name. Use the results in performance reviews, focusing on the team's results rather than ranking individuals against each other.

<!-- ------------------------------------------------------------- tools -->
::: node brainstorming
name: Brainstorming
type: Tool
summary: A group technique for generating many ideas quickly by deferring judgment, aiming for quantity, welcoming unusual ideas and building on others' ideas. It can be unstructured (free-wheeling) or structured (round-robin).
aliases: Brain storming, round robin brainstorming, reverse brainstorming
part_of: topic_team_tools
phase: Analyze, Improve
related: brainwriting, nominal_group_technique, affinity_diagram, cause_effect_diagram, solution_generation
bok: ASQ CSSBB III.B
:::
### Rules (Alex Osborn)
1. **Defer judgment:** no criticism during generation.
2. **Go for quantity.**
3. **Welcome wild ideas;** they spark practical ones.
4. **Combine and build on ideas.**

### Variants
- **Structured (round-robin):** each person contributes in turn or passes. This balances participation.
- **Unstructured:** anyone speaks when ready. It is energetic, but dominant members can take over.
- **Reverse brainstorming:** "How could we make this problem worse?", then invert the answers into solutions.
- **Silent / written** versions: [[brainwriting]] and [[nominal_group_technique|NGT]].

### Process
Clarify the question ("What could cause late deliveries?") → set a time (10–20 min) → generate and record ideas verbatim → clarify (without evaluating) → organize (an [[affinity_diagram]] or [[cause_effect_diagram|fishbone]]) → evaluate and select ([[multivoting]], criteria matrix).

**Evidence note:** research suggests that people generating ideas individually and then pooling them often produce more ideas than classic verbal brainstorming, because of production blocking and evaluation apprehension. That is why silent methods are recommended.

::: node brainwriting
name: Brainwriting (6-3-5)
type: Tool
summary: A silent, written idea-generation method. In the 6-3-5 version, 6 participants each write 3 ideas in 5 minutes, then pass the sheet on to build on others' ideas, producing up to 108 ideas in 30 minutes.
aliases: 6-3-5 method, method 635, brain writing
part_of: topic_team_tools
phase: Improve
is_a: brainstorming
:::
**Steps:** state the problem → each of 6 participants writes 3 ideas on a sheet with 6 rows (5 minutes) → pass the sheet to the next person, who adds 3 more ideas (new ones, or extensions of those above) → repeat for 6 rounds. The result is 6 × 3 × 6 = **108 ideas** in about 30 minutes.

**Advantages:** equal participation, no dominance or production blocking, good for introverts and for virtual teams (shared documents). Developed by Bernd Rohrbach (1968).

::: node nominal_group_technique
name: Nominal Group Technique (NGT)
type: Tool
summary: A structured method for generating and ranking ideas: silent individual idea generation, round-robin sharing, clarification, then independent voting or ranking. It gives equal weight to every member.
aliases: NGT, nominal group
part_of: topic_team_tools
phase: Analyze, Improve
related: multivoting, brainstorming
:::
### Steps
1. Present the question.
2. **Silent generation** (5–10 minutes): each person writes ideas.
3. **Round-robin recording:** one idea per person per round, recorded without discussion, until all ideas are listed.
4. **Clarification:** discuss meaning only (not merit); combine duplicates.
5. **Independent ranking:** each member ranks their top N items (for example 5 = most important ... 1). Sum the scores.

### Example tally
| Idea | Ana | Ben | Chen | Dee | Total |
|---|---|---|---|---|---|
| Unclear order form | 5 | 4 | 5 | 3 | **17** |
| Missing PO numbers | 3 | 5 | 2 | 5 | **15** |
| System timeouts | 4 | 1 | 3 | 4 | 12 |
| New-hire training | 2 | 3 | 4 | 1 | 10 |

The top items go to data verification in Analyze. NGT is a way of prioritizing hypotheses, not of proving them.

::: node multivoting
name: Multivoting
type: Tool
summary: A quick group prioritization method in which each member gets a number of votes (often about one-third of the number of items) to distribute across a list, narrowing a long list to the vital few.
aliases: N/3 voting, dot voting, multi-voting
part_of: topic_team_tools
phase: Analyze, Improve
related: nominal_group_technique, prioritization_matrix
:::
**Procedure:** number the items → give each member about **N/3** votes (N = number of items) → members vote, often with sticky dots, at most one vote per item in the classic version → tally → remove the low-scoring items → repeat until a manageable list remains.

**Example:** 24 possible causes on a fishbone. With 8 votes each, 6 members cast 48 votes. The 6 causes with 5+ votes move to the data-collection plan.

**Caution:** voting reflects opinion, not truth. In DMAIC, use it to **prioritize what to test**, then verify with data ([[root_cause_verification]]).

::: node delphi_technique
name: Delphi Technique
type: Tool
summary: A structured, anonymous, iterative method for reaching expert consensus. Experts answer questionnaires in rounds, see an anonymized summary of the group's responses, and revise their answers until opinions converge.
aliases: Delphi method
part_of: topic_team_tools
related: nominal_group_technique, groupthink
:::
Developed at the RAND Corporation in the 1950s for forecasting. **Steps:** select experts → round 1 questionnaire → facilitator summarizes (median, range, reasons) → round 2 with the feedback, where experts may revise → repeat (usually 2–4 rounds) until the answers are stable.

**Strengths:** avoids dominance and groupthink, and works with remote experts. **Weaknesses:** slow, depends on the facilitator's summary, and consensus is not the same as correctness. **LSS uses:** estimating occurrence and severity for an FMEA when there is no data, forecasting demand for a new process (DFSS), and setting priorities among experts in different locations.

::: node consensus_decision_making
name: Consensus Decision Making
type: Concept
summary: A decision approach in which the group works toward a solution that every member can accept and support, even if it is not everyone's first choice. It is distinct from unanimity, majority vote and authority rule.
aliases: Consensus, fist to five, decision methods
part_of: topic_team_tools
related: multivoting, nominal_group_technique, conflict_management
:::
### Decision methods compared
| Method | Speed | Commitment | Use when |
|---|---|---|---|
| Authority (leader decides) | Fast | Low–medium | Emergencies, the leader has the knowledge |
| Authority after consultation | Medium | Medium | Leader decides with input |
| Majority vote | Fast | Losers may disengage | Low-stakes choices |
| **Consensus** | Slow | High | Important decisions the team must implement |
| Unanimity | Very slow | Highest | Rarely practical |

**Testing for consensus (fist-to-five):** each member shows 0–5 fingers (0 = block, 5 = strongly support). Discuss any 0–2 until concerns are resolved or the decision rule changes.

::: node force_field_analysis
name: Force Field Analysis
type: Tool
summary: Kurt Lewin's tool for analyzing change. List and weigh the driving forces pushing toward the desired state and the restraining forces resisting it, then plan to strengthen drivers and, especially, weaken restraints.
aliases: Force-field diagram, driving and restraining forces
part_of: topic_team_tools
phase: Define, Improve
developed_by: person_lewin
related: lewin_change_model, resistance_to_change, stakeholder_analysis
:::
### Example: implementing electronic kanban in a warehouse
| Driving forces (strength 1–5) | | Restraining forces (strength 1–5) |
|---|---|---|
| Frequent stock-outs costing overtime (5) | → ← | Supervisors trust the paper system (4) |
| Management goal: −30% inventory (4) | → ← | IT resources scarce (3) |
| Operators frustrated by searching (3) | → ← | Fear of scanner errors (2) |
| **Total 12** | | **Total 9** |

**Actions:** reduce restraints. Run a pilot to show reliability (fear), involve supervisors in designing it (trust), and use a vendor-hosted solution (IT). Weakening restraints usually creates less backlash than pushing harder on drivers.

::: node six_thinking_hats
name: Six Thinking Hats
type: Tool
summary: Edward de Bono's parallel-thinking method in which a group looks at an issue through one mode at a time: White (facts), Red (feelings), Black (risks), Yellow (benefits), Green (creativity) and Blue (process control).
aliases: De Bono hats, thinking hats
part_of: topic_team_tools
phase: Improve
related: brainstorming, groupthink, solution_selection
:::
| Hat | Focus | Example question |
|---|---|---|
| White | Facts, data, information gaps | What does the data show? |
| Red | Feelings, intuition | How do we feel about this solution? |
| Black | Caution, risks, weaknesses | What could go wrong? |
| Yellow | Benefits, value, optimism | Why might this work? |
| Green | Creativity, alternatives | What other options exist? |
| Blue | Managing the thinking process | What hat next? What have we decided? |

Everyone wears the same hat at the same time, which prevents debates where one person attacks and another defends. Useful for evaluating solutions in Improve and as a structured counter to [[groupthink]] (black hat).

<!-- ---------------------------------------------------------- training -->
::: node training_needs_analysis
name: Training Needs Analysis (TNA)
type: Tool
summary: Systematically identifying the gap between the knowledge and skills people need for their roles (or for a new process) and what they currently have, at organizational, task and individual levels, so that training is targeted.
aliases: TNA, skills gap analysis, skills matrix
part_of: topic_team_training
precedes: training_plan
related: gap_analysis, adult_learning_principles
bok: ASQ CSSBB III.D
:::
### Three levels
1. **Organizational:** which capabilities does the strategy require (for example 20 Green Belts in operations)?
2. **Task / job:** which skills does the (new) process require? Derive them from SOPs, standard work and the control plan.
3. **Individual:** who has which skills now? Use a **skills matrix** (people × skills, rated 0–4).

### Skills matrix example (after a process change)
| Operator | New setup SOP | SPC chart reading | Poka-yoke checks | Gage use |
|---|---|---|---|---|
| A | 4 | 3 | 4 | 4 |
| B | 1 | 2 | 0 | 3 |
| C | 0 | 0 | 0 | 2 |

The gaps (0–2) drive the [[training_plan]]. Re-check the matrix after training, and plan backups so every critical skill has at least two qualified people.

::: node training_plan
name: Training Plan
type: Tool
summary: A plan defining who will be trained, on what, by whom, when, how (method and materials) and how effectiveness will be verified. It is used for belt development and, crucially, to deploy new standard work in the Control phase.
aliases: Training plan deployment, training schedule
part_of: topic_team_training
phase: Improve, Control
uses: kirkpatrick_model
related: training_needs_analysis, twi, control_plan, process_documentation
bok: ASQ CSSBB III.D, VIII.D.2
:::
| Audience | Content | Method | Trainer | When | Verification |
|---|---|---|---|---|---|
| Line operators (3 shifts) | New changeover SOP | TWI job instruction at the machine | Process owner + BB | Week 1 of rollout | Observed demonstration, sign-off |
| Shift leads | Reading the X̄-R chart; OCAP | Classroom + practice charts | BB | Week 1 | Quiz + correct response to simulated signals |
| New hires | All of the above | Onboarding module | Trainer | Ongoing | Skills matrix update |

**Tips:** train as close to go-live as possible ("just in time"), use the real documents, train the trainers, and keep training records, which ISO 9001 audits will check.

::: node adult_learning_principles
name: Adult Learning Principles (Andragogy)
type: Concept
summary: Malcolm Knowles' principles of how adults learn best: they need to know why, bring experience, are ready to learn what is relevant to their roles, prefer problem-centred learning and are internally motivated.
aliases: Andragogy, Knowles, adult learning
part_of: topic_team_training
related: training_plan, twi
:::
| Principle | Implication for LSS training |
|---|---|
| Need to know *why* | Start each module with the business problem it solves |
| Self-concept (self-directed) | Let participants choose their project; involve them in planning |
| Experience as a resource | Use their processes and data as examples |
| Readiness tied to roles | Teach tools just before they are needed in the project (wave training) |
| Problem-centred orientation | Case studies, simulations (paper helicopter, catapult), real projects |
| Internal motivation | Emphasize mastery, recognition and career growth |

"Learn → apply → review" waves follow these principles: classroom week, project work, coaching, next week.

::: node kirkpatrick_model
name: Kirkpatrick's Four Levels of Training Evaluation
type: Concept
summary: Donald Kirkpatrick's model for evaluating training at four levels: Reaction (did they like it?), Learning (did they learn?), Behaviour (do they apply it on the job?) and Results (did business outcomes improve?). Phillips added a fifth level, ROI.
aliases: Kirkpatrick model, four levels, training evaluation
part_of: topic_team_training
related: training_plan, team_performance_evaluation, roi
bok: ASQ CSSBB III.D
:::
| Level | Question | Measurement in an LSS programme |
|---|---|---|
| 1 Reaction | Were participants satisfied and engaged? | End-of-course survey |
| 2 Learning | Did knowledge and skills increase? | Pre/post tests, exam scores, exercises |
| 3 Behaviour | Do they use it at work? | Projects completed with correct tool use; tollgate reviews; observation |
| 4 Results | Did the organization benefit? | Validated project savings, quality and delivery improvements |
| (5 ROI, Phillips) | Was it worth the cost? | (Benefits − training cost) ÷ training cost |

Most organizations measure only Level 1. Belt certification based on completed projects with validated results measures Levels 3 and 4, and is far more meaningful.

::: node coaching_mentoring
name: Coaching & Mentoring
type: Concept
summary: Developing belts and team members through guided practice. Coaching focuses on improving performance in a specific task (often using questions, as in the GROW model); mentoring is a longer-term relationship for career and professional growth.
aliases: GROW model, coaching, mentoring
part_of: topic_team_training
related: master_black_belt, black_belt, situational_leadership
:::
### GROW coaching model (John Whitmore)
- **Goal:** what do you want to achieve in this tollgate or analysis?
- **Reality:** where are you now? What does the data show?
- **Options:** what could you do? Which tools fit?
- **Will (way forward):** what will you do next, and by when?

**Coaching tips for MBBs and BBs:** ask before telling; let the belt run the software and explain the output; review a few critical items deeply rather than everything superficially; give specific feedback ([[team_communication|SBI]]); gradually move from directing to delegating ([[situational_leadership]]).

::: node twi
name: Training Within Industry (TWI)
type: Methodology
summary: A US programme (1940–1945) that rapidly trained supervisors in three "J" skills: Job Instruction, Job Methods and Job Relations. Transferred to Japan after the war, it influenced Toyota's standard work and kaizen.
aliases: TWI, job instruction, JI, job methods, job relations
part_of: topic_team_training
related: standard_work, training_plan, kaizen
:::
| Module | Purpose | Core method |
|---|---|---|
| **Job Instruction (JI)** | Train people to do a job correctly, safely and conscientiously, quickly | 4 steps: **prepare** the worker → **present** the operation (important steps, key points, reasons) → **try out** performance → **follow up** |
| **Job Methods (JM)** | Improve methods | Break the job down; question every detail (why, what, where, when, who, how); develop a new method; apply it |
| **Job Relations (JR)** | Handle people problems fairly | Get the facts → weigh and decide → take action → check results |

JI's motto: *"If the worker hasn't learned, the instructor hasn't taught."* JI's job breakdown sheet (important steps / key points / reasons) is the direct ancestor of Lean [[work_instructions|work instructions]] and is an excellent way to deploy new standard work in the Control phase.
