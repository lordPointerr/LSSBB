---
id: irr
type: Metric
domain: "Organizational Process Management & Measures"
aliases: ["IRR", "internal rate of return"]
tags: [lssbb/Metric, domain/business_measures, phase/define, phase/control]
---
# Internal Rate of Return (IRR)

> The discount rate at which a project's NPV equals zero. A project is attractive if its IRR exceeds the organization's hurdle rate or cost of capital.

```formula
Find r* such that  Σ CFₜ ÷ (1 + r*)ᵗ = 0       Accept if r* > hurdle rate
```
- IRR is solved iteratively (spreadsheet `IRR()`, numerical root finding). See the computed example under [[Net Present Value (NPV)]].
- **Caveats:** non-conventional cash flows (sign changes) can give multiple IRRs. IRR ignores project scale (a 50% IRR on $10k may be worth less than 20% on $1M). It implicitly assumes reinvestment at the IRR. For ranking, prefer NPV.

## Relationships

- **is part of**: [[Financial Measures]]
- **is related to**: [[Net Present Value (NPV)]], [[Return on Investment (ROI)]]
- **requires (prerequisite)**: [[Net Present Value (NPV)]]
- **is used in**: [[Control Phase]], [[Define Phase]]
