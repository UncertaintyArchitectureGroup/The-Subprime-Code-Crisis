---
name: preregister-hypothesis
description: Record what a hypothesis predicts and what would weaken it before new evidence is assessed - population, exposure, comparator, outcome, meaningful effect, falsifier, direct and neighbouring metrics, expected test type, rivals.
source: original for this repository; applies governance/hypothesis-evaluation.md (Test harms and remedies symmetrically)
adapted: false
---

# Pre-register a hypothesis

`governance/hypothesis-evaluation.md` already requires specifying exposure, comparator, meaningful effect and margins before evaluating results, and disclosing what was learned afterwards. This skill makes that a dated record, written before the assess stage, in the owning issue or its `governance/reviews/` record. It creates no new artifact type and no verdict.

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

## Rules
- Write it before reading new results for this hypothesis. If results were already seen, say which, and treat the record as retrospective.
- A later change is appended with its date and marked `post hoc`, with the reason; the original stays visible.
- Defining exposure by the outcome that tests it (overload from the queue, lost ownership from the recovery failure) is not allowed.
