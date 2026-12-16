---
name: independent-review
description: How to run an independent review in this repository - clean session, originals opened, numbers recomputed by script, verdicts and matrix strength first, one allowed outcome, exact fixes.
source: original for this repository; applies governance/independent-review.md
adapted: false
---

# Independent review

`governance/independent-review.md` is the procedure. This is the working order.

## Before you start
- Confirm you did not write the work and have not seen the author's notes. Name your model and the author's.
- Get the approved scope (owning issue, decision record) and the exact diff (`git diff <base> <head>`).

## Order of checks (substance before metadata)
1. **Verdicts and matrices.** For each changed matrix: does each row's strength follow the rubric from the brief's checklist and the fit to this hypothesis? Are independence families really independent (shared data, versions, the author's own essays)? Does the assessment line follow (start from best design, named downgrades, levels lowered)? Does the verdict follow the rows? Any omitted contrary or null source among registered ones?
2. **Source fit and numbers.** Open each original yourself. Recompute numbers by script where possible and keep the script or command. When you have the original's text, run `python3 tools/claim_check.py <brief> --source <text>` (E7) and report its counts and SHA-256, or `not checked` and why. For derived matrices, check the E6 rating record against the matrix values. An original you cannot open stays unresolved, not validated.
3. **Argument.** Claims stronger than the certainty; a proxy treated as the outcome; a hedge in one paragraph under a categorical title.
4. **States and metadata.** Registry and brief in sync; `Current use`; work record surfaces; CHANGELOG; RI.
5. **Full check** of every load-bearing use, and a sample of about one in five other uses that you choose and list.

## Commands
`python3 -m unittest discover -s tests -p 'test_*.py'`, `python3 -m tools.repository_validator`, `python3 -m tools.evidence_state_check`, RI `verify`, Repository Gate against the base.

## Outcome
Exactly one of `Confirmed`, `Corrections required`, `Unresolved disagreement`, `Review unavailable`. Each finding: severity (material or not), file and line, the problem, an exact fix. A repeat review checks the corrections and what they touched.
