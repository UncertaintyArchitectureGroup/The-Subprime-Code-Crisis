# Issue #236, HUM-3 and P-2025-16 labelled again under the rules on the exposure: independent review 2

**Outcome: Confirmed.** N1, N2 and N3 are applied, and I found no material finding and no new non-material point. Base pull request #254 still has to be merged first.

- **Reviewer:** `claude-sonnet-5-6`, `independent-reviewer` role, the same reviewer as review 1. I am a Claude-family model.
- **Author:** `claude-opus-5-6`. The rows were first written by `claude-fable-5-2`.
- **Date and time:** 2026-12-30, 13:34 UTC (the last `date -u` reading, after the commands).
- **Head:** `5647c6eb756b01a099d5bed4954657ce32e85222`. **Base of the corrections:** `152eb287cabf00ad25c17c1c3c0ddb28d3900751`.
- **Worktree:** `/tmp/rv255-2`, clean before and after. Scratch is in `/tmp/rv255-2-scratch`. I edited, committed and posted nothing in the repository.

## Scope

`git diff 152eb28..5647c6e`: the CHANGELOG, the implementation record, the labelling record, the filed review 1, `nodes/REQ.md` and the built appendix. The generated `agent-context.json` was skipped. I did not reopen the parts that review 1 confirmed, except where a correction touches them.

## Commands and results

| Command | Result |
| --- | --- |
| `python3 -m tools.repository_validator` | Passed |
| `python3 -m tools.evidence_state_check` | Passed |
| `python3 tools/hypothesis_register.py check` | The appendix matches `research/hypotheses/` |
| `repository_intelligence.py ... verify` | Fresh |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 471 tests, OK |
| `repository_gate.py ... --base 41849f86ba8022d98480b9ca7a71a1ce65dd2e51 --head HEAD` | Passed |
| `tools/labelling_copies.py` on a `git archive` of `41849f8` | The 32 brief and record copies match `copies.txt` by hash |

## 1. N1, N2 and N3

**N1: applied, true.**
- Limit 8 of the labelling record has my words.
- The P-2026-40 run time (§6.2) is in the brief's removed table row and is absent from the copy.
- The added sentence on P-2026-41 and P-2026-35 reports limit 2 of the record of 2026-12-28 correctly. That limit says "only or mostly", and P-2026-40 is the "only" case, already given. The brief table rows of both sources are removed in the copies of this labelling too.
- The added sentence is named as a difference in the implementation record.

**N2: applied, true.**
- The node's explanation matches both labellers of 2026-12-29 and the briefs: in P-2026-17 nothing is drafted and the smells are seeded; in P-2026-21 AI drafting is not measured.
- The words "by the authors" were dropped, and the record says so. That is right: the P-2026-17 brief says "seeded" and does not say who placed the smells. My wording went beyond the brief.

**N3: applied at both places, true.**
- The CHANGELOG and the node heading now have my words.
- The node covers all seven `no-exposure` rows of the matrix: P-2025-15, P-2023-04, P-2026-22, P-2024-04, P-2026-19, P-2026-17 and P-2026-21.

## 2. Added and rewritten sentences

All are true and supported. In the new account of review 1:

- The head, model and outcome are correct.
- Ten originals were opened, among them those of both changed rows and P-2025-16, and P-2026-04 was refused.
- Ten of my twelve first readings agree with the matrices.
- Labeller A does not name the four P-2026-04 subgroups. Its report says that no code rests on a subgroup result.
- The P-2026-38 account matches my report and finding 3 of the labelling record.
- The three table rows are correct.
- The note on seeded smells matches my matter 1.

Limit 8 and the changed node paragraph are covered under item 1.

## 3. The filed review 1

`governance/reviews/issue-236-2026-12-30-hum3-exposure-labelling-review-1.md` is my report, unaltered. I wrote my handed-back message again from my own context into `/tmp/rv255-2-scratch/review-1-own.md`. `cmp` finds it byte-identical to the filed file (SHA-256 `b923f01682388cb2...`).

## 4. Fit of the changed files and the appendix

Nothing else no longer fits. The appendix carries the node's new paragraph and matches its sources. The work record still reads "Review unavailable". That is expected until the outcome of this last reading is entered, as the implementation record says.

## Material findings

None.

## Non-material points

None.

## Limits

- Claude-family review, with the same model as labeller A, rater A and earlier reviews of briefs and rules. This is not a model-diversity check.
- No original was opened again. The corrections were checked against briefs, the copies, the matrix and the records.
- P-2026-04's original remains unopened.
- I could not identify which part of the P-2026-35 reviewer split the record of 2026-12-28 means. The new sentence attributes it to that record.
- The comparison in item 3 is against my own retyping of the report, not against a separately saved copy.
- GitHub items were not checked.

## Independent review record

- **Primary agent:** `claude-opus-5-6` (session of #236, `hypothesis-steward`).
- **Independent reviewer:** `independent-reviewer`.
- **Reviewer model ID and session:** `claude-sonnet-5-6`; the subagent session of review 1, continued.
- **Access to the author's notes or session:** None.
- **Flow reviewed:** corrections to the re-labelling of existing matrices after a rule change (#236).
- **Materials independently checked:** the correction diff, the three briefs concerned, rebuilt labelling copies, the REQ-1 matrix, the labeller reports and the record of 2026-12-28.
- **Originals opened:** none in this round; those of review 1 stand. P-2026-04 unopened.
- **Numbers recomputed:** none new; the corrections add no computed number.
- **Rival selection, predictions and diagnostic conclusions:** not touched by the corrections.
- **Full-check scope:** every changed line of the diff, apart from the generated RI file. **Sampled:** none.
- **Review round:** 2.
- **`verification_id` confirmed:** not applicable.
- **Model-diversity check:** unavailable.
- **Outcome:** Confirmed.
- **Discrepancies found:** none.
- **Maintainer decisions still required:** as in review 1, whether seeded smells count as element 2 of REQ-1 (no label depends on it), and the confirmation at the merge of #254.
- **Post-merge master-plan checkpoint:** Pending.
- **Proposed next issue and approval state:** step 6 of #236 (COD-1 proposed first); no approval is inferred.

**Outcome: Confirmed**
