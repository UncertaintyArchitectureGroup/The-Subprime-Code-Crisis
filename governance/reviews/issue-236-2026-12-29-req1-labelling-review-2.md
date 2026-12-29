# Issue #236, REQ-1 labelled again: independent review 2

**Outcome: Corrections required** (1 material finding, 4 non-material points). All of M1 to M3 and N1 to N7 of review 1 are applied. The N2 correction left one cell of the question table wrong.

This is the second `Corrections required` on this change. Under `AGENTS.md` and `governance/independent-review.md` (round limit), the maintainer now decides how to proceed. The author does not start a third round alone.

- **Reviewer:** independent-reviewer role, model `claude-sonnet-5-6` (session ID not known to me). I am a Claude-family model.
- **Author:** `claude-opus-5-6` wrote the change, its records and the corrections. Other sessions of my model were reviewer 1, labeller A and rater A. Other sessions of the author's model were labeller B and rater B.
- **Date and time:** 2026-12-29; last `date -u`: Tue Dec 29 11:46:39 UTC 2026.
- **Head and base:** `4e4fc83e359cb2f9ada6f6c45f4add9fb5605885`, base `68ddfc749523c82157bc97482128a5e272313e46`; corrections read as `125244d..4e4fc83`. Worktree `/tmp/rv253-2`, clean at the end. Nothing edited, committed, pushed or commented. Scratch files are in `/tmp/rv253-2-scratch`.

## Start-of-work declaration

- **Role:** independent-reviewer. **Issue:** #236 step 5 (plan #143). PR #253, review round 2. **Flow:** re-labelling after a rule change.
- **Read in full:** `AGENTS.md`, the role file, the `independent-review` skill, `governance/independent-review.md`, `GLOSSARY.md`, review 1, and the labelling, rating and implementation records. I also read the Requirements node's dated section and REQ-1 method fields.
- **Read in part:**
  - `DOCTRINE.md` and `evidence/README.md`
  - the named sections of `hypothesis-evaluation.md`
  - the pre-registration record (REQ-1 and post hoc changes)
  - the labelling reports
  - the eleven briefs: that of P-2026-19 in full, the others by the sections and lines needed

## Commands and results

| Check | Result |
| --- | --- |
| `python3 -m tools.repository_validator` | Repository contract passed |
| `python3 -m tools.evidence_state_check` | Evidence-state integrity passed |
| `python3 tools/hypothesis_register.py check` | register matches `research/hypotheses/` |
| `repository_intelligence.py ... verify` | context is fresh |
| `repository_gate.py`, base `68ddfc7` | passed |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 471 tests, OK |
| `rating_compare.py` on the two rating tables | 1 rated, 1 agreed (100.0%), kappa undefined |

## Findings of review 1

| Finding | Applied at every place named | Text true | Departure stated |
| --- | --- | --- | --- |
| M1 changelog and gap map | Yes | Yes | None made |
| M2 agreement rate | Yes | Yes (reproduced) | None made |
| M3 three readings | Yes | Yes | None made |
| N1 approval wording | Yes: implementation record, work record, PR body (two places) | Yes (#236, #143, draft 4) | Yes |
| N2 question table | Yes | The added cell is right, but the line below it is now wrong (M1) | "None" |
| N3 GPT-3.5 | Yes | Yes (Table I of the original) | None made |
| N4 *Context* wider than record | Yes: card, implementation record, labelling record finding 9 | Yes | Yes |
| N5 adverse association and absence | Yes | Yes (originals) | Yes |
| N6 limit 8 | Yes | Yes (draft 4, part 1, section 1); see N1 below | Yes |
| N7 median of prior commits | Yes | Yes (brief line 224 only; §6.1 of the original) | None made |

## What I checked, by item of the task

1. **Each finding.** See the table.
2. **Added and rewritten sentences.**
   - **Approvals.** The quotation from #236 step 5 matches. Draft 4 was approved on 2026-12-27. The words "most likely fall from `Provisional support` to `Open`" are in part 1 of draft 4. #236 calls steps 3 to 6 the author's proposed order. #143 lists the REQ-1 trial in the order of 2026-12-28.
   - **P-2026-19, original.** Table I, the Holm-adjusted p of 0.205 and the OR of 0.37 [0.30, 0.45] match. The authors do not read it as evidence of reduced correctness and call it a complexity signal. The card's "associative and not causal" is supported by the brief.
   - **P-2025-16, original.** Table I (37%, 53.85%, 10%, 7.14%) and Table II match.
   - **P-2026-21, original.** §6.3 says the sample "contains no SDD tool output to measure". "median 64 vs. 116 prior commits" matches. The PDF's SHA-256 starts with the brief's prefix.
   - **Removed sections.** I looked for further readings of the exposure and for further numbers found only in those sections. The three readings stand. Median 64 and 116 is the one source fact I found.
3. **Consistency.** The card, register, CHANGELOG, work record and built appendix agree on the verdict and counts. The exceptions are M1 and N1.
4. **Filed review 1.** Its headings run through to one outcome (stated at the top and the end, both `Corrections required`). Its tables have consistent columns. I cannot compare it with the text as returned.
5. **PR title and body.** I found no untrue sentence.
6. **Commands.** See above.

**E7 (`claim_check.py`, quotes and numbers, found/not found), on `pdftotext` copies:**

| Brief | Quotes | Numbers | SHA-256 of the text |
| --- | --- | --- | --- |
| P-2026-19 | 8/0 | 61/0 | `cfaa493ab235bf0e733514dad821a2ad701a99d1b433f2e74e619dfbbc18f480` |
| P-2025-16 | 12/2 (brief lines 200 and 201, not in this PDF) | 75/0 | `40394505ca09b9df6ddbf47c3831d7a031a43dea32c68b53a9aa84ef2d05096e` |
| P-2026-21 | 22/0 | 79/0 | `2e744f2260bf415d45834b0c8557a8193ee64d2b0e1a3dd4384311dd5e5c1030` |

No finding of a brief changes in this pull request.

## Material findings

### M1. The third answer in the question table now says something the rules do not give

**Location:** `governance/reviews/issue-236-2026-12-29-req1-labelling.md`, line 93.

**Present text:**
> | All parts for a favourable result, one part for a contrary one | As in the line above | P-2026-12 in the mechanism is no longer `Consistent` |

**Evidence:**
- The line above now says that P-2024-04 "becomes mixed" and that P-2026-19 becomes `null-imprecise` or `mixed-results`.
- Under the third answer, a favourable result in a source that lacks a part does not count.
- *Mixed, pooled and two-part results* says: "A favourable result that would leave a row `Not informative` on its own does not make the row `mixed-results`."
- So P-2024-04 and P-2026-22 cannot be mixed for that reason. Their results against REQ-1 would stand alone.
- P-2026-19's `null-imprecise` rests on its favourable contrast passing the exposure test with one part, which this answer does not allow.
- The maintainer is asked to choose using this table.

**Exact replacement** (one place):
> | All parts for a favourable result, one part for a contrary one | P-2025-15, P-2023-04 and P-2026-22 turn against REQ-1 and, on the same rule, so does P-2024-04: a favourable result in a source that lacks a part would not count, so it could not make either of the last two rows mixed. What P-2026-19 becomes is not worked out | P-2026-12 in the mechanism is no longer `Consistent` |

The closing sentence under the table still holds, because these rows are `Weak`.

## Non-material points

**N1. Limit 8 qualifies a claim that is still unqualified elsewhere.** Limit 8 says that "a matrix that was not used to write the rules" holds only in part.
- `CHANGELOG.md` line 5: replace "This was the trial of the method on a matrix that was not used to write its rules." with "This was the trial of the method on a further matrix; a draft of the rules had discussed the row P-2026-19 and expected it to fall, and the labellers were not given that."
- Labelling record line 60: replace "a matrix that was not used to write them" with "a further matrix".
- Work record line 3: replace "on a matrix that was not used to write the rules:" with "on a further matrix:".

**N2. A qualification of review 1 is dropped.** In the implementation record, line 41, after "agrees with the matrix on all six" add " (its task had told it that P-2026-19 left `Supports`)".

**N3. One sentence attributes both of its parts to the matters for the maintainer.** The second part comes from section 3 of review 1. In the implementation record, line 56, replace the whole paragraph with:
> From the reviewer's matters for the maintainer, the undefined "assisted" in the falsifier is now among the smaller gaps in the labelling record. From section 3 of the review, the labelling record now also says that the reviewer reads the alternative label of P-2026-19 as labeller B does.

**N4. The filed review is missing from *What changed*.** In the implementation record, line 22, replace "and this record |" with "this record and the report of review 1 |".

## Matters for the maintainer

These are not defects of this change.
- **Round limit.** Decide whether to correct M1 (one table cell), accept it with a recorded limit, or stop. An acceptance is not `Confirmed`.
- **Third answer.** The rules do not fully settle what it would give for P-2026-19, whose adverse result is an association for one template element.
- **Matters of review 1.** They remain open; I add no other.

## Limits of this review

- I am a Claude-family model, the same model as reviewer 1, labeller A and rater A; the author's model is that of labeller B and rater B. This is not a model-diversity check.
- I opened three originals (P-2026-19 v1, P-2025-16 v1, P-2026-21 publisher PDF). I did not open the other eight.
- I did not label the rows again; this round covers the corrections and what they touched.
- The labellers' blindness cannot be verified from the records. I did not regenerate the copies, since the corrections do not touch them.
- Some long outputs were truncated by the tool, so not every line of the labelling reports was seen.
- The harness auto-loaded `CLAUDE.md` and skill texts from `/home/user/the-subprime-code-crisis`; I opened no file there.

## Independent review record

- **Primary agent or reviewer:** `claude-opus-5-6` (session of #236, hypothesis-steward).
- **Independent reviewer:** independent-reviewer role.
- **Reviewer model ID and session:** `claude-sonnet-5-6`; session ID not known to me.
- **Access to the author's notes or session:** none.
- **Flow reviewed:** re-labelling of the REQ-1 matrix after a rule change (#236 step 5), PR #253, corrections after review 1.
- **Materials independently checked:** the correction diff, the records, card, register, CHANGELOG, work record, briefs where cited, issue #236, #143, draft 4, the PR text, and the commands above.
- **Originals opened by the reviewer:** arXiv 2611.20195v1; arXiv 2507.19113v1; LIPIcs.ESEM.2026.84. Unopened: P-2023-04, P-2024-04, P-2025-15, P-2025-17, P-2025-18, P-2026-17, P-2026-20, P-2026-22.
- **Numbers recomputed:** agreement by `rating_compare.py`; table values read against the originals; E7 by `claim_check.py`.
- **Rival selection, predictions/results and diagnostic conclusions checked:** not rechecked; the corrections change none.
- **Full-check scope and sampled uses:** every changed sentence in the correction diff; no separate sample.
- **Review round:** 2.
- **verification_id confirmed:** none; no source state changes.
- **Model-diversity check:** no (Claude family throughout).
- **Outcome:** Corrections required.
- **Discrepancies found:** M1; N1 to N4.
- **Corrections completed:** none (read-only review).
- **Human decision required:** yes, under the round limit.
- **Review date:** 2026-12-29.

## Outcome

**Corrections required**
