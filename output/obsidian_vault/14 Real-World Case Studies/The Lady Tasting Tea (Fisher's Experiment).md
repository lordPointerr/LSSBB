---
id: case_lady_tasting_tea
type: Case Study
domain: "Real-World Case Studies"
tags: [lssbb/CaseStudy, domain/case_studies]
---
# The Lady Tasting Tea (Fisher's Experiment)

> In The Design of Experiments (1935), R. A. Fisher described testing a lady's claim that she could tell whether milk or tea had been poured first. With 8 cups (4 of each) in random order, guessing all correctly by chance has probability 1/70. The example founded randomization-based experimental design and Fisher's exact test.

### The design
- **Null hypothesis:** she cannot tell the difference and is just guessing.
- **8 cups:** 4 milk-first and 4 tea-first, presented in **random order**. She is told there are 4 of each.
- The number of ways to choose which 4 cups are milk-first is C(8,4) = **70**. Under H₀, P(all 4 correct) = 1/70 ≈ **0.014**, low enough to reject H₀ at the 5% level. Getting 3 of 4 right is much more likely by chance (17/70 ≈ 0.24 for at least 3 correct), so that would not be convincing.

**Context:** the story is usually told as a real event at Rothamsted Experimental Station involving the algae biologist Muriel Bristol. By the accounts of those present, she identified the cups correctly.

### Lessons
- State the **null hypothesis** and the decision rule **before** the experiment.
- **Randomize** to protect against bias (cup order, cup shape, sequence effects).
- Design the experiment so that chance success is improbable: the sample size and the design determine the power.

## Relationships

- **is part of**: [[Statistics & Data That Changed History]]
- **illustrates**: [[Design of Experiments (DOE)]], [[Fisher's Exact Test]], [[Null & Alternative Hypotheses]], [[Permutations & Combinations]], [[Randomization]]
- **is associated with**: [[Sir Ronald A. Fisher]]
- **is related to**: [[1935 · Fisher's The Design of Experiments]], [[Fisher's Exact Test]], [[Gosset, Guinness and the t-Test (1908)]], [[Randomization]]
