# Issue #177 (HUM-3): record of the model-diversity check - independent review 1

- **Reviewer:** `claude-sonnet-5-6`, role `independent-reviewer`, clean session. I did not write the change and had no access to the author's notes. I am a Claude-family model, so I do not myself provide the model-diversity check.
- **Author:** `claude-fable-5-2`.
- **Date:** 2026-12-26.
- **Reviewed head:** `a05350ae37852f66cbeebfdb55e9b355a7c5db3e`.
- **Base:** `617ac44a6c57cc14024c54a50c5e14a4b12c6872` (`origin/main`).
- **Worktree:** `/tmp/rv177md1`. It stayed clean; nothing was edited, committed, pushed or commented.

## Start-of-work declaration

- **Issue and plan:** #177 (HUM-3), AC-8; live plan #143. Scope as given in my task.
- **Flow:** independent review of a record-and-status change for the model-diversity check (#163, M9).
- **Scope:** the diff `617ac44..a05350a`; P-2026-12 (read only, no use changed).
- **Audits:** no evidence review or integration audit is required, since no source, row or verdict changes. Content synchronization was checked.

## What was read

- **Bootstrap, in full:** `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`, `governance/independent-review.md`, `governance/status-model.md`. The role file and the review skill came with my instructions.
- **Change:** the diff without `agent-context.json`, the new record, the work record, `state.toml`, the premise matrix.
- **In part:** the card passages (premise, matrix update, method fields, *Next*), the P-2026-12 brief and registry row, and `governance/memory.md`.
- **Not read:** `governance/hypothesis-evaluation.md`. I did not re-derive the verdict.

## Primary data fetched

- PR #235: comments, reviews, inline comments, reactions, body and timeline; check runs on `8fd8d62`.
- Codex activity on earlier #177 pull requests, and #177 issue comments.
- GraphQL is not available here, so I could not read edit histories of the PR body or of the bot's summary comment.

## Commands and results

| Command | Result |
| --- | --- |
| `python3 -m tools.repository_validator` | passed |
| `python3 -m tools.evidence_state_check` | passed |
| `repository_intelligence.py ... verify` | fresh |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 298 tests, OK |
| `repository_gate.py ... --base 617ac44 --head HEAD` | passed |
| `python3 tools/hypothesis_register.py check` | register matches `research/hypotheses/` |

`claim_check.py`: not checked, because no source use changed and no original was opened.

## Checked per item

1. **Result section.** The following are supported by the data:
   - The account, the PR, the commit `8fd8d62` and the manual request at 07:40 UTC.
   - The quoted answer and the absence of inline comments and reviews.
   - "No findings": the bot's summary state has `has_any_findings: false`.
   - The "not a reasoned confirmation" limit.

   The sentence about the first run is not supported (finding 1).
2. **Sample section.** Correct. The premise is the only HUM-3 verdict of at least `Provisional support`. The matrix has 13 rows: one `Supports` / `Weak` (P-2026-12) and twelve `Cannot distinguish`. The named card and brief sections exist. The facts in question 2 (June 2025 goal, 1.5× to 2.09×) match the brief.
3. **The rule.** The record names who checked, the sample and the result. The rule does not require reasons, and a non-Claude reviewer was available and answered. I therefore do not require `Model-diversity check unavailable`. Leaving sufficiency to the maintainer is right. The record omits that the check comes after merge (finding 3).
4. **Card, `state.toml`, CHANGELOG, memory.** The new card sentence and the CHANGELOG entry are true. The "What remains" line and `next_action` drop the open question (finding 5). The memory line says the opposite of who asked (finding 4).
5. **Work record.** The fields agree with the diff, and the placeholder outcome is as described. I could confirm the "Wait for Codex" decision and its date from no primary data on GitHub; I saw only the context copied into my session.
6. **No other change.** No matrix, verdict or other card text changed.

## Material findings

### 1. The first Codex run is reported with an outcome the data does not show

**Location:** `governance/reviews/issue-177-2026-12-26-hum3-model-diversity-check.md`, lines 72-76.

**Problem:**
- The only thumbs-up on PR #235 was created at **07:43:02Z**. That is 4 seconds after the answer to the manual request (07:42:58Z) and almost 3 minutes after that request (07:40:09Z).
- The bot's notice says it adds the thumbs-up "once all reviews finish with no findings".
- The summary comment shows only the latest run, triggered by "Manual request".
- Nothing fetched shows that the automatic run ended with a thumbs-up, or how it ended.
- The duration is also off: 07:40:09 to 07:42:58 is 2 min 49 s, not "about two minutes forty seconds".

**Present text:**
> - **What it answered:** the first run ended with a thumbs-up reaction and no
>   text (the review's own notice says this means no findings). The second run
>   took about two minutes forty seconds and answered, in full: "Codex Review:
>   Didn't find any major issues. Another round soon, please!" for reviewed
>   commit `8fd8d62081`. It left no inline comment.

**Replacement:**
> - **What it answered:** one text answer, at 07:42:58 UTC, about two minutes
>   fifty seconds after the manual request: "Codex Review: Didn't find any major
>   issues. Another round soon, please!" for reviewed commit `8fd8d62081`. It
>   left no inline comment. At 07:43:02 UTC the bot added a thumbs-up reaction
>   to the pull request; its notice says it does so once all reviews finish with
>   no findings. No separate result of the automatic run is shown: the bot's
>   summary comment lists the latest run only.

If the author saw a thumbs-up before 07:40 that was later removed, the record must say that this was observed in the session and is no longer visible on GitHub.

### 2. "Every reviewer of HUM-3 so far is a Claude-family model" is false

**Location:** same record, lines 16-17.

**Problem:** the Codex review, a non-Claude model, ran on earlier HUM-3 pull requests, including #178, #207, #211, #221-#223 and #225-#227. It raised a P1 finding on #207 and another on #227.

**Present text:**
> Every author, rater and reviewer of HUM-3 so far is a Claude-family
> model.

**Replacement:**
> Every author, strength rater and independent reviewer of HUM-3 recorded so
> far is a Claude-family model. The automatic Codex review also ran on earlier
> HUM-3 pull requests (it raised one finding each on #207 and #227, both about
> review procedure), but it was not asked to check the verdict as this rule
> asks.

The PR #235 body repeats the claim ("All earlier reviews were by Claude-family models"). Correct it there too.

### 3. The record does not say the check comes after the verdict was merged

**Location:** same record, *Result*.

**Problem:** the rule says the check happens "before its verdicts are merged". The premise verdict reached `main` on 2026-12-17 (PR #207, merge `8fee793`) without it. The maintainer cannot judge whether the rule is met without this fact.

**Present text:** none; the point is absent.

**Add before the "Effect" bullet:**
> - **Timing.** The rule asks for this check before the cluster's verdicts are
>   merged. The premise verdict reached `main` on 2026-12-17 (PR #207) without
>   it, so this check comes after merge. HUM-3 is a cross-cutting card whose
>   `cluster` field is empty; this record takes the hypothesis as the unit of
>   the check.

### 4. The memory line says Codex asked the questions

**Location:** `governance/memory.md`, line 29.

**Present text:**
> Codex (outside the Claude family) asked five questions about the premise verdict on PR #235; answer "Didn't find any major issues", no reasons given. Next: the maintainer's acceptance of #177, then the final #143 update.

**Replacement:**
> Codex (outside the Claude family) was asked five questions about the premise verdict on PR #235; answer "Didn't find any major issues", no reasons given. Next: the maintainer's acceptance of #177, including whether this answer is enough for the model-diversity rule, then the final #143 update.

Rebuild Repository Intelligence afterwards.

### 5. "What remains" drops the decision the record leaves open

**Locations:** `research/hypotheses/HUM-3/card.md` line 525; `research/hypotheses/HUM-3/state.toml` `next_action`; the generated `report/appendices/mechanism-hypotheses.md` line 3798.

**Problem:** the record says sufficiency of the answer is the maintainer's decision. The card and `next_action` list plain acceptance only, so a reader can take the rule as met.

**Card, present text:**
> What remains: the maintainer's acceptance (AC-8).

**Card, replacement:**
> What remains: the maintainer's acceptance (AC-8), including whether that answer is enough for the model-diversity rule.

**`state.toml`, present text:**
> `next_action = "The maintainer's acceptance of #177 (AC-8)"`

**`state.toml`, replacement:**
> `next_action = "The maintainer's acceptance of #177 (AC-8), including whether the Codex answer is enough for the model-diversity rule"`

Then run `python3 tools/hypothesis_register.py build` and rebuild Repository Intelligence.

## Non-material points

1. **Manual request wording** (record, line 71). The comment said "If you agree with the verdict as recorded, please say so explicitly and give your reasons". Suggested: "and, if it agrees with the verdict, to say so explicitly and give reasons". The answer did not say that it agrees, and the *Limits* bullet could say that.
2. **"Raised no objection"** (record, card, CHANGELOG). The data supports it, but the bot's own words are "no major issues". Quoting them would be more exact.
3. **Reviewed diff** (record, lines 80-82). The diff of `8fd8d62` also held the work record and Repository Intelligence. "Which it had to open" is better as "which it would have had to open".
4. **PR #235 body is stale.** It says no changelog is needed, that nothing a reader sees changes, and that only a review record, work record and Repository Intelligence changed. The head and the work record (`decision = "Updated"`) say otherwise. Several of its links are also broken by stray backticks. Update it before merge.
5. **Work record comment.** Replace the pre-review comment when the outcome is set in the record-only commit.

## Limits of this review

- I did not open the P-2026-12 original or any other original.
- I did not re-derive the premise verdict or answer the five questions; that was not my task.
- I could not read comment or PR-body edit histories, or removed reactions. So I cannot verify what the PR description said when the automatic review ran.
- The bot's model name and version are not visible.

## Outcome

**Corrections required**
