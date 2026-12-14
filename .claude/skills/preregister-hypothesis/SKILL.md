---
name: preregister-hypothesis
description: Record what a hypothesis predicts and what would weaken it before new evidence is assessed - population, exposure, comparator, outcome, meaningful effect, falsifier, direct and neighbouring metrics, expected test type, rivals.
source: original for this repository; applies governance/hypothesis-evaluation.md (Test harms and remedies symmetrically)
adapted: false
---

# Pre-register a hypothesis

`governance/hypothesis-evaluation.md` already requires specifying exposure, comparator, meaningful effect and margins before evaluating results, and disclosing what was learned afterwards. This skill is a working aid for doing that: a dated note in the owning issue or its `governance/reviews/` record. It creates no required artifact, gate or verdict. A required pre-registration record with `post hoc` marking is E5 of #181 and becomes canonical only when that phase merges.

## Record shape
```markdown
### Pre-registration — <hypothesis ID> (<part>) — <date>, before assessing <sources or search>
- Population and setting:
- Exposure or intervention (defined independently of the outcome):
- Comparator:
- Outcome(s), unit, horizon; direct measure vs neighbouring proxy:
- Prediction (direction and meaningful size):
- Falsifier (what result weakens it; distinguish absent trigger, adaptation, disconfirmation):
- Competing explanations and what each predicts (skill competing-hypotheses):
- Expected strongest test type (hoop, smoking gun, doubly decisive, straw in the wind, none available):
- What is already known from registered sources (IDs):
```

## Practice
- Write it before reading new results for this hypothesis where you can. If results were already seen, say which, as the playbook requires for retrospective synthesis.
- Append later changes with their date and reason; keep the original visible.
- Do not define exposure by the outcome that tests it (the playbook forbids inferring overload from a queue and then using that queue as confirmation).
