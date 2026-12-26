# Issue #177 (HUM-3): record of the model-diversity check - independent review 2

- **Reviewer:** `claude-sonnet-5-6`, role `independent-reviewer`, clean session. I did not write the change and saw no author notes. `claude-sonnet-5-6` also wrote review 1 of this change. I am a Claude-family model, so I do not myself provide the model-diversity check.
- **Author:** `claude-fable-5-2`.
- **Date:** 2026-12-26.
- **Reviewed head:** `6e980cd6f9b948fcb8f7a2517c5e0151f0806b6d` (also the live head of PR #235).
- **Base:** `617ac44a6c57cc14024c54a50c5e14a4b12c6872` (`origin/main`).
- **Worktree:** `/tmp/rv177md2`. It stayed clean; I edited, committed, pushed and commented nothing.

## Start-of-work declaration

- **Issue and plan:** #177 (HUM-3), AC-8; live plan #143.
- **Flow:** repeat independent review of a record-and-status change for the model-diversity check (#163, M9).
- **Scope:** `a05350a..6e980cd` and what it touches. P-2026-12 is named in the sample; its use and status do not change.
- **Audits:** no evidence review or integration audit is required, since no source, matrix row or verdict changes. Content synchronization was checked.
- **Reviewer available:** yes. **Substantive-change discussion:** not triggered by this review.

## What was read

- **In full:** `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`, `evidence/SOURCES.md`, the P-2026-12 brief, the role file, the independent-review skill, `governance/independent-review.md`, `governance/status-model.md`, `governance/memory.md`, review 1 and the check record.
- **In part:** the diff (without `agent-context.json`), the changed card lines, `state.toml`, the work record and the issue #177 body with its last three comments.
- **Not read:** `governance/hypothesis-evaluation.md`, the #143 body and the rest of the card. I did not re-derive the verdict.

## Primary data fetched

- PR #235: comments, reviews, inline comments, reactions, body and head.
- Codex comments, reviews and inline comments on #178, #207, #211, #217-#223 and #225-#234.

## Commands and results

| Command | Result |
| --- | --- |
| `python3 -m tools.repository_validator` | passed |
| `python3 -m tools.evidence_state_check` | passed |
| `python3 tools/repository_intelligence.py --config governance/repository-intelligence-config.json verify` | fresh |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 298 tests, OK |
| `python3 tools/repository_gate.py --policy-root . --candidate-root . --repo . --base 617ac44 --head HEAD` | passed |
| `python3 tools/hypothesis_register.py check` | the register matches `research/hypotheses/` (used instead of `build`, which writes) |
| `git diff --check 617ac44..HEAD` | clean |
| Whitespace-normalized match of review 1's replacement blocks against the files (inline script) | the new texts are present and the old ones absent; `state.toml` was checked in the diff |

`claim_check.py`: not checked, because no source use changed and I opened no original.

## What was checked per item

### 1. Findings 1 to 5

| Finding | Result |
| --- | --- |
| 1, first Codex run | Applied with the exact text, plus one sentence; see below. |
| 2, "every reviewer" | Applied in the record with the exact text. The other named place, the PR #235 body, is not yet changed (open item A). |
| 3, timing | Applied. PR #207 merged as `8fee793` on 2026-12-17 with the premise at `Provisional support`; `cluster = ""` in `state.toml`. |
| 4, memory line | Applied. |
| 5, "What remains" | Applied in the card, `state.toml` and the generated register. |

- **The added sentence (finding 1).** It is worded acceptably as a session observation. It opens with "During the author's session" and ends with "this was observed in the session and is no longer visible on GitHub". A reader cannot take it for something GitHub shows. I cannot verify it: the only reaction now visible is dated 07:43:02 UTC, and the summary comment shows only the manual run. The data does not contradict it. The stated time, 07:39:56, falls after the PR opened (07:38:26) and before the manual request (07:40:09).
- **Text touched by finding 2.** Its claim about earlier pull requests holds. The inline findings on HUM-3 pull requests that I checked are one on #207 and one on #227, both about review procedure. The automatic runs on #228-#234 failed on usage limits and posted no findings.

### 2. Non-material points 1 to 3

All three are applied, and each sentence agrees with the primary data.
- **Manual request.** The record's wording matches the comment of 07:40:09 UTC.
- **"Found no 'major issues'".** It matches the bot's answer in the record, card and CHANGELOG. "Did not say that it agrees with the verdict" is also true.
- **Reviewed diff.** `git diff 617ac44..8fd8d62` holds exactly the record, the work record and Repository Intelligence output.

### 3. Nothing else changed

Apart from the corrections, the delta adds the filed review 1 and regenerates Repository Intelligence. No matrix, evidence, protocol, verdict, direction or strength changed.

## Material findings

None.

## Non-material points

1. **Work record, changelog reason** (`governance/work-records/2026-12-26-issue-177-hum3-model-diversity.toml`, `[changelog]`). It still quotes the old wording of what readers see.
   - Present: `reason = "Readers of the HUM-3 card see that a reviewer outside the Claude family was asked about the premise verdict and raised no objection."`
   - Replacement: `reason = "Readers of the HUM-3 card see that a reviewer outside the Claude family was asked about the premise verdict and answered that it found no \"major issues\"."`
   - This can go in the record-only commit with the outcome. The PR introduces no `Verified` transition.

## Open items for the record-only step (announced, not counted as findings)

- **A. PR #235 body.** It still says "All earlier reviews were by Claude-family models", which is the false claim of review 1 finding 2. Replace it with: "Every author, strength rater and independent reviewer of HUM-3 recorded so far is a Claude-family model. The automatic Codex review also ran on earlier HUM-3 pull requests, but it was not asked to check the verdict as this rule asks." The same rewrite should cover the stale statements and broken links named in review 1, non-material point 4. This should be done before merge.
- **B. Work record.** `independent_review` and the comment above it ("no independent review of the record itself was made") are out of date now that two reviews exist. Set the outcome and replace the comment.

## Limits

- I opened no source original, including P-2026-12.
- I did not answer the five questions or judge whether the Codex answer meets the model-diversity rule. The record leaves that to the maintainer.
- I could not see removed reactions or comment edit histories.
- The maintainer's "Wait for Codex" decision has no primary data on GitHub that I checked. I saw it only as context copied into my session.
- The bot's model name and version are not visible.

## Outcome

**Confirmed**

This applies to head `6e980cd` as committed. It does not cover the PR body rewrite or later edits, and it is not the maintainer's acceptance of #177.

Relevant files:
- `/tmp/rv177md2/governance/reviews/issue-177-2026-12-26-hum3-model-diversity-check.md`
- `/tmp/rv177md2/governance/work-records/2026-12-26-issue-177-hum3-model-diversity.toml`
