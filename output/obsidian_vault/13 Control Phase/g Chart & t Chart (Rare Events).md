---
id: g_chart
type: Chart
domain: "Control Phase"
aliases: ["g chart", "t chart", "rare event chart", "time between events", "geometric chart"]
tags: [lssbb/Chart, domain/control, phase/measure, phase/control]
---
# g Chart & t Chart (Rare Events)

> Control charts for infrequent events. The g chart plots the number of opportunities (cases, days, units) between successive events (geometric distribution); the t chart plots the time between events. Long intervals are good, and a short interval signals an increased event rate.

```formula
g chart (geometric counts between events):   CL = ḡ,   UCL ≈ ḡ + 3√( ḡ(ḡ + 1) ),   LCL = 0 (approx.)
```
**Why not a c or p chart?** With rare events (infections, serious injuries, catastrophic failures), most periods have zero counts, and c or p charts become useless.

**Example:** surgeries between surgical-site infections: 58, 112, 240, 96, 31, … A run of long intervals (above the centre line) suggests improvement. A very short interval (a point near zero) warrants investigation.

The **t chart** uses times between events, often transformed (for example raised to the 1/3.6 power, to approximate normality for exponential data) and plotted on an I-MR chart.

<!-- ======================================================= ADVANCED CHARTS -->

## Relationships

- **is part of**: [[Control Charts for Attribute Data]]
- **is a type of**: [[Control Chart]]
- **uses**: [[Exponential Distribution]], [[Geometric Distribution]]
- **is related to**: [[Geometric Distribution]], [[c Chart (Count of Defects)]]
- **is used in**: [[Control Phase]], [[Measure Phase]]
