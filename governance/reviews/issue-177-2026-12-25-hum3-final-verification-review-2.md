# Issue #177 (HUM-3): final verification of the intake sources, independent review 2 (check of the corrections after review 1)

- **Outcome: `Corrections required`.** Both material findings are two false sentences in the implementation record. The brief edits are correct.
- **Reviewer:** `claude-sonnet-5-6`, role independent-reviewer, clean session; no session ID is exposed to me. I am neither an opus model nor `claude-fable-5-2`. Review 1 used the same model, so this adds no model diversity.
- **Authors, as stated to me:** `claude-opus-5-5` and `claude-opus-5-6` (briefs); `claude-fable-5-2` (registration, this change and its corrections).
- **Review date:** 2026-12-25, the same as the proposed `Last verified`.
- **Reviewed head:** `319bca5` (`319bca5a354a4b266fd1a92f4888011845ea570c`). **Base:** `98fd8dc`.
- **`verification_id`:** `issue-177-2026-12-25-hum3-final-verification-review`.
- **Authority:** this report carries no user authority. I cannot see the project thread. Statements about the maintainer's decisions are the author's unverified statements.

**Round limit.** This is the second `Corrections required` on the same change. Under `governance/independent-review.md` (*Correction loop*), the author does not start a third round alone. The findings and both positions go to the maintainer. A maintainer acceptance is not `Confirmed` and permits no `Verified` transition.

## Start-of-work declaration (role-scoped reading)

- **Issue and plan:** #177 AC-6; live plan #143. I opened neither thread.
- **Role:** `independent-reviewer`.
- **Flow:** A, final step, by the separate final verification PR path.
- **Sources:** P-2026-31 to P-2026-39, P-2026-41, P-2026-42. P-2026-40 only as an unchanged check.
- **Files in scope:** the corrections `b6c99ef..319bca5` and what they touch.
- **Reviews needed:** evidence review was done at intake; integration audit is checked here as a delta; content synchronization is checked, not performed.
- **Reviewer available:** yes. **Substantive-change discussion:** not triggered.

## Read in full (first line to last)

- `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`, `evidence/SOURCES.md`.
- The role file and the skills `independent-review` and `validator-pitfalls`.
- `governance/independent-review.md`, `status-model.md`, `integration-audit.md`.
- The three review 1 reports, the implementation record and the work record.
- Batch 1 intake review 3, including N1 to N7.
- The diff `b6c99ef..319bca5` without Repository Intelligence. The three added review files I read as whole files.
- In each of the eleven briefs: front matter, first section, and everything from *Repository locations* to the end.

I did not reread the rest of the briefs. That is narrower than the general role-scoped rule; I rely on review 1, which read every brief whole. I also searched all eleven by pattern.

## What is mine and what I rely on

- **Mine:** everything changed since `b6c99ef`, the state fields, registry rows, stale-phrase search, filing history, PR attribution and repository checks.
- **From review 1 (head `b6c99ef`):** originals, versions, `claim_check`, numbers, quotes, the full search of repository uses, and the registry, index and bibliography claim text. I opened no original and ran no `claim_check`. No changed sentence depends on an original.

## Commands and results

These ran in my own clone of the worktree, at `319bca5`.

| Command | Result |
| --- | --- |
| `python3 -m tools.repository_validator` | passed |
| `python3 -m tools.evidence_state_check` | passed |
| `tools/repository_intelligence.py ... verify` | context is fresh |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 298 tests, OK |
| `tools/repository_gate.py ... --base 98fd8dc --head HEAD` | exit 1, one issue only: the eleven `Verified` transitions need `independent_review = "Confirmed"`. Expected by design. |
| `git merge-base --is-ancestor 98fd8dc HEAD` | yes. I did not fetch, so I did not check the live `main`. |

- **Verbatim check:** a script compared review 1's replacement blocks with the briefs, ignoring line wraps. All are present, and the old sentences are gone.
- **`REFERENCES.md` attribution:** `git log --first-parent` and the merge diffs show P-2026-31 to P-2026-34 added by #222 (`c0d361b`), P-2026-35 to P-2026-38 by #223 (`8b861aa`), and P-2026-39 to P-2026-42 by #225 (`98fd8dc`).
- **Filing:** each review 1 file has one commit (`ae391c2`) and no later edit. I cannot compare them with what the reviewers returned.
- The worktree `/tmp/rv177v2` stayed clean.

## Review 1 findings and their state

| Finding | State at `319bca5` |
| --- | --- |
| A M1 (P-2026-31, P-2026-34) | applied as written; true |
| A M2 (P-2026-32, P-2026-33 in two places, P-2026-34) | applied as written; true |
| A N1, optional (P-2026-32, P-2026-33) | applied as written; true |
| B M1 (P-2026-35, P-2026-36) | sentence and bullet applied as written; true |
| B O1, optional (P-2026-37, P-2026-38) | bullet applied |
| B O2 | not applied; no replacement text was given, and the record says so |
| C M1 (P-2026-39, P-2026-41, P-2026-42) | both sentences and the bullet applied as written; true |
| C N1 (same three briefs) | applied as written; #225 is correct |
| C N2 (record) | applied as written; true |

**Other changed sentences**

- The final verification bullet is in all eleven briefs and is accurate as to authorship.
- "bibliography entry added in #177 intake batch 1" and "batch 2 intake PR (#223)" are true.
- "Review 3 listed no wording observation on this brief that was left unapplied" is true for P-2026-32 and P-2026-33. The part of N5 that concerns P-2026-33 is applied.
- The N3 and N4 sentences are true. `98fd8dc` carries the old wording, and the head carries review 3's replacement.
- The P-2026-33 claim-to-source sentence is true. Outside `governance/` and `CHANGELOG.md`, the source appears in the registry, index, bibliography, its own brief and one non-use mention in the P-2026-42 brief.

**States**

- All eleven briefs and registry rows say `Verified` and 2026-12-25. Each brief's front matter and first section carry the `verification_id`, and the integration-status bullets agree.
- The P-2026-40 brief and row are unchanged against `98fd8dc`.
- `evidence/SOURCES.md`, `REFERENCES.md`, the index, `CHANGELOG.md` and the memory file are unchanged since `b6c99ef`.
- "No finding, number, quote, direction, strength mark, state or date changed" is true by the diff.

**Stale phrases:** outside the dated sections that the first sections supersede, I found no untrue state sentence in the eleven briefs.

## Findings

Both are in `governance/reviews/issue-177-2026-12-25-hum3-final-verification-implementation.md`. Neither affects a source finding, number, state or date. I mark them material because this review's brief counts a statement that the repository does not support as material.

### F1 (material): the record gives the wrong cause for the A M2 sentences

Lines 153 to 155. The bibliography sentences (A M2) were not made untrue by the proposed state or by this change. `98fd8dc` already had "to be added" in the P-2026-32, P-2026-33 and P-2026-34 briefs, although #222, part of that base, had added the entries.

Present text:
```
Every material
finding is a sentence in a brief, outside the dated section that the new first
section supersedes, that the proposed state or this change had made untrue.
```
Replacement:
```
Every material
finding is a sentence in a brief, outside the dated section that the new first
section supersedes, that was untrue at the reviewed head. The proposed state or
this change had made those of A M1, B M1 and C M1 untrue; the bibliography
sentences (A M2) had been out of date since the intake PR added the entries.
```

### F2 (material): the record counts three additions and there are two

Line 169. The paragraph names two: the bullet in the four batch 1 briefs, and the C N1 fix in the four batch 2 briefs. The next sentence (Part B O2) is something not applied. I found no third addition in the diff.

Present text:
```
Three additions go beyond the reviewers' text, each the same fix applied where
```
Replacement:
```
Two additions go beyond the reviewers' text, each the same fix applied where
```

After either edit, rebuild Repository Intelligence.

### O1 (non-material, optional): "Proposed independent reviewer" is out of date

The four batch 1 briefs still say "Proposed", although the reviews listed below it have happened. The wording predates this change.

- `evidence/primary/2026-ai-reviewer-maintenance-burden.md`, line 588.
- `evidence/primary/2026-fang-conversation-to-contribution.md`, line 616.
- `evidence/primary/2026-meta-radar-low-risk-code-review.md`, line 581.
- `evidence/primary/2026-working-with-ai-agents-code-test-review.md`, line 638.

In each, present text `- Proposed independent reviewer:`; replacement `- Independent reviewer:`.

## Limits

- This is a delta check. Its limits are those of review 1 plus the narrower brief reading above.
- The briefs name `governance/reviews/issue-177-2026-12-25-hum3-final-verification-review.md`, which does not exist at this head. The record-only commit of a confirmed head must add it.
- Publisher versions, replication packages, the press report and the later version of P-2026-40 were not opened.
- All authors and reviewers are Claude-family models. This is not the model-diversity check.
- I assign no verdict on the hypothesis. I edited, committed, pushed and commented on nothing.

## Outcome

**`Corrections required`.** On head `319bca5` I do not confirm the proposed `Verified` state, `Last verified` 2026-12-25 and `verification_id` for the eleven sources, because of F1 and F2. I found no defect in the state fields or the brief corrections. If a later head is confirmed on another date, `Last verified` must change to that date.
