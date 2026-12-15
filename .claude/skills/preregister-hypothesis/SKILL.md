---
name: preregister-hypothesis
description: Record what a hypothesis predicts and what would weaken it before new evidence is assessed - population, exposure, comparator, outcome, meaningful effect, falsifier, direct and neighbouring metrics, expected test type, rivals.
source: original for this repository; applies governance/hypothesis-evaluation.md (Test harms and remedies symmetrically)
adapted: false
---

# Pre-register a hypothesis

`governance/hypothesis-evaluation.md` already requires specifying exposure, comparator, meaningful effect and margins before evaluating results, and disclosing what was learned afterwards. Since #181 phase 2 (E5, *Derived verdicts*), every assessed derived matrix added or changed from 2026-12-14 carries a `**Pre-registration —** record: … · date: … · post hoc: …` line whose record is a `governance/reviews/` file, or `retrospective` when the evidence was already seen. The required shape is the [template](../../../governance/templates.md#pre-registration); this skill helps fill it. The checklist below is a drafting aid, not the record's shape.

## Drafting checklist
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
