# Issue #236: four HUM-3 matrices and P-2025-16 in REQ-1 labelled again under the rules on the exposure — implementation record

Author: `claude-opus-5-6` (session of #236, `hypothesis-steward` role). Date: 2026-12-30. Built on the change of the rules (pull request #254, head `41849f8`), which has to be merged first.

## Approval

- On 2026-12-29 the maintainer approved draft 5 of the [proposal](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236#issuecomment-8185644381) on #236; the words and how they were read are in the [implementation record of the rules](issue-236-2026-12-29-exposure-rules-implementation.md). Its section 5 names what is labelled again: the premise, the mechanism and both remedy matrices of HUM-3 and P-2025-16 in REQ-1. The same answer agreed that no label can change in the occurrence matrix of HUM-3 and in the other ten rows of REQ-1.
- *After a rule change* asks for this labelling. No new approval is used, and no rule text changes.

## What changed

| File | Change |
| --- | --- |
| `research/hypotheses/HUM-3/matrix-premise.md` | P-2026-35 from `Consistent` to `Not informative` (`no-exposure`); the coherence line |
| `research/hypotheses/HUM-3/matrix-mechanism.md` | P-2026-12 from `Consistent` to `Not informative` (`no-exposure`); the coherence line |
| `research/hypotheses/HUM-3/card.md` | A dated section on this labelling, with what the new rules ask of a card: the missing element, the results set aside that go against the prediction, and the number of subgroups; one sentence in the opening paragraph and one in the section of 2026-12-28; the counts in the method fields; the last part of *Next* |
| `research/hypotheses/nodes/REQ.md` | A dated section on P-2025-16 and on what the other rows of REQ-1 lack |
| `research/hypotheses/register.md` | The history paragraph, the list of what may be stale in the system model (its first item), the counts, the text and the routes of the gap map for HUM-3, and the route of REQ-1 in the C2 gap map |
| `research/hypotheses/HUM-3/state.toml`, `research/hypotheses/REQ-1/state.toml` | `next_action` |
| `report/appendices/mechanism-hypotheses.md` | Built from the files above |
| `evidence/primary/2026-yu-habituation-at-the-gate.md`, `evidence/primary/2026-he-enterprise-2x-mandate.md` | Dated sentences with the current label of the source's row |
| `governance/reviews/` | The [labelling record](issue-236-2026-12-30-hum3-exposure-labelling.md) with its six files, the [rating record](issue-236-2026-12-30-hum3-exposure-strength-rating.md), this record and the reports of its reviews |
| `CHANGELOG.md`, `governance/memory.md`, the work record, Repository Intelligence | As every change |

**Not changed.** The two remedy matrices, the occurrence matrix and the matrix of REQ-1: no label or reason moved in them. No strength, verdict, rule, template, role file, tool or test. No finding, quotation, locator, class or mark of a brief; no source state, `Last verified` date or registry row. No pre-registration record: the lists of elements are in them since the change of the rules, and nothing in this labelling asks for a further entry.

**Source states.** The edited lines of the two briefs are in *Repository locations using the source* and in one dated note that names the current label. The register is a non-resetting `Current use` path, so the sources stay as they are, as on 2026-12-26, 2026-12-28 and 2026-12-29. The independent review of this change covers these edits.

## What a reader should know

- **No verdict changes, and HUM-3 loses two results that were consistent with it.** The sources are the same; the rules changed.
- **The mechanism of HUM-3 can today be neither supported nor weakened by the registered sources.** None of its 23 sources records the checking time available to a receiver. The card says so, and the gap map names that time as the observation to look for. The proposal had named this cost.
- **The results set aside are listed.** The card names every row without the exposure whose result goes against the prediction, so that what no longer counts against HUM-3 stays in sight.
- **P-2026-12 was `Consistent` in the mechanism for two days.** On 2026-12-28 both labellers had said that on a strict reading the row would not be informative. That reading is now the rule.

## What is not settled

The gaps in the rules that the labellers met are in the labelling record, *What was found about the method*. They go into the next proposal of rule changes, before or with the list of elements for COD-1. None of them changes a label here.

## Independent review

[Review 1](issue-236-2026-12-30-hum3-exposure-labelling-review-1.md) (2026-12-30, head `152eb28`) was done by an `independent-reviewer` session on `claude-sonnet-5-6`, which did not write this change; other sessions of that model were labeller A and rater A. Outcome: `Confirmed`, with three points that are not material. It opened the originals of ten sources, those of both changed rows and P-2025-16 among them; that of P-2026-04 was refused. Its own reading of twelve rows, given before it saw a matrix, agrees with the matrices on ten. On P-2026-04 it gave up its first reading, which had overlooked the four subgroups; labeller A does not name them either. On P-2026-38 in the premise it had read permission to use AI as the exposure and calls the label in the matrix defensible; the gap is finding 3 of the labelling record.

| Point | What was done | Difference from the reviewer's words |
| --- | --- | --- |
| N1: a source fact lost in the copies | Added as limit 8 of the labelling record | One sentence added on two more facts that the record of 2026-12-28 names |
| N2: why nothing is named for P-2026-17 and P-2026-21 | Added in the Requirements node | "seeded in the given documents" without "by the authors", because the brief does not say who placed them |
| N3: a phrase broader than what the node covers | Replaced in the changelog and in the node | None |

From its matters for the maintainer: whether smells seeded in a document are "assumptions left unresolved" (P-2026-17) is not settled by the approved list, and no label depends on it. It goes with the other gaps into the next proposal.

These corrections changed the head. The same reviewer read them in [review 2](issue-236-2026-12-30-hum3-exposure-labelling-review-2.md) (2026-12-30, head `5647c6e`, only `152eb28..5647c6e`). Outcome: `Confirmed`, without a finding. The commit after that head files the report, this paragraph and the outcome in the work record.

## Next

Step 6 of #236: the order in which the matrices of the other cards are labelled. The proposal puts COD-1 first. It has no pre-registration record file yet, so a record with its list of elements comes before its first row is labelled, and the maintainer approves the list.
