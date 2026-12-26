# Issue #177 (HUM-3): outside check and premise lowered to Open - independent review 2

**Outcome: `Confirmed`** for head `ee5b0f2`. M1 to M4 are resolved. There are no material findings and six non-material points. This does not mean E6 is met: the rating was not blind (item 1).

- **Reviewer:** `claude-sonnet-5-6`, independent-reviewer role, a subagent of the calling session with no separate session ID. `claude-sonnet-5-6` also wrote review 1 of this change. I am a Claude-family model, so I do not myself provide the model-diversity check.
- **Author:** `claude-fable-5-2`.
- **Date:** 2026-12-26.
- **Head / base:** `ee5b0f28a3dab1379438fa4b1e919889434cccd6` / `9ad43ce5fd36cb0ece506bf68229582d97875906`, worktree `/tmp/rv177open2`, clean after the checks. Both match the remote branch and `main`.

## Start-of-work declaration

- **Issue and plan:** #177, AC-8; live plan #143. I did not verify the scope approval.
- **Flow:** repeat independent review, limited to the corrections and what they touched.
- **In scope:** P-2026-12; the HUM-3 card and register wording; the rating, implementation and form records; memory; PR #237 title and body.
- **Type of work:** check of one changed use. No evidence review and no source-state change.
- **Content synchronization:** required, checked below.
- **Substantive-change discussion:** the maintainer's decision is recorded by the author. I cannot verify it.

## What was read

- **Bootstrap:** `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`, the role file, both skills, `independent-review.md`, `status-model.md`, and *Derived verdicts* in `hypothesis-evaluation.md`.
- **Change:** review 1; the diff `3479dc7..ee5b0f2` (RI file skipped); the rating and implementation records in full.
- **Supporting:** the form record from the rules excerpt to the end; the work record; the HUM-3 premise matrix and relevant card sections; the 2026-12-17 pre-registration and parts of its strength rating; the `strength-rater` role file; `models.yaml`.
- **Read in part:** the P-2026-12 brief (by search and the HUM-3 section) and its `SOURCES.md` row. I did not open the original paper; review 1 did, and no figure changed since.

## Primary data

PR #237 title, body, rendered HTML, state, comments, inline comments (none) and check runs, all through `gh api`. The PR is open and mergeable at `ee5b0f2`.

## Commands and results

| Command | Result |
| --- | --- |
| `python3 -m tools.repository_validator` | passed |
| `python3 -m tools.evidence_state_check` | passed |
| RI `verify` | fresh |
| `tools/hypothesis_register.py check` | built register matches `research/hypotheses/` |
| `tools/hypothesis_register.py status` | all three HUM-3 parts `Open` |
| `unittest discover` | 298 tests, OK |
| `tools/repository_gate.py ... --base 9ad43ce --head HEAD` | passed |
| `tools/rating_compare.py` on the two recorded values | 1 rated, 1 agreed, kappa undefined, as filed |
| Script `/tmp/rv8scratch.ETX3/c.py` | M2 text matches exactly; N3 rubric quote is verbatim |
| CI on `ee5b0f2` | Repository contract succeeded; Post-merge tree check skipped |

## Checks per item

### 1. M1, the E6 rating

**Is the record true to what it quotes?** Yes, with one exception (P1): rater B did not say the rating "should not be counted as blind". The tables agree, both give `Weak`, and both statements say the value does not depend on the fit judgment. I checked the record only against the statements it files. I did not open the rating inputs or session transcripts, which are outside the worktree.

**Is the limit stated plainly?** Yes, in all three places, and none presents it as a blind rating.
- The rating record has its own section and says "E6's blindness is therefore **not met**".
- The implementation record says "**not blind**".
- The PR body says "it was not blind".

**Is the implementation record's replacement bullet right?** Yes. It rightly drops "Blind" from review 1's template and adds the limit. The values, models and link are correct.

**Does it block? No. This is not a material defect, and leaving a repeat rating to the maintainer is acceptable.**
- **What is breached:** E6 requires raters who see "neither each other's value nor the matrix value". The injected answer agreed with `Weak`, so both saw the matrix value and a direction. That is a real departure.
- **What E6 asks review to check:** "that the record exists and that the matrix carries the agreed or resolved values". Both hold.
- **Effect on the result:** E1 does not count a `Cannot distinguish` row at any strength, so no verdict, certainty, triangulation flag or family count can depend on this value.
- **The value itself:** the brief records two major concerns (confounding, precision), so rubric rule 3 gives `Weak` whatever the fit. The blind rating of 2026-12-17 (second run) gave `Moderate` and `Weak`, resolved at `Weak`, before the brief had a checklist.
- **Limit of this judgment:** E6 has no waiver clause. Merging does not make the rating blind; it stays a recorded limit. The PR body already puts it before the maintainer.

The author's statement that no rater could be started without that context cannot be verified. My own session also received it, which is consistent with the statement but does not prove it.

### 2. M2

Applied exactly (checked by script).

### 3. M3

Resolved.
- The one text review (08:28:34 UTC, `ab1b263`, "Didn't find any major issues"), the two "currently unavailable" replies and the absence of inline comments match GitHub.
- The automatic run's state is worded as what was seen "In the author's session" and as no longer visible on GitHub.
- The summary comment's creation at 08:25:33 and update at 08:28:36 fit that account, but do not confirm it.

### 4. M4

Resolved. The title and body describe the change at `ee5b0f2`.
- The verdict change, no change of state, strength or rule, the 89% to 68% figure, the rating limit, the account of review 1 and the validation results are true against the tree and my runs.
- "Review 2: pending" is expected.
- The maintainer's actions and words rest on the author's account.
- Two links do not render (P3).

### 5. N1, N2, N3, N4, N7

- **N1:** both sentences are true. The brief says "ALT-3 predicts the same series" and "ALT-5 predicts it too". "A shared compatible result alone does not establish relative support" is the wording of `AGENTS.md`. The insertion blurs what "this" refers to in the next sentence (P2).
- **N2:** true.
- **N3:** true.
- **N4:** true.
- **N7:** true in the card, memory and implementation record. The work record keeps the old phrase (P4).

### 6. Nothing else changed

Confirmed. Between `3479dc7` and `ee5b0f2` the card and built register change only the N1, N2 and N7 wording. The matrices, `register.md`, `state.toml`, CHANGELOG and work record are unchanged. The other changes are the records listed above, review 1's filing and RI. The memory line changes only for N7.

## Material findings

None.

## Non-material points

- **P1.** `governance/reviews/issue-177-2026-12-26-hum3-premise-strength-rating.md`, *Limits*, first bullet.
  - Present: "Both raters say so and say the rating should not be counted as blind."
  - Replacement: "Both raters say so. Rater A says the rating should not be counted as blind under E6; rater B says it was not fully blind and leaves to the calling session whether E6 needs a repeat rating."
- **P2.** `research/hypotheses/HUM-3/card.md`, the 2026-12-26 paragraph. Then rebuild `report/appendices/mechanism-hypotheses.md`.
  - Present: "The brief records the facts behind this: the"
  - Replacement: "The brief records the facts behind the automated-review explanation: the"
- **P3.** PR #237 body. The targets of the form-record and review 1 links are wrapped in stray backticks, so neither renders as a link.
  - Replace the first link with `[…hum3-model-diversity-form.md](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/blob/ee5b0f2/governance/reviews/issue-177-2026-12-26-hum3-model-diversity-form.md).`
  - Replace the second with `[Review 1](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/blob/ee5b0f2/governance/reviews/issue-177-2026-12-26-hum3-premise-open-review-1.md)`
- **P4.** `governance/work-records/2026-12-26-issue-177-hum3-codex-form.toml`, `evidence =`.
  - Present: "are left for its next Flow C and named"
  - Replacement: "are left for its next change and named"
- **P5.** Implementation record: the E6 bullet, now about a rating that was run, sits under *What was not done, and why*. Rename the heading to "What was not done, and limits".
- **P6.** Optional, rating record, *Limits*. Add: "The blind rating of 2026-12-17 (second run) gave this pair `Moderate` and `Weak` with direction `Supports`, resolved at `Weak` by independent review ([record](issue-177-2026-12-17-hum3-strength-rating.md)); the brief had no strength checklist then."

None of these is required for this outcome. `Confirmed` covers `ee5b0f2` only, so any of P1, P2, P4, P5 or P6 applied to the tree is a change this review has not seen. P3 changes only the PR body.

## Limits

- I cannot see the project thread, the outside session or the rater sessions. The maintainer's run, decision and quoted words rest on the author's account.
- My spawn context held a copy of coordinator-session background, author not established: the text of the outside answer and two short maintainer messages. It was marked as context only, and I did not treat it as verification or approval.
- I opened only my task file in `/tmp/s177h`. I listed the directory's file names and read none of the other files.
- I did not re-rate the row or re-open the other twelve rows or their originals.
- I wrote only in `/tmp/rv8scratch.ETX3`. I did not edit, commit, push or comment.

**Outcome: `Confirmed`.**
