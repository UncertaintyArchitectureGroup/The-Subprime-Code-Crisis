# Issue #177 (HUM-3): matrix update after the search and intake, independent review 2 (check of the corrections after review 1)

- Reviewer model ID: `claude-sonnet-5-6`. Date: 2026-12-25.
- Author of the change and its corrections (as stated in my brief): `claude-fable-5-2`. I am not that model.
- I am the same model as blind rater A and as review 1. This is a limit.
- Reviewed head `3bc94ec` (`3bc94eca0f868ee3e5f1fcaaf789a85c4b4cf47e`), base `5253ad9`.
- This report carries no user authority. Statements about the maintainer's decisions are the author's unverified statements.

## Outcome

**Corrections required.**

Review 1's nine material findings are applied and its seven other points are handled. No row, direction, strength, count or verdict changed. One sentence in the implementation record is still not supported by its brief (F1). Review 1 supplied that sentence as replacement text, and the author applied it exactly.

This is the second `Corrections required` on this change. Under `governance/independent-review.md` (round limit, M9), the author does not start a third round alone: the finding and both positions go to the maintainer.

## Start-of-work declaration

- Active issue and plan: #177 (AC-6), live plan #143. I did not open GitHub or the project thread.
- Scope approval: the author's unverified statement.
- Role: `independent-reviewer`, with role-scoped reading.
- Flow reviewed: hypothesis assessment under `governance/hypothesis-evaluation.md`, the corrections only.
- Files in scope: `git diff e2d510a 3bc94ec` and what it touches. Source IDs: P-2025-03, P-2023-03, P-2026-10, P-2026-11, P-2026-31 to P-2026-39, P-2026-41, P-2026-42. P-2026-24, P-2026-25 and P-2026-27 were checked only for the dataset name.
- Evidence review: not required. New integration audit: not required, because the register is a non-resetting `Current use` path.
- Content synchronization: checked, nothing edited by me.
- Independent reviewer available: yes. Substantive-change discussion: only through the round limit above.

## What I read

In full:
- `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, the role file, both skills and `governance/independent-review.md`.
- The review 1 report and the implementation record.
- The HUM-3 card from the "Matrix update" heading to the end, the three matrices and `state.toml`.
- The whole filtered diff.
- `evidence/README.md` and `evidence/SOURCES.md`.

Of the evidence briefs I read the passages behind the changed sentences, as my brief directs, and not the briefs whole.

## Commands and results

Run in a fresh clone under `/tmp/rv2work` at `3bc94ec`. I did not edit `/tmp/rv177m2`.

| Command | Result |
| --- | --- |
| `python3 tools/hypothesis_register.py build` | wrote the appendix; `git status --short` clean |
| `python3 -m tools.repository_validator` | "Repository contract passed." |
| `python3 -m tools.evidence_state_check` | "Evidence-state integrity passed." |
| `repository_intelligence.py ... verify` | "Repository Intelligence context is fresh." |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 298 tests, OK |
| `repository_gate.py ... --base 5253ad9 --head HEAD` | "Repository Gate passed." |
| `python3 -I /tmp/rv2work/chk.py` | M1 to M9 replacement texts present (whitespace normalised); 11 of 11 briefs under M7 replaced; 18 matrix files at base; 9 new family labels |
| `git log --oneline -- <review 1 file>` | one commit, `e2d510a`: filed and not edited since |

No original was opened and `claim_check` (E7) was not run.

## Review 1 findings and points

| Item | State |
| --- | --- |
| M1 (three fixed-volume experiments; Maddila sentence) | Applied; the Khojah sentence is kept, with the point 4 addition. Supported by the briefs |
| M2 (Martin-Lopez, "set by design") | Applied |
| M3 (remedy summary, Tufano, Maddila) | All three replacements applied. 11.8 against 7.7 and the two Maddila sentences agree with the briefs |
| M4 (GPT, not ChatGPT) | Applied in both card places; the note is added to the rating record; the Collante brief has no "ChatGPT" |
| M5 (HUM-1 sentence) | Applied |
| M6 (register: four earlier sources) | Applied; the appendix is rebuilt |
| M7 (eleven briefs) | Applied in all eleven |
| M8 (record: unfavourable remedy results) | Applied exactly, but the sentence is still incomplete: see F1 |
| M9 (record: participants) | Applied |
| Point 1 (three dated sentences) | Applied as written; the record's account is accurate |
| Point 2 (Fang bullet) | Author's wording; "no comparison group" and "not reliable in the time-series models" are both in the brief. Account accurate |
| Point 3 (family sentence) | Applied as written |
| Point 4 (log scale) | Author's wording; the brief says "on the model's log scale". The record's stated reason is slightly off: see N1 |
| Point 5 (one AIDev label) | P-2026-32 and P-2026-35 are `aidev-agent-prs` in both matrices. DES-1 uses that label for P-2026-24, P-2026-25 and P-2026-27, whose briefs name the AIDev dataset. "Nine labels are new" holds |
| Point 6 (dated brief sentences) | Not applied; account accurate |
| Point 7 (work record placeholder) | Still `Corrections required`, to be set when the outcome is recorded; account accurate |

The record's other statements in *Corrections after independent review 1* are true. The locations of the nine findings (six, one, two) match. In the three matrix files only the family label of P-2026-32 and P-2026-35 differs.

The searches for "ChatGPT", "aidev-dataset", "Ten labels", "Four experiments" and "hypothesis-register" show no contradiction in the card's new section, the register's HUM-3 sentences or the record. The remaining "ChatGPT" mentions concern other studies, and the remaining "aidev-dataset" reports the rename. "hypothesis-register" remains only in the dated brief sentences of point 6.

## Findings

### F1 (material). The record says only one unfavourable remedy result is significant

`/tmp/rv177m2/governance/reviews/issue-177-2026-12-25-hum3-matrix-update-implementation.md`, lines 107-109.

The first Maddila trial has two significant unfavourable results:
- reviewers' page time, up 6.7% (p ≪ .001);
- time in review, up 5.5% (p = .029).

The brief defines time in review as waiting plus active review, so it is not reviewers' time. The brief says "Diffs were longer in review", and the registry row for P-2026-42 says "so was time in review (5.5%, p = .029)". The sentence therefore wrongly counts the second result among the non-significant ones. It changes no row, strength or verdict.

Present:
> the non-favourable results are non-significant differences except the rise in reviewers' time in Maddila et al.'s first trial, where the comparator is review without AI patches;

Replacement:
> the non-favourable results are non-significant differences except the rises in reviewers' page time (6.7%) and in time in review (5.5%, p = .029) in Maddila et al.'s first trial, where the comparator is review without AI patches;

### Non-material (wording; none needed for confirmation)

**N1.** Same record, lines 177-181. "because the reviewer gave no full replacement" is not right for point 4, where review 1 did give the words. The same sentence then states the real reason.

Present:
> Two are applied with the author's wording, because the reviewer gave no full replacement: point 2

Replacement:
> Two are applied with the author's wording: point 2

**N2.** Same record, lines 105-106. Since M3, the card also reports that Tufano et al. found more issues reported, so "results that are not" is too flat.

Present:
> P-2026-41 and P-2026-42 results that are not.

Replacement:
> P-2026-41 and P-2026-42 mainly results that are not.

**N3.** `/tmp/rv177m2/research/hypotheses/HUM-3/card.md`, lines 424-427. The Maddila bullet omits the significant rise in time in review. Nothing in it is false. If changed, rebuild the register.

Present:
> (6.7%, Table 4; the paper's text says 5.5%) and detect no shorter time to close

Replacement:
> (6.7%, Table 4; the paper's text says 5.5%), and time in review higher (5.5%, p = .029), and detect no shorter time to close

**N4.** Same card, lines 422-423. The Tufano brief says the count of reported issues with the ChatGPT review "includes the comments the tool supplied".

Present:
> with it (means 11.8 against 7.7).

Replacement:
> with it (means 11.8 against 7.7; the count includes the comments the tool supplied).

After any edit under `governance/`, rebuild Repository Intelligence and rerun the checks.

## What is mine and what I rely on

Mine: the corrections, what they touch, the family labels, the matrix diff, the record's new section, the filing of review 1 and the commands above.

Relied on from review 1 at `96ecb4a`: the 29 rows' directions and strengths, the rows rule, the counts, the verdicts and assessment lines, E5 and E6, the rating comparison, and the `current_use` additions. I did not repeat these.

Apart from F1, I found the corrections applied and true. With F1 fixed and nothing else material changed, I see no other obstacle to confirmation. That is not a `Confirmed` outcome for any later head.

## Limits

- Review 1, rater A and I are the same model, and the author and rater B are Claude models, so shared errors are possible. F1 is an error review 1 introduced.
- Nothing was checked against an original. Review 1 left the check of rows against originals to the final review of #177 (AC-8), and it is still open.
- Maintainer decisions (the E3 cap, the scope approval) are unverified.

## Outcome

**Corrections required** (F1). This is the second such outcome, so it goes to the maintainer under the round limit.
