# Issue #236 (AC-5): the HUM-3 occurrence part and the alignment of the briefs - independent review 3

- **Reviewer:** `claude-sonnet-5-6`, a separate session without the author's notes.
- **Author:** `claude-fable-5-2`.
- **Earlier reviewers:** review 1 `claude-sonnet-5-6` (a session I cannot see), review 2 `claude-opus-5-6`.
- **Labellers and raters:** labeller A and rater A `claude-sonnet-5-6`; labeller B and rater B `claude-opus-5-6`.
- **Independence limit:** review 1, labeller A and rater A ran on my model. I am a Claude-family model, so this is not a model-diversity check.
- **Date:** 2026-12-27.
- **Reviewed head:** `c23c9b1234d16553042df010725559becb08a924` (tree `9a3dd43318a54037961ed08d6db5e4aa37c2a6e4`).
- **Base:** `10da35cd88f3d1e816f411f69b8d1341d0887d45` (equals the local `origin/main`).
- **Outcome: Confirmed.** No material finding. One non-material point (N1).

## Scope

Commits `27e91ee`, `0e47ec2` and `c23c9b1` (delta `d2a3e4d..c23c9b1`) and what they touched. I did not repeat reviews 1 and 2. The scripted brief checks cover all 29 briefs against the base.

## Start-of-work declaration

- Issue #236 (AC-5), master plan #143, role `independent-reviewer`.
- Flow: third, limited review of the second half of the #236 pilot. No source state changes. I did no evidence review or integration audit.
- Source IDs: P-2026-05 (the one brief changed in the delta), P-2026-12, and the 29 sources with HUM-3 rows for the scripted checks.
- My work is read-only, so it needs no synchronization assessment of its own, and it triggers no substantive-change discussion.
- I did not check the issue, the PR or anything else on GitHub.
- The worktree `/tmp/rv236occ3` stayed clean. Scratch files are in `/tmp/rv3w_14453`.

## What I read

- **In full:**
  - `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`, `CONTRIBUTING.md`
  - the role file and both skills
  - `governance/independent-review.md` and `governance/status-model.md`
  - the four named sections of `hypothesis-evaluation.md`
  - review 2, the delta, the work record and `derived_verdict.py`
- **In part:**
  - review 1: N2, N11, the resolution section and the neighbouring sections
  - the labelling record: the named sections, plus limits and single lines of the labeller reports
  - the pre-registration record: the neighbour and sibling-measure lines
  - the card's occurrence section
  - the P-2026-05 brief around the moved entry
  - the implementation record, section on changes after review 1
  - the first-half record, open question 6
  - parts of `test_relabelled_matrix.py`
- **Originals:** none opened. The delta changes no source use or figure. `claim_check.py` was not run for the same reason (`not checked`). The one brief edit moves words and changes none.

## Commands and results

| Command | Result |
| --- | --- |
| `python3 -m tools.repository_validator` | Repository contract passed |
| `python3 -m tools.evidence_state_check` | passed |
| `repository_intelligence.py ... verify` | fresh |
| `hypothesis_register.py check` | appendix matches `research/hypotheses/` |
| `hypothesis_register.py status` | HUM-3: three causal parts `Open`; "occurrence, not cause" part `Open` |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 352 tests, OK |
| `repository_gate.py ... --base 10da35c --head HEAD` | Repository Gate passed |
| `python3 /tmp/rv3w_14453/ov.py` | the M3 test |
| `python3 -I /tmp/rv3w_14453/txt.py` | replacement texts, quotations, the moved entry |
| `python3 -I /tmp/rv3w_14453/b.py` | the 29 briefs against the four matrices and the base |
| `python3 -I /tmp/rv3w_14453/w.py` | wording rules on added sentences (77) |

## My test for M3

I built an occurrence matrix with one `Supports` row, a retrospective pre-registration line, start `Moderate`, certainty `Low`, the downgrade `risk of bias`, a disconfirmation line and the separate summary table. I reused the fixtures of the test file.

| Case | `Weak` | `Moderate` | `Strong` |
| --- | --- | --- | --- |
| No override, `Provisional support` | passes | passes | passes |
| Override to `Supported within scope` | `derived-verdict-override` | `derived-verdict-override` | `derived-verdict-override` |
| Same, without the disconfirmation line | `derived-verdict-override` | `derived-verdict-override` | `derived-verdict-override` |
| Override to `Plausible — triangulated` | rejected (`occurrence-triangulated`, `evidence-matrix-triangulation`) | same | same |
| Certainty `Moderate`, start `Moderate`, no override | rejected | rejected | rejected |
| Start `High` | rejected | rejected | rejected |
| No `risk of bias`, certainty `Moderate` | rejected | rejected | rejected |

An override to `Mixed / context-dependent` passes. That label is not above `Provisional support`.

**The sentence is accurate** as the method stands in the validator. A retrospective occurrence part cannot derive more than `Provisional support`, and no override takes it higher.

**Other places.** Among the files this change touches, I found no remaining statement that an override could lift the ceiling. I searched the changelog, memory, the card and matrices, the work record and the `hum3-occurrence` records. Review 1 keeps its original N2 as a filed report, and the labelling record says N2 was withdrawn. The unchanged text of rule 8 names only the row-strength condition. That is P6, which is correctly left to the maintainer.

## M3 and P1 to P6

| Point | Applied? | Note |
| --- | --- | --- |
| M3, replacements 1 to 5 | Yes, unaltered, in the places named | New title present and old title gone. The added sentence stands directly after the E1 sentence. Changelog and IR1 bullet carry the exact text. RI is fresh. |
| P1 | As worded | It matches labeller A's alternative: "`denominator-undefined`, perhaps with `sample-change`". |
| P2 | As worded | Appendix rebuilt. The record says reviews of one kind taken alone are not a neighbour. |
| P3 | As worded, four places | |
| P4 | Applied | The words are identical apart from the list marker. It is now a paragraph after the list and before "**No protocol change.**". Nothing else in the brief changed. |
| P5 | As worded, both | |
| P6 | Not a correction | The record and memory describe it truly. `hypothesis-evaluation.md`, `tools/` and `tests/` are unchanged in the delta. Open question 6 of the first-half record does state the same gap. |

## Text the author wrote

- **(a) "Independent review 2 and what was corrected".** True to review 2's report, including its findings on M1, M2, N1 to N15 and the resolution, and the account of M3. "Restores what they said before review 1 and adds the reason" is true against the text at `02d4e11`. The round-limit statement matches the playbook. One sentence is the author's account of its own process ("The author had checked the exception against the sentence of rule 8 and not against the validator"), and I cannot verify it.
- **(b) The "Independent review 2" bullet under *Resolutions*.** All quotations of review 2 are exact. The quotation of the pre-registration record is in that record. The reworded "Limit" bullet is true.
- **(c) Memory.** The added sentences are true.
- **(d) Work record.** See below.
- **(e) Maintainer's decision.** The labelling record, work record and memory agree: the option "Fix, then one short check", chosen on 2026-12-27. None claims more than that choice. The record also quotes the option's description, and the work record's gloss matches it. The commit times fit the record's statement that the corrections were made while the decision was pending. I cannot verify the card, its time or its wording.

## Scripted checks of the briefs

- The set of 29 edited briefs equals the set of 29 sources with a row in the four matrix files (62 rows).
- 62 statements of direction, reason and strength, 0 mismatches. "On one labeller's reading" appears for P-2024-03, P-2026-17, P-2026-07, P-2026-39 and P-2026-40.
- Front matter is identical to `10da35c` in all 29.
- The only replaced or removed spans against `10da35c`:
  - `distinguish`,` became `distinguish` when added,` in 12 briefs (P-2026-31 to P-2026-42);
  - in P-2026-11, "row." became "row on that date. ..." followed by the new state.
- Everything else is insertion. No finding, quotation, number, locator, interpretation or state changed.
- Between `d2a3e4d` and the head, only the P-2026-05 brief changed under `evidence/`.

## Wording rules

- No added sentence naming HUM-3 together with "occurrence" uses a banned joining word. The hits for "because", "led to" and "raises" are in sentences that do not join the change to AI use.
- The single "supports" hit names the `Supports` direction label, not a `Consistent` row.
- The added text uses none of the banned coherence words. "Confirmed" refers to a reviewer's reading, so E8 does not apply.
- No added paragraph cites the occurrence verdict without the causal verdicts.

## Work record

Its fields are valid (validator and gate pass) and true. It is the one new work record in the diff. `independent_review = "Corrections required"` is expected until the record-only commit.

## Material findings

None.

## Non-material points

**N1. The changelog cites rule 8 for more than its text says.**
- **Location:** `CHANGELOG.md`, line 7.
- **Present text:** "and a maintainer's verdict override does not lift this (rule 8);"
- **Evidence:** rule 8 in `hypothesis-evaluation.md` ties "a verdict override does not lift this" to the `Moderate` or `Strong` row condition. The wider effect comes from the validator and from N3 of the implementation record. The labelling record (finding 4 and P6) and memory say this; the changelog does not. The wording is review 2's own, applied faithfully.
- **Fix:** replace "(rule 8);" with "(rule 8 as the validator applies it);", then rebuild RI if it changes.
- It is optional. If applied after this review, disclose it, because it is not part of the confirmed head.

## Limits

- I opened no original.
- I did not rejudge labels, strengths or the resolution of P-2026-12.
- I cannot verify the decision card, that the filed reports are verbatim, or how blind the earlier runs were.
- I did not check GitHub.
- I share a model with review 1, labeller A and rater A.

## Outcome

**Confirmed**

This applies to head `c23c9b1` and to the limited scope above. M3 is corrected and P1 to P5 are applied. It does not set any source state.
