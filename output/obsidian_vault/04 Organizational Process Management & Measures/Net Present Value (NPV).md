---
id: npv
type: Metric
domain: "Organizational Process Management & Measures"
aliases: ["NPV", "net present value"]
tags: [lssbb/Metric, domain/business_measures, phase/define, phase/control]
bok: "ASQ CSSBB II.C.2"
---
# Net Present Value (NPV)

> The sum of all project cash flows discounted to today minus the initial investment. A positive NPV means the project creates value at the given discount rate.

```formula
NPV = Σ (t = 0..n)  CFₜ ÷ (1 + r)ᵗ          (CF₀ is negative: the investment)
Decision: NPV > 0 → accept;  compare mutually exclusive projects by NPV
```
**Strengths:** it accounts for the timing and size of cash flows and is consistent with maximizing value. **Weaknesses:** it depends on the discount rate and on forecast accuracy, so use [[Cost-Benefit Analysis|sensitivity analysis]].


> [!example] Computed worked example: NPV, IRR, ROI and payback for an improvement project

> A project costs **$120,000** now and saves **$50,000 per year** for 4 years. Discount rate = 10%.
>
> | Year | Cash flow ($) | Discount factor | PV ($) | Cumulative ($) | Cumulative PV ($) |
> | ---: | ---: | ---: | ---: | ---: | ---: |
> | 0 | −120,000 | 1.0000 | −120,000 | −120,000 | −120,000 |
> | 1 | 50,000 | 0.9091 | 45,455 | −70,000 | −74,545 |
> | 2 | 50,000 | 0.8264 | 41,322 | −20,000 | −33,223 |
> | 3 | 50,000 | 0.7513 | 37,566 | 30,000 | 4,343 |
> | 4 | 50,000 | 0.6830 | 34,151 | 80,000 | 38,493 |
>
> - **NPV** = Σ PV = **$38,493** > 0, so the project creates value.
> - **IRR** = **24.1%** (the rate that makes NPV = 0, solved numerically), above the 10% hurdle rate.
> - **Simple payback** = 120,000 ÷ 50,000 = **2.4 years**; discounted payback ≈ **2.9 years**.
> - **ROI** (undiscounted, 4 years) = (200,000 − 120,000) ÷ 120,000 = **66.7%**.
>
> ![[npv_irr_example_3.svg]]


## Relationships

- **is part of**: [[Financial Measures]]
- **uses**: [[Time Value of Money]]
- **is related to**: [[Cost-Benefit Analysis]], [[Internal Rate of Return (IRR)]], [[Pareto Priority Index (PPI)]], [[Payback Period]], [[Return on Investment (ROI)]]
- **requires (prerequisite)**: [[Time Value of Money]]
- **is used in**: [[Control Phase]], [[Define Phase]]
- **follows**: [[Time Value of Money]]
- **is a prerequisite for**: [[Internal Rate of Return (IRR)]]
- **is used by**: [[Cost-Benefit Analysis]]
