---
id: pareto_chart
type: Chart
domain: "Statistics & Probability"
aliases: ["Pareto diagram", "Pareto analysis", "80/20 rule", "Pareto principle", "vital few"]
tags: [lssbb/Chart, domain/statistics, phase/define, phase/measure, phase/analyze, phase/control]
bok: "ASQ CSSBB V.D.3 · IASSC 1.2"
---
# Pareto Chart

> A bar chart of categories (defect types, causes, complaint reasons) sorted from largest to smallest, usually with a cumulative-percentage line. It separates the "vital few" categories that account for most of the problem from the "useful many".

### Building one
1. Collect categorized data over a representative period ([[Check Sheet]]).
2. Sort the categories in descending order of frequency (or cost). Put "Other" last, whatever its size.
3. Draw the bars and add the cumulative percentage line.
4. Identify the vital few (often the categories up to about 70–80% cumulative).

### Make it more powerful
- **Weight by impact:** a cost-weighted Pareto can reverse the order. Rare but expensive defects may matter more.
- **Drill down (stratified Pareto):** the top category is split again by machine or customer (a Pareto of the Pareto).
- **Before/after Paretos** on the same scale show the effect of an improvement.

**The principle:** Juran's "vital few and trivial (useful) many", named after [[Vilfredo Pareto|Vilfredo Pareto]]'s observations on the concentration of wealth. "80/20" is a rule of thumb, not a law; the split can be 60/40 or 95/5. A flat Pareto (no dominant category) suggests a common cause behind everything, or poor categories.


> [!example] Computed worked example: Pareto analysis of customer complaints: by count vs by cost

> Illustrative data: 333 complaints in one quarter, with the estimated cost to resolve each type.
>
> | Category | Count | Cost each | % of count | Cumulative % | Total cost |
> | :--- | ---: | ---: | ---: | ---: | ---: |
> | Late delivery | 142 | $35 | 42.6% | 42.6% | $4,970 |
> | Wrong item shipped | 61 | $120 | 18.3% | 61.0% | $7,320 |
> | Damaged in transit | 48 | $180 | 14.4% | 75.4% | $8,640 |
> | Billing error | 37 | $60 | 11.1% | 86.5% | $2,220 |
> | Missing parts | 22 | $90 | 6.6% | 93.1% | $1,980 |
> | Rude service | 9 | $50 | 2.7% | 95.8% | $450 |
> | Other | 14 | $40 | 4.2% | 100.0% | $560 |
>
> - **By count**, late delivery dominates (43% of complaints), and the top 3 make up 75%.
> - **By cost**, the order changes: *Damaged in transit* and *Wrong item shipped* lead, and together account for 61% of the $26,140 total.
> - **Decision:** choose the Pareto that matches the goal (customer experience vs cost) and drill down into the top bars (stratify by carrier, warehouse, product).
>
> ![[pareto_complaints_16.svg]]
> *Bars and cumulative line share one percentage axis (no dual axis). The ranking changes when complaints are weighted by cost.*


<!-- ======================================================= PROBABILITY -->

## Relationships

- **is part of**: [[Graphical Methods]]
- **is a type of**: [[Seven Basic Quality Tools]]
- **was developed / popularized by**: [[Joseph M. Juran]], [[Vilfredo Pareto]]
- **uses**: [[Check Sheet]]
- **is used in**: [[Analyze Phase]], [[Control Phase]], [[Define Phase]], [[Measure Phase]]
- **is related to**: [[Gap Analysis]], [[Juran Trilogy]], [[Project Scope]], [[Stratification]]
- **receives input from**: [[Check Sheet]]
- **is illustrated by**: [[Example Project 2- Reducing Invoice Errors (Transactional DMAIC)]], [[Florence Nightingale's Data (Crimean War, 1854–1858)]]
