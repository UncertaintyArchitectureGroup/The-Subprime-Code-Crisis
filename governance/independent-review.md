# Independent review playbook

This playbook is a mandatory procedural extension of [`AGENTS.md`](../AGENTS.md) for every completed Flow A–E and every substantive repository change. `AGENTS.md` is canonical and has precedence; resolve conflicts in its favor. Read it in full before this playbook.

## Reviewer independence

The reviewer must be a second agent or reviewer who did not produce the work. The reviewer must independently test the work and must not merely summarize or endorse the primary reviewer's notes. A different model in a clean session, with no access to the author's notes, qualifies as an independent reviewer. The same reviewer may satisfy Flow E's Independent Search Review and repository-wide Independent Review only when that review covers the complete Flow E output and all requirements below.

## Reviewer standard

- The reviewer opens the originals itself. It does not rely on the author's quotes, briefs or summaries. An original that cannot be opened stays unresolved; it is not validated.
- The reviewer recomputes numbers by script where possible, and records the script or method. Where a script is not possible, it records why and how it checked the number.
- The review record names the reviewer's model ID and session.

## Review scope and order

Review effort follows risk (#163, M4), as in rapid reviews:

- **Full check** of every load-bearing use: a claim mapped to a verdict of at
  least `Provisional support`, a headline number, a table, a caption or a
  diagram, and every matrix row or verdict that changed.
- **Sample** of about one in five other uses, chosen by the reviewer, not the
  author, and listed in the review record by location. A defect found in the
  sample extends the check to every use of that source.

Check in this order: verdicts and matrix strength first, then source fit and
numbers, then states, metadata and synchronization. A metadata finding does
not hold back a review of the substance.

## Materials to inspect

As applicable, independently inspect:

- the current `AGENTS.md` and mandatory playbooks;
- the original source or complete search results, exact version, and publication status;
- Search Strategy, Inclusion/Exclusion criteria, Candidate Register, routing, and representative rerun queries for Flow E;
- changed files and repository-wide uses;
- evidence brief and evidence-directory index;
- source identity, status transitions, `Last verified`, and `Current use`;
- claim-to-source trace and relationship classifications;
- attributed numbers, units, calculations, uncertainty, and diagrams; when the
  original's text is available, run the
  [quotes and numbers check](evidence-review.md#quotes-and-numbers-check)
  (`tools/claim_check.py`) and report its result, or `not checked` and why;
- for derived matrices, the [blind double rating](hypothesis-evaluation.md#derived-verdicts)
  record (E6): both ratings, the resolution of each disagreement, and the
  agreed or resolved values in the matrix;
- report argument fit, README/maps, protocol implications, synchronization, and completion checklists;
- human approval and decision record for substantive work.
- for SDLC hypotheses, improvement claims or controls: the complete node-outcome
  inventory, actual baseline, source coverage/omissions, substitutions, tradeoffs,
  user-value/full-cost implications and symmetric falsifiers under
  [hypothesis evaluation](hypothesis-evaluation.md);
- applicable [source hypothesis comparisons](templates.md#source-hypothesis-comparison):
  challenge omitted strong rivals, unsupported discrimination, source/prediction
  mismatches, imprecision mistaken for equivalence and dependent evidence counted
  as independent; check separate net-value/remedy claims and preserved harm/benefit;
- active-issue authorization and the master-plan/next-issue checkpoint; do not
  endorse a future merge or next-task approval as already completed.

The reviewer must actively seek omissions, misreadings, contradictory evidence, status errors, misleading synthesis, and incomplete synchronization.

For method adoption, distinguish the implemented procedure from its pending
application. Do not endorse older source cards as compared without an actual
dated comparison, or infer a source-status change from the new method alone.

## Allowed outcomes

Record exactly one:

- `Confirmed` — no material discrepancy found;
- `Corrections required` — specific defects or omissions found;
- `Unresolved disagreement` — reviewers disagree or material uncertainty remains;
- `Review unavailable` — no independent reviewer could be used.

No other outcome substitutes for these values.

## Correction loop

For `Corrections required`, identify each defect and affected artifact, return work to the applicable flow, complete corrections, rerun affected checks, and repeat independent review. The primary reviewer cannot self-confirm the correction.

**Round limit (#163, M9).** A repeat review checks the corrections and anything they touched, not the whole change again, unless the corrections were broad. After two `Corrections required` outcomes on the same change, the author does not start a third round alone: the remaining findings, the author's position and the reviewer's position go to the maintainer, who decides whether to correct, accept with a recorded limit, or stop. The maintainer's decision is recorded with the review records. A maintainer acceptance is not `Confirmed`: the review outcome stays as recorded, and it permits no `Verified` transition. The delta-only repeat review follows the practice recorded in #162.

**Model diversity (#163, M9).** The author and the reviewer are often models of the same family, and can share blind spots. Once per research cluster, before its verdicts are merged, a human or a model outside the Claude family checks a sample of the verdicts of at least `Provisional support` and their matrices. The record names who checked, the sample and the result. If no such reviewer is available, the cluster record says `Model-diversity check unavailable`, and the maintainer decides before merge whether the verdicts merge without it.

For `Unresolved disagreement`, do not guess, average conclusions, or silently choose an interpretation. Record competing interpretations and evidence and escalate to the maintainer.

For `Review unavailable`, disclose the missing review and escalate. Work must not be described as independently confirmed, complete, verified, or ready for merge. `Review unavailable` does not equal `Confirmed`.

## Required metadata

Use the [independent review record](templates.md#independent-review-record) and record the primary reviewer, independent reviewer, reviewer model ID and session, author-notes access, originals opened, numbers recomputed, flow, materials independently checked, outcome, discrepancies, corrections, human decision required, and review date.

## Relationship to verification

`Integration audit = Verified` is forbidden unless independent review is `Confirmed`, every correction is merged, and every completion gate passes. A completed or merged PR does not itself establish review or verification. For substantive governance changes, the new workflow is not canonical until merged; absence of confirmation prevents describing the refactor as complete or ready for merge.
