# Issue #236, step 7: check of the merge of `main` into the five validator points (after independent review 4)

- **Reviewer:** `independent-reviewer` role, `claude-sonnet-5-6`, a **Claude-family model**, subagent session. That is a limit: the author, reviews 1 to 4 and this check are all of one family.
- **Author of the change, corrections and merge:** `claude-opus-5-6`.
- **Finished:** 2026-12-28, 20:11 UTC (last `date -u`: Mon Dec 28 20:10:53 UTC 2026, just before writing).
- **Reviewed head:** `dabea6cb5763d095d56cda5fb968cdd16626384b` (parents `5cd66f99659eaf3651fb87dc8baf0aa615c2b8c5` and `ccb7d3a10b0ade4c77a83c85f8e2a893456cc9cb`).
- **Base:** `ccb7d3a10b0ade4c77a83c85f8e2a893456cc9cb` (`main`, with #249).
- **Outcome: Confirmed.** `Confirmed` holds for `dabea6c`. No material findings, two non-material points.

## Start-of-work declaration

- **Issue and plan:** #236, step 7; live plan #143. I fetched neither.
- **Role and flow:** independent-reviewer, validator maintenance. No source flow, evidence review or integration audit. No Source ID's use changes in this pull request.
- **Scope:** `da38be1..5cd66f9`, the merge `dabea6c`, and the effect of #249 on this change.
- **Content synchronization:** required (validator behaviour and records).
- **Read in full, from the worktree:**
  - `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`.
  - The role file, the `independent-review` skill, `governance/independent-review.md`.
  - The implementation record, the work record, review 4.
- **Read in part:**
  - `governance/templates.md`: *Independent review record*.
  - `governance/memory.md`, `CHANGELOG.md`, the diff of the two modules, and parts of the #249 records.

## Commands and results

Run with `PYTHONDONTWRITEBYTECODE=1` in `/tmp/rv236val-5` at `dabea6c`.

| Command | Result |
| --- | --- |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 471 tests, OK |
| the same on an export of `ccb7d3a` | 467 tests, OK |
| `python3 -m tools.repository_validator` | "Repository contract passed." |
| `python3 -m tools.evidence_state_check` | "Evidence-state integrity passed." |
| `python3 tools/hypothesis_register.py check` | register matches `research/hypotheses/` |
| `repository_intelligence.py … verify` | fresh |
| `repository_gate.py … --base ccb7d3a… --head HEAD` | "Repository Gate passed." |

`git status --short` was empty afterwards. My scripts are in `/tmp/rv236val-5-scratch` (`merge.py`, `eq.py`, `scan.py`), with exports of the commits beside them.

## Items 1 to 5

**1. `da38be1..5cd66f9`: as described.**
- It holds only three files: the added review 4, one line of the work record (`Corrections required` to `Confirmed`) and `agent-context.json`.
- The filed report has a reviewer, author, time, head, base, declaration, commands, items, findings, limits and every field of the review record. Its outcome is `Confirmed`, the same as the work record.
- `agent-context.json` is fresh at `5cd66f9`.

**2. The merge: sound.**
- Three files changed on both sides: `CHANGELOG.md`, `governance/memory.md` and `agent-context.json`. A trial `git merge-tree` reports conflicts in the first and third.
- For `CHANGELOG.md` and `memory.md`, a line-by-line count shows no line of either parent lost and none added that neither parent has. No conflict mark is in the tree.
- **Order.** In the changelog the step 7 entry stands first, above step 4 (#249). In memory the step 7 entry heads *Decisions* and the step 4 entry heads *Evidence*. Memory keeps its five sections in 76 lines.
- Every other file equals the version of the side that changed it.
- `agent-context.json` is byte for byte what a fresh build of the merged tree gives.

**3. The pull request against `main`: unchanged by the merge.**
- `e6de200..5cd66f9` and `ccb7d3a..dabea6c` touch the same 13 files.
- For the 12 files other than the generated one, the added and removed lines are identical.

**4. #249: nothing contradicts this change.**
- **Records and changelog.** I found no sentence made false. The #249 records give the same two maintainer decisions (19:16 and 19:41 UTC) and name this change consistently. One list of merges is now incomplete (N1).
- **Matrices.** #249 changes no matrix row. "No matrix of the repository has this form" still holds: the head passes its own validator.
- **Validator of `main` on the head tree** (its `tools/` over the head's files): passed, as does the head's validator.
- **Record check, both versions, on all 651 Markdown files of the head:** same answer for each, 4 files true, no tab in a line with `Written before assessing:`.
- **Wording search, old and new first form, on 13,176 sentence units of the Markdown files that #249 touched:** no difference.
- **"No record of the repository has such a line":** no flagged line in the field paragraphs of the #249 pre-registration records. The only hits of my pattern are code quoted inside this change's own review 2, not a field of a record.

**5. Commands:** see the table.

## Material findings

None.

## Non-material points

**N1. The list of merges of `main` stops before this one.** `governance/reviews/issue-236-2026-12-28-validator-points-implementation.md`, line 3.
- **Present:** "`main` is merged into this branch, first at `5db0f8a`, which holds it, then at `148c3af` (#247) and at `e6de200` (#248)."
- **Evidence:** `dabea6c` merges `ccb7d3a` (#249). Each clause is still true; the list is incomplete. The counts "471" and "467 on `main` at `e6de200`" still hold, and `main` at `ccb7d3a` also has 467.
- **Replacement:** "`main` is merged into this branch, first at `5db0f8a`, which holds it, then at `148c3af` (#247), at `e6de200` (#248) and at `ccb7d3a` (#249)."

**N2. The implementation record does not mention review 4.** Same file, section *Independent review*, which ends at line 73 with review 3.
- **Evidence:** review 4 is filed and the work record says `Confirmed`, but `5cd66f9` added no note to this section, although review 4 suggested one. Nothing in the section is false. Review 4's two non-material points are therefore recorded only in its report.
- **Fix:** add after line 73:

  "Review 4 (2026-12-28, head `da38be1`, a new session on `claude-sonnet-5-6`, on the corrections made after review 3; [report](issue-236-2026-12-28-validator-points-review-4.md)): `Confirmed`. Its two non-material points (the number form under *What is not settled* is a little wider than the code; strikethrough with one `~` also hides a phrase) are not applied and wait for the next change of these files."

Neither point needs another round. If either is applied before the merge, the head moves past the one checked here, and no second model will have read the new lines. Both can wait.

## Limits

- I am a Claude-family model, like the author and reviewers 1 to 4. This is no model-diversity check.
- I cannot check that review 4 was filed word for word; I checked only that the filed report is complete and consistent.
- I did not open the pull request, its CI, issues #236 or #143, or the decision card. The maintainer's decisions rest on the text of the records.
- I did not review the five points or their tests again; reviews 1 to 4 did that, and the merge leaves the change the same.
- I did not check #249's briefs or sources; that is outside this task. I opened no original.
- My scan for the missed field forms and my sentence splitting for the wording search are approximations, not the validator's own parsing. The validator itself passed on the whole tree.
- The harness gave me `CLAUDE.md` and two skill texts from the checkout under `/home/user`, and one long command output of mine was saved by the harness under `/root/.claude`, which I read back. I read `/tmp/s177h` only for the task file. I did not use the background note about the maintainer's decision that came with my spawn.

## Independent review record

- **Primary agent or reviewer:** `claude-opus-5-6` (session of #236)
- **Independent reviewer:** `independent-reviewer` role
- **Reviewer model ID and session:** `claude-sonnet-5-6`, subagent session of 2026-12-28
- **Access to the author's notes or session:** None, apart from the task file
- **Flow reviewed:** validator maintenance, #236 step 7 (the filing of review 4 and the merge of `main`)
- **Materials independently checked:** as listed above
- **Originals opened by the reviewer (exact version and location; unopened originals):** none; no source use changes
- **Numbers recomputed (script or method):** 471 and 467 tests by the test runner; 651 Markdown files, 4 true files and 13,176 units by `scan.py`
- **Applicable rival selection, predictions/results and diagnostic conclusions checked:** not applicable
- **Full-check scope (load-bearing uses, changed rows and verdicts) and sampled uses by location:** the whole merge and `da38be1..5cd66f9`; no rows or verdicts changed; no sampling
- **Review round (1, 2, or maintainer decision after two):** a short check of the merge after review 4 (`Confirmed`), within the maintainer's decisions under the round limit
- **verification_id confirmed by this review, when it confirms a Verified state:** none
- **Model-diversity check for the cluster, when applicable:** not applicable; no verdict is merged
- **Outcome:** Confirmed
- **Discrepancies found:** none material; N1, N2
- **Corrections completed:** none required
- **Human decision required:** none for the outcome; the merge remains the maintainer's
- **Review date:** 2026-12-28

**Outcome: Confirmed**
