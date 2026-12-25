# Issue #177 (HUM-3): matrix update after the search and intake, independent review 1

- Reviewer model ID: `claude-sonnet-5-6`. Date: 2026-12-25.
- Author of the change (as stated in the brief): `claude-fable-5-2`. I am not that model. I am the same model as blind rater A, which is a limit.
- Reviewed head `96ecb4a` (`96ecb4a0c1a5e6aac116faba33168e96d47495dc`), base `5253ad9`.
- This report carries no user authority.

## Outcome

**Corrections required.**

The 29 rows, their directions and strengths, the counts in the gap map and the three verdicts hold up. The errors are in the prose of the new card section, one register sentence, eleven briefs and the implementation record.

## Start-of-work declaration

- Active issue and plan: #177 (AC-6), live plan #143. I did not open GitHub.
- Role: `independent-reviewer`, with role-scoped reading (see the gaps below).
- Maintainer approval of scope, and the maintainer decisions cited in the change: the author's statements, which I cannot verify.
- Flow reviewed: hypothesis assessment under `governance/hypothesis-evaluation.md` (matrix rows, E6 rating, E3 decision).
- Files in scope: the diff `5253ad9..96ecb4a`. Source IDs: P-2026-31 to P-2026-39, P-2026-41, P-2026-42, P-2025-03, P-2023-03, P-2026-10, P-2026-11.
- Evidence review required: No. Integration audit required: No new one, because the register is a non-resetting `Current use` path.
- Content synchronization: the change needs it. I checked it and changed nothing.
- Independent reviewer available: Yes. Substantive-change discussion: Yes (the E3 rule sentence).
- Playbooks read: independent review, status model, hypothesis evaluation, integration audit, content synchronization, PR process, templates.

## What I read

In full:
- `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`, `evidence/SOURCES.md`, `REFERENCES.md`, `evidence/primary/README.md`.
- The role file, both skills, the playbooks above and `governance/memory.md`.
- `research/hypotheses/register.md`; the HUM-3 card, three matrices and `state.toml`.
- The implementation record, rating record, pre-registration, 2026-12-17 implementation record and work record.
- The whole filtered diff.

In the 15 briefs I read what my brief named: front matter, the HUM-3 section where one exists, `## Source strength`, and the passages the new card section relies on. I did not read the briefs whole.

Not met: `AGENTS.md` role-scoped reading also asks for every file that cites an in-scope source when its use may change. I searched the historical review and work records and other citing files but did not read them in full. `README.md` and `report/01` to `03` were not read; the diff changes no use there. I read the items my brief listed as mandatory in the form it named, so I did not use `Review unavailable`. The coordinator should know the gap when weighing this review.

## Commands and results

Run in my own clone at `96ecb4a` (`/tmp/rv1c`). The worktree `/tmp/rv177m1` is unchanged.

| Command | Result |
| --- | --- |
| `python3 tools/hypothesis_register.py build` | wrote the appendix; `git status --short` clean, so it equals the committed file |
| `python3 -m tools.repository_validator` | "Repository contract passed." |
| `python3 -m tools.evidence_state_check` | "Evidence-state integrity passed." |
| `repository_intelligence.py ... verify` | "Repository Intelligence context is fresh." |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 298 tests, OK |
| `repository_gate.py ... --base 5253ad9 --head HEAD` | "Repository Gate passed." (with the placeholder `independent_review = "Corrections required"` still in the work record) |
| `tools/rating_compare.py` on the two rating tables | 29 rated by both, 29 agree (100.0%), Cohen's kappa 1.000 |
| My own matrix script | premise 4 to 13, mechanism 8 to 22, remedy 6 to 12; no old row changed; 29 new rows, 15 sources, all `Verified`, all `Cannot distinguish`; strength equals both raters' values |

No originals were opened. `claim_check` (E7) was not run.

## The 29 rows

"CD" is `Cannot distinguish`. W is `Weak`, M is `Moderate`. "Agree" covers direction and strength. For P-2023-03, P-2025-03, P-2026-10 and P-2026-11 I judged the content under the pre-registration.

| # | Source | Part | Entered | Basis of my check | Result |
| --- | --- | --- | --- | --- | --- |
| 1 | P-2025-03 | premise | CD, W | availability not measured use; review interval includes zero; 2 major concerns | Agree (judgment call below) |
| 2 | P-2026-31 | premise | CD, W | receiver-side tool is the exposure; no content; 4 major | Agree (judgment call below) |
| 3 | P-2026-32 | premise | CD, W | brief CD; 2 or more major | Agree |
| 4 | P-2026-33 | premise | CD, W | descriptive, 5 major; E3 cap | Agree |
| 5 | P-2026-34 | premise | CD, W | brief CD; 2 or more major | Agree |
| 6 | P-2026-35 | premise | CD, W | brief CD; 2 or more major | Agree |
| 7 | P-2026-38 | premise | CD, M | randomised, no major, CI, indirect fit (re-derived) | Agree |
| 8 | P-2026-41 | premise | CD, W | code fixed, neighbouring handoff; 2 or more major | Agree |
| 9 | P-2026-42 | premise | CD, W | patches are the treatment; 2 major; E3 cap | Agree |
| 10 | P-2023-03 | mechanism | CD, W | randomised, only t and p for the difference, indirect (re-derived) | Agree |
| 11 | P-2026-10 | mechanism | CD, M | counterbalanced, no major, CI, indirect (re-derived) | Agree |
| 12 | P-2026-11 | mechanism | CD, W | 1 major, p only, indirect | Agree |
| 13 | P-2026-31 | mechanism | CD, W | counts and elapsed time; 4 major | Agree |
| 14 | P-2026-32 | mechanism | CD, W | nothing differs from controls | Agree |
| 15 | P-2026-33 | mechanism | CD, W | elapsed time, descriptive; E3 cap | Agree |
| 16 | P-2026-34 | mechanism | CD, W | no comparison group | Agree |
| 17 | P-2026-35 | mechanism | CD, W | elapsed time and approval proxies | Agree |
| 18 | P-2026-36 | mechanism | CD, W | 1 major, indirect, volume fixed (re-derived; `Moderate` only if fit were direct) | Agree |
| 19 | P-2026-37 | mechanism | CD, W | self-selected; 2 or more major | Agree |
| 20 | P-2026-38 | mechanism | CD, M | as row 7, result (b) | Agree |
| 21 | P-2026-39 | mechanism | CD, W | 1 major, p only, indirect | Agree |
| 22 | P-2026-41 | mechanism | CD, W | volume fixed; 2 or more major | Agree |
| 23 | P-2026-42 | mechanism | CD, W | 2 major; spare capacity not ruled out; E3 cap | Agree |
| 24 | P-2026-31 | remedy | CD, W | no comparison on the required outcomes | Agree |
| 25 | P-2026-33 | remedy | CD, W | selection predicts the same; E3 cap | Agree |
| 26 | P-2026-37 | remedy | CD, W | elapsed time, pooled use | Agree |
| 27 | P-2026-39 | remedy | CD, W | no condition without an explainer | Agree |
| 28 | P-2026-41 | remedy | CD, W | non-significance on injected issues and time | Agree |
| 29 | P-2026-42 | remedy | CD, W | randomised, 2 major (re-derived); E3 cap | Agree |

**Rows rule.** I found no missing or surplus row and no brief with `Supports` or `Weakens` for a HUM-3 part. The "Not entered" list is right.

**Judgment calls.**
- P-2025-03 and P-2026-31 on the premise: I also read them as CD. The 2026-12-17 receiving-side-count rule is necessary for `Supports`, not sufficient. P-2025-03 has a clear estimate for repositories reviewed (β = .0530, p = .006), but that is breadth, not content. If either were `Supports` at `Weak`, the premise would stay `Provisional support`, `Very low`, with two supporting families.
- Remedy: I agree with CD for the favourable and unfavourable results. One `Supports` row at any strength would move the remedy from `Open` to `Provisional support`; the closest candidate is P-2026-39 under remedy 3. A `Weak` `Weakens` row would leave it `Open`.
- Mechanism: I agree with CD. A `Supports` row would move it from `Open`.

**Other checks that passed.**
- Verdicts, assessment lines and pre-registration lines follow E1 to E5: premise `Provisional support`, `Very low`, from the one P-2026-12 row; mechanism and remedy `Open`.
- E6 is met: two models, neither the author's, and the rating commit precedes the matrix commit.
- The E3 sentence matches both briefs (Meta authors, tools and data, not released). It is a rule extension that rests on a maintainer decision I cannot verify.
- The counts in the card and gap map are right (29; 9/14/6; 13/22/12; 15 sources), as are the ten new family labels. The independence families are defensible.
- The eleven `current_use` additions agree with the registry. No state, date or `verification_id` change is needed.

## Material findings

### M1. A card sentence is false for Maddila et al.

`/tmp/rv177m1/research/hypotheses/HUM-3/card.md`, lines 382-389.

Present: "Four experiments hold the volume fixed (P-2026-36, P-2026-39, P-2026-41 and P-2026-42), so they cannot show a response to volume." and "In Maddila et al.'s first trial reviewers' page time rose by 6.7% with AI-written patches shown (Table 4; the paper's text says 5.5%), in the direction of "more active checking time"; whether it was taken from other work is not recorded."

The first trial of P-2026-42 adds AI patches to what the reviewer sees. Its brief says "content was added", and the card's own premise bullet calls the patches the treatment.

Replace the first sentence with: "Three experiments hold the volume fixed (P-2026-36, P-2026-39 and P-2026-41), so they cannot show a response to volume."

Keep the Khojah sentence, and replace the Maddila sentence with: "In a fourth experiment, Maddila et al.'s first trial (P-2026-42), AI-written patches added content to what the reviewer saw, with no measure of its amount, and reviewers' page time rose by 6.7% (Table 4; the paper's text says 5.5%), in the direction of "more active checking time"; whether it was taken from other work is not recorded."

### M2. "Set by design" is wrong for Martin-Lopez

Same file, line 353.

Present: "Three are experiments where the handoff volume is set by design."

P-2026-38 is a self-check with no handoff, and its completeness score is an outcome, not a set volume.

Replace with: "Three are experiments that do not measure new content per receiver at a handoff."

### M3. The remedy summary misstates what the six sources measure and omits significant results

Same file.

Lines 423-425, present: "A non-significant difference is not evidence of no effect, and none of the six measures later understanding, detection or total effort, so no row is entered as `Supports` or `Weakens`."

P-2026-41 measures same-session detection of injected issues, and RADAR (P-2026-33) reports reverts and production incidents.

Replace with: "A non-significant difference is not evidence of no effect. No row is entered as `Supports` or `Weakens`: none compares a remedy with the unchanged AI-assisted workflow on intake time together with later understanding or detection. Tufano et al. measure same-session detection of injected issues and RADAR reports reverts and production incidents on selected diffs; none of the six measures later understanding or total effort."

Lines 418-419, present: "Tufano et al. (P-2026-41) detect no time saving and no gain on injected issues when reviewers start from a ChatGPT review."

Replace with: "Tufano et al. (P-2026-41) detect no time saving and no gain on injected issues when reviewers start from a ChatGPT review; more issues are reported with it (means 11.8 against 7.7)."

Lines 420-421, present: "Maddila et al. (P-2026-42) detect no shorter time to close in either trial (3.0%, p = .095; 0.26%, p = .67)."

Replace with: "Maddila et al. (P-2026-42) find reviewers' page time higher with patches shown in the first trial (6.7%, Table 4; the paper's text says 5.5%) and detect no shorter time to close in either trial (3.0%, p = .095; 0.26%, p = .67)."

### M4. "ChatGPT" is not what the Collante brief says

The brief for P-2026-37 says "GPT" and never "ChatGPT".

- `card.md` line 378, present "pull requests with a disclosed ChatGPT conversation merged"; replace with "pull requests with disclosed GPT use in the conversation merged".
- `card.md` lines 413-414, present "elapsed times are shorter with ChatGPT in the conversation"; replace with "elapsed times are shorter with GPT in the conversation".

The rating record (line 24) also says "ChatGPT conversation". That is what the raters were given, so add a note there instead of rewriting it: "Note added after review: the brief says GPT, not ChatGPT."

### M5. "HUM-1 predicts these results" is unsupported

`card.md`, line 395.

Present: "HUM-1 predicts these results without a volume mechanism."

The paragraph covers four studies. The P-2023-03 brief says its result weakens HUM-1 within scope, the P-2026-10 brief says "Mixed (imprecise)", and the P-2026-11 brief reports a null.

Replace with: "HUM-1 predicts the same average loss without a volume mechanism."

### M6. The register says all 29 rows come from the search

`/tmp/rv177m1/research/hypotheses/register.md`, lines 158-159 (generated appendix, same lines).

Present: "On 2026-12-25 #177 added 29 `Cannot distinguish` rows to the HUM-3 matrices from the sources of its search; no verdict changed."

Four rows come from four earlier sources (P-2025-03, P-2023-03, P-2026-10, P-2026-11).

Replace with: "On 2026-12-25 #177 added 29 `Cannot distinguish` rows to the HUM-3 matrices from the sources of its search and from four earlier sources; no verdict changed." Then rebuild.

### M7. Eleven briefs now contradict themselves on register use

In "Repository locations using the source", a new bullet records hypothesis-register rows, while the `REFERENCES.md` bullet after it still says there is no hypothesis-register use. All files are in `/tmp/rv177m1/evidence/primary/`.

| File and line | Present | Replacement |
| --- | --- | --- |
| `2024-tufano-deep-learning-code-reviews.md` 461 | "No report, README, map, protocol or hypothesis-register use." | "No report, README, map or protocol use." |
| `2024-yan-ivie-anchored-explanations.md` 429 | "report, README, map, protocol or hypothesis-register use." | "report, README, map or protocol use." |
| `2025-collante-llms-code-review-process.md` 450 | "No report, README, map, protocol or hypothesis-register use." | "No report, README, map or protocol use." |
| `2025-maddila-ai-assisted-fixes-review-comments.md` 504 | "report, README, map, protocol or hypothesis-register use." | "report, README, map or protocol use." |
| `2026-ai-reviewer-maintenance-burden.md` 571-572 | "No report, README, map, protocol, hypothesis-register or attribution use." | "No report, README, map, protocol or attribution use." |
| `2026-fang-conversation-to-contribution.md` 598 | "No report, README, map, protocol or hypothesis-register use." | "No report, README, map or protocol use." |
| `2026-khojah-same-scrutiny-more-time.md` 427 | "No report, README, map, protocol or hypothesis-register use." | "No report, README, map or protocol use." |
| `2026-martin-lopez-more-code-less-understanding.md` 471 | "No report, README, map, protocol or hypothesis-register use." | "No report, README, map or protocol use." |
| `2026-yu-habituation-at-the-gate.md` 522 | "No report, README, map, protocol or hypothesis-register use." | "No report, README, map or protocol use." |
| `2026-meta-radar-low-risk-code-review.md` 563-564 | "No report, README, map, protocol, hypothesis-register or attribution use." | "No report, README, map, protocol or attribution use." |
| `2026-working-with-ai-agents-code-test-review.md` 620-621 | "No report, README, map, protocol, hypothesis-register or attribution use." | "No report, README, map, protocol or attribution use." |

### M8. The implementation record says every unfavourable remedy result is non-significant

`/tmp/rv177m1/governance/reviews/issue-177-2026-12-25-hum3-matrix-update-implementation.md`, lines 106-109.

Present: "None compares a remedy with the unchanged AI-assisted workflow on intake time with later understanding or detection, the non-favourable results are non-significant differences, and the favourable RADAR result is predicted by selection as well."

Reviewers' page time rose significantly in Maddila's first trial (p much below .001, Table 4).

Replace with: "None compares a remedy with the unchanged AI-assisted workflow on intake time with later understanding or detection; the non-favourable results are non-significant differences except the rise in reviewers' time in Maddila et al.'s first trial, where the comparator is review without AI patches; and the favourable RADAR result is predicted by selection as well."

### M9. "Separate participants" is not in either brief

Same record, lines 122-124.

Present: "P-2026-38 and P-2026-41 share authors and a grant and are separate experiments with separate participants; they keep separate labels."

Neither brief states whether participants overlap.

Replace with: "P-2026-38 and P-2026-41 share authors and a grant and are separate experiments with different tasks and samples; neither brief states whether any participant took part in both; they keep separate labels."

## Non-material

1. `card.md` lines 161, 266 and 307-308: dated 2026-12-17 sentences now sit under larger matrices. Date them: "On 2026-12-17 three rows could not distinguish"; "On 2026-12-17 six rows came near with a different outcome."; "had no registered test in this framing on 2026-12-17".
2. The Fang premise bullet (lines 343-346) omits that there is no comparison group and that the pull-request rise is not reliable in the time-series models.
3. Lines 429-430, "as do the two Meta studies", can read as the same family as the AIDev pair. Use "; the two Meta studies share another."
4. After Khojah's "0.33" add "on the model's scale".
5. The new label `aidev-dataset` covers the same public dataset as the existing `aidev-agent-prs` (DES-1). No verdict is affected; consider one label.
6. In the briefs, the dated "Uses found on 2026-12-25 ... No ... hypothesis-register text uses this source yet" line is superseded the same day. The Maddila brief also still calls the E3 question open, though its new decision follows.
7. The work record's `independent_review` is a marked placeholder; update it once the outcome is recorded.

After the corrections, rebuild the register and Repository Intelligence and rerun the checks.

## Limits and open items

- I am the same model as rater A, and the author and both raters are Claude models, so shared errors are possible. Rater B's model wrote several of the briefs and checklists. The 29 of 29 agreement largely reflects shared checklists.
- Strength: I re-derived the rows marked "re-derived" and the other named cases from the checklists, and checked the rest by their count of major concerns. I did not re-judge the checklist marks against originals.
- `governance/integration-audit.md` asks the cluster's independent review to check each register row against the brief **and the original**. I checked against briefs only, as my brief allowed. That half is still open for the cluster or final review.
- Maintainer decisions (the E3 cap, the scope approval, the merge of the final verification) are unverified statements by the author.
- I did not open GitHub or the #177 thread.
- The historical citing records were searched, not read in full (see "What I read").
