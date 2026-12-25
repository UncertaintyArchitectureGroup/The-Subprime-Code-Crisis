# Issue #177 (HUM-3): matrix update after the search and intake, independent review 3 (check of the corrections after review 2)

- Reviewer model ID: `claude-sonnet-5-6`. Date: 2026-12-25.
- Author of the change and its corrections (as stated in my brief): `claude-fable-5-2`. I am not that model.
- Limit: I am the same model as blind rater A and as reviews 1 and 2.
- Reviewed head `d10e93d` (`d10e93da085d96a959d938cdcc4e12bc1e2d49b6`), base `5253ad9`.
- This report carries no user authority. Statements about the maintainer's decisions are the author's unverified statements.

## Outcome

**Confirmed.**

F1 and N1 to N4 of review 2 are applied and true. I found no material defect. Two non-material wording points are listed below, and neither needs a change for confirmation.

The matrix update is confirmed on head `d10e93d`. This rests on review 1's check of the rows, strengths, counts and verdicts at `96ecb4a`, review 2's check of the changes up to `3bc94ec`, and this check of everything changed since.

## Start-of-work declaration

- Active issue and plan: #177 (AC-6), live plan #143. I did not open GitHub or the project thread.
- Scope approval and maintainer decisions: the author's statements, which I cannot verify.
- Role: `independent-reviewer`, with role-scoped reading.
- Flow reviewed: hypothesis assessment under `governance/hypothesis-evaluation.md`, the corrections after review 2 only.
- Files in scope: `git diff 207cdeb d10e93d` and what it touches. Source IDs: P-2026-41 and P-2026-42. I also checked P-2026-31 and P-2026-37 passages for the record's remedy paragraph.
- Evidence review: not required. New integration audit: not required, because the register is a non-resetting `Current use` path.
- Content synchronization: checked, nothing edited.
- Independent reviewer available: yes. Substantive-change discussion: not triggered by these corrections.

## What I read

First line to last:
- `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, the role file, the skill and `governance/independent-review.md`.
- The review 1 report, the review 2 report, the implementation record and the work record.
- The HUM-3 card from the "Matrix update" heading to the end.
- The whole filtered diff `207cdeb..d10e93d`.
- `evidence/README.md`, `evidence/SOURCES.md` and `governance/hypothesis-evaluation.md`.

In part, as my brief directs: the passages of the P-2026-41 and P-2026-42 briefs behind the changed sentences, and a few passages of the P-2026-31 and P-2026-37 briefs.

Not read: the other playbooks, and `governance/memory.md` (I saw only its diff line). No mandatory item of my brief was read in part.

## Commands and results

Run in a fresh clone, `/tmp/rv3run`, checked out at `d10e93d`. I first made a plain copy of the worktree, saw that its `.git` pointed back to the original's metadata, ran only `rev-parse` and `status` there, and deleted it. `/tmp/rv177m3` still shows a clean `git status`.

| Command | Result |
| --- | --- |
| `python3 tools/hypothesis_register.py build` | wrote the appendix; `git status --short` clean |
| `python3 -m tools.repository_validator` | "Repository contract passed." |
| `python3 -m tools.evidence_state_check` | "Evidence-state integrity passed." |
| `repository_intelligence.py ... verify` | "Repository Intelligence context is fresh." |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 298 tests, OK |
| `repository_gate.py ... --base 5253ad9 --head HEAD` | "Repository Gate passed." |
| `python3 -I /tmp/rv3num/chk.py` | review 2's five replacement texts present and old texts gone (whitespace normalised); the Maddila and Tufano values occur in their briefs |
| `python3 -I /tmp/rv3num/num.py` | every decimal and percentage in the card's new section occurs in a brief of a source named in its block (blocks naming no source were skipped) |

No original was opened and `claim_check` (E7) was not run.

## The checks

**1. F1 and N1 to N4**

| Item | Place | State |
| --- | --- | --- |
| F1 (two significant rises in Maddila's first trial) | implementation record | Applied, exact replacement text |
| N1 ("because the reviewer gave no full replacement" removed) | implementation record | Applied |
| N2 ("mainly results that are not") | implementation record | Applied |
| N3 (time in review, 5.5%, p = .029) | card, appendix rebuilt | Applied |
| N4 (the count includes the tool's comments) | card, appendix rebuilt | Applied |

**2. Against the briefs**
- P-2026-42: reviewers' page time up 6.7% (Table 4; the text gives 5.5%), time in review up 5.5% with p = .029, and time to close 3.0% with p = .095 and 0.26% with p = .67. All agree with the brief and the registry row.
- P-2026-41: means of 11.8 against 7.7 issues reported, and the count includes the comments the tool supplied. Both agree with the brief.
- The card's two Maddila bullets agree. In both, "the paper's text says 5.5%" refers to page time, and the remedy bullet's second 5.5% is time in review. The brief says the text's page-time figures are the time-in-review figures of Table 4, and that the paper does not explain this.

**3. Implementation record at this head**
- *Corrections after independent review 1*: the counts hold (nine material findings: six in the card and register, one in the briefs, two in the record; seven points: three as written, two in the author's wording, two otherwise). "All nine are applied" rests on review 2.
- *Corrections after independent review 2*: the account of F1 and N1 to N4 is true.
- "No row, direction, strength, count of rows or verdict changed": `git diff 96ecb4a d10e93d` on the three matrix files shows only the family label of P-2026-32 and P-2026-35.
- The maintainer's "Fix, then one short check", "Cap both at Weak" and the merge of PR #226 are the author's statements, which I cannot verify.
- I did not check that the author ran the script named under *Checks*. My own number check above found nothing missing.

**4. Scope of the change.** `git diff 207cdeb d10e93d --stat` shows four files: the implementation record, the card, the generated appendix and Repository Intelligence.

**5. Review reports.** Each has one commit (`e2d510a` and `207cdeb`), so neither was edited after filing.

**6. Record-only commit.** It can do what is needed: file this report, set `independent_review` to `Confirmed`, remove the "Pre-review placeholder" comment on line 5 of the work record, and rebuild Repository Intelligence. I found nothing blocking that it could not fix. `HUM-3/state.toml` `next_action` still names the review of this update. That is true at this head and can be updated with AC-7.

## Findings

No material findings.

Both points below are optional wording. If either is applied, this confirmation does not cover the new head.

**N1 (non-material). The remedy paragraph of the record does not say it covers four of the six sources.**

File `governance/reviews/issue-177-2026-12-25-hum3-matrix-update-implementation.md`, lines 104-108.

The exception list is right for P-2026-41 and P-2026-42. A reader could take "the non-favourable results" to cover all six remedy rows. It would then miss the later merging of bot pull requests in P-2026-31 (hazard ratio 0.785, p < .05), which the card does report. P-2026-37's shorter elapsed times are also not mentioned. I read the sentence as limited to the sources it names, so I do not count it as false.

Present:
> P-2026-41 and P-2026-42 mainly results
>   that are not. None compares a remedy

Replacement:
> P-2026-41 and P-2026-42 mainly results
>   that are not; P-2026-31 (mixed, on elapsed time and counts) and P-2026-37 (shorter elapsed times) are in neither group. None compares a remedy

In the same sentence, present "the non-favourable results are non-significant differences"; replacement "the non-favourable results of P-2026-41 and P-2026-42 are non-significant differences".

**N2 (non-material). The list of card changes omits the three sentences dated after review 1.**

Same file, lines 47-48. The record does mention them later, under *Corrections after independent review 1*.

Present:
> two sentences of
>    the 2026-12-17 assessment that said a source was not yet a row; the *Next*

Replacement:
> two sentences of
>    the 2026-12-17 assessment that said a source was not yet a row; a date on three more sentences of that assessment (after review 1); the *Next*

## What is mine and what I rely on

Mine: the corrections after review 2, the two changed card bullets against the briefs, the implementation record read at this head, the matrix diff since `96ecb4a`, the filing history of both reports and the commands above.

Relied on from review 1 (`96ecb4a`): the 29 rows' directions and strengths, the rows rule, the counts, the verdicts and assessment lines, E5 and E6, the rating comparison and the `current_use` additions.

Relied on from review 2 (up to `3bc94ec`): that review 1's findings and points are applied as described.

## Limits

- Reviews 1 and 2, rater A and I are the same model, and the author and rater B are also Claude models. Shared errors are possible, and no one outside the Claude family has checked this change.
- Nothing was checked against an original. The record leaves the check of rows against originals to the final review of #177 (AC-8), and it is still open.
- Maintainer decisions are unverified.

## Outcome

**Confirmed** on head `d10e93d`.
