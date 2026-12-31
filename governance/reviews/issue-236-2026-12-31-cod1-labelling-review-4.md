# Issue #236, COD-1 labelled again and two briefs corrected: independent review 4

- **Reviewer:** `independent-reviewer` role, `claude-sonnet-5-6`. I am a Claude-family model; see limits.
- **Author of the change and its records:** `claude-opus-5-6`. Rows first written by `claude-opus-5-5` and `claude-fable-5-2`.
- **Finished:** 2026-12-31 11:49 UTC.
- **Reviewed head:** `ec37382f36bf207c67e71e1679d0cf17d005533d`. **Base:** `d21fec3a177834aeddb89648f3c9fd147927eb34` (`git ls-remote` shows it is still `main`).
- **Scope:** the COD-1 rows of P-2026-15, P-2026-10 and P-2023-03, and the last commit (`84c4d052..ec37382f`).
- **Outcome:** **Confirmed** for that scope. No material finding; four non-material points.

## Start-of-work declaration

Role: `independent-reviewer`. Issue #236, step 6, PR #256. Flow reviewed: re-labelling of COD-1 and the record-only commit of the same-PR final verification. Read-only; the only file written outside my scratch directory is this report. Source IDs: P-2026-15, P-2026-10, P-2023-03.

Read in full: `AGENTS.md`; the role file; the `independent-review` skill (and `validator-pitfalls`, loaded with it); `governance/independent-review.md`; `DOCTRINE.md`; `GLOSSARY.md`; `evidence/README.md`; the two COD-1 matrices, `statement.md`, `state.toml`; the briefs of P-2026-15 and P-2023-03; the three originals, apart from reference lists and appendices that I skimmed; the labelling record; the diff `84c4d052..ec37382f` without the generated RI file.

Read in part: `governance/hypothesis-evaluation.md` (*Consistent and Not informative* through *Coherence line*, E1 to E8, the strength rubric); the pre-registration record to line 65 (see the note in step 1); the brief of P-2026-10 (all but some header and audit lines); the dated sections of `nodes/COD.md`; the rows of the reports file and of both rating records that name these sources; `evidence/SOURCES.md` (head and the three rows).

## Step 1: labels as written before the matrices were opened

Written 2026-12-31 11:46:15 UTC, before opening any matrix, brief, node, register, labelling record or review.

Note on blinding: a grep for the string 2026-12-31 in the pre-registration record printed the entry of 2026-12-31 (about P-2026-04 only) before I wrote these labels. Nothing in it concerns the three sources.

**P-2026-15 — Not informative, `no-measure`.**
Deciding passages: §3.5.3 (p. 4): "Task performance is reported as the proportion of the available points achieved (total points out of 15 maximum points possible)", graded "by automated unit tests validating program functionality and edge-case handling"; §4.1 and Table 4 (pp. 7-8): AI-assisted 0.89 vs 0.69, t(42.0)=-4.57, p<.001, Holm <.001; §3.7 (p. 5): three assigned programming problems, 30 minutes.
Measures that could stand for either side. Correct or completed work: unit-test score (0.89 vs 0.69, tested); non-completion (§4 p. 7: exclusions for not attempting Task 3, two No AI and one AI-assisted; §5.1 p. 10: one AI-assisted participant did not finish). Coding activity (lines, commits, pull requests): none. Submitted code was captured (§3.8) but its volume is not reported. Other, on neither side: time on task (Table 3: 24.1 vs 16.4 min, descriptive, "no confirmatory statistical comparisons"), recall, mental effort, ownership share, 15 of 29 AI-assisted participants pasting instructions and accepting the output (§6 p. 13).
Exposure: present (ChatGPT-4.5 vs Google, pseudo-random assignment). Setting: first-year students, outside the population; `no-measure` comes first in the code order.
Strongest alternative: an against label (`Weakens`), reading the three assigned tasks as activity held fixed while the correct share rose. Not chosen: assigned tasks are not lines, commits or PRs (reading 2), and reading 1 requires two growths in one source.
Narrowed part: no row (no release, resolved-issue, commit or PR measure).

**P-2026-10 — Not informative, `no-measure`.**
Deciding passages: §3.6.3 (p. 9): "Session 1 team performance was quantified on a 100-point scale by a function ... that combines the number of tasks completed (out of four ...) with the amount of time remaining"; §4.1 and Table 1 (p. 10): Teammate = AI B = 14.09, CI 6.46 to 22.89, p<.001; §3.5 (p. 8): code saved and scored against HumanEval unit tests.
Measures. Correct or completed work: the composite score (tasks completed plus time left), Session 2 solo retest score (-4.79, p=.397; change -18.88, p=.015, p adj=.054). Coding activity: none (no lines, commits or PRs). Self-grade is perception (n.s.).
Exposure: present (Copilot with chat vs a human partner; the comparator is without the assistant). Setting: 22 students, outside the population; `no-measure` first.
Strongest alternative: `Weakens` or `Consistent` from a performance gain. Not chosen: a gain on the output side with nothing on the activity side is one side only (reading 1).
Narrowed part: no row.

**P-2023-03 — Not informative, `no-measure`.**
Deciding passages: §4.3 and Table 2 (pp. 6-7): "Completion Rate ... How far a learner progressed through the training phase regardless of correctness of tasks or skips: number of seen tasks divided by total tasks count"; §5.1.1-5.1.2 (p. 7): completion 90.9% vs 79.0% (p=.006), authoring correctness 80.1% vs 44.4% (p<.001), time 210 s vs 361 s (p<.001); §4.1.2 (p. 5): graders accept or reject each submission.
Measures. Correct, accepted or completed work: correctness score, graders' acceptance, completion (progress) rate, immediate and retention post-tests. Coding activity: no lines, commits or PRs for both arms. Nearest candidates: completion rate (tasks seen, including skips), AI-generated code ratio, generator uses per task (Codex arm only, no comparison), 1382 submitted authoring tasks (Codex arm).
Exposure: present (Codex vs none, matched pairs randomised). Setting: novices aged 10-17, outside the population; `no-measure` first.
Strongest alternative: `Weakens`, reading completion rate (1.15x) as activity and correctness (1.8x) as correct change, which would grow more than activity. Not chosen: the measure counts tasks seen or skipped, not lines, commits or PRs; reading 2 names what counts as activity.
Narrowed part: no row.

## Step 2: comparison and checks

### 2.1 Labels

| Source | My label (step 1) | Matrix | Difference |
| --- | --- | --- | --- |
| P-2026-15 | Not informative, `no-measure` | Not informative, `no-measure`, `Weak` | none |
| P-2026-10 | Not informative, `no-measure` | Not informative, `no-measure`, `Moderate` | none |
| P-2023-03 | Not informative, `no-measure` | Not informative, `no-measure`, `Weak` | none |

None of the three has a row in the narrowed part, and none should: no release, resolved-issue, commit or pull-request measure is in any of them.

### 2.2 Statements about the sources

Checked against the originals, and found right:

- **Matrix rows** (also register lines 2210 to 2212): direction and reason.
- **Node and register** (*The other 15 rows*): the three report correctness, scores, time or completion of assigned tasks, without lines, commits or pull requests. The count of 15 is right (19 rows less P-2026-01, P-2026-04, P-2025-11 and P-2026-12). The script count of the first-part matrix gives 16 `no-measure`, 1 `mixed-results`, 1 `Consistent`, 1 `Weakens`, as the coherence line says.
- **Labelling record:** 0.89 against 0.69 (Table 4); 14.09 points (Table 1); 80.1% against 44.4% and 90.9% against 79.0% (§5). Its statement that these three were among the originals searched, and that no omission bearing on COD-1 was found in them, agrees with my reading.
- **Dated paragraph of each brief:** direction, reason and strength agree with the matrix.
- **Findings of the briefs.** P-2026-15: group sizes and exclusions, the score test, time on task, both recall tests, the ownership values, the 15 and 14 of 29. P-2026-10: the sample, the design, Tables 1 to 4, the abstract quotation. P-2023-03: the sample, training, immediate and one-week results, the use figures.
- **A result for either side that a brief leaves out.** None that bears on the label. No original reports lines, commits or pull requests as a growth for both conditions. P-2023-03 gives 1,382 submitted authoring tasks and generator uses per task for the Codex group only. Two details on the correct or completed side are missing from the briefs (N1, and the individual non-completion in P-2026-15, §5.1, p. 10, which needs no edit); neither supplies an activity side.

**Quotes and numbers check (E7)**, `python3 tools/claim_check.py <brief> --source <text>`, on `pdftotext -raw` copies:

| Source | Quotes found / not found | Numbers found / not found | SHA-256 of the text |
| --- | --- | --- | --- |
| P-2026-15 | 12 / 0 | 91 / 1 | `262aaabfeaac1a9788ac26bdd8aaa9eb6650f744e94ea7e7278ccb28309c5adc` |
| P-2026-10 | 6 / 1 | 61 / 1 | `e8e32012f5605f245efc4eedb8106eb96cd680be7deb08390d2cb1c98ec2e4ca` |
| P-2023-03 | 13 / 0 | 90 / 0 | `90c5f272e60afdd6cf84dac720f13c86cb095ea1a0faa7094f25c324005dd08f` |

Checked by hand: "1,53" is F(1, 53); "0.99" is printed as ".99" (Table 1); the one quotation not found (P-2026-10, §7) is split by a page break and matches. With `-layout` copies many quotations were not found because of the two columns.

### 2.3 Strength

Within E6 for all three. The change `Cannot distinguish` to `Not informative` alone needs no new rating, and each value equals the base matrix and the rating record of 2026-12-20. Derivation from the briefs' marks:

- P-2026-15: randomised, two major concerns (conflict of interest, transparency): `Weak`.
- P-2026-10: quasi-experimental, no major concern, a 95% interval for the performance result, indirect fit: `Moderate` by the second clause of rule 2.
- P-2023-03: randomised, no major concern, but t and p without an interval for the difference, and indirect fit: `Weak`. The original gives intervals for each condition, not for the difference.

### 2.4 Would another label change the coherence line or the verdict?

- Any of the three as `Consistent`: the coherence line would change (`consistent: 2/2`, `not informative: 16`, new blocking reasons). The verdict would stay `Open`.
- P-2026-15 or P-2023-03 as `Weakens`: `against: 2/2`, `not informative: 16`. The verdict would stay `Open`, because a `Weak` contrary row is not material (E1).
- P-2026-10 as `Weakens`: the same change of the line, and a **material** contrary row. The assessment would then need grading: `Open` at `Very low` certainty, `Weakened / rejected within scope` at `Low` or higher. So the verdict of the first part does depend on this row not being contrary. Under reading 1 of the approved record it is not: the source has one side only.

## Step 3: the last commit

Yes. `git diff --name-only 84c4d052 HEAD` gives three files:

- `governance/repository-intelligence/agent-context.json` (regenerated; `verify` reports it fresh);
- `governance/reviews/issue-236-2026-12-31-cod1-labelling-review-3.md` (new);
- `governance/work-records/2026-12-31-issue-236-cod1-labelling.toml` (`independent_review` from `Corrections required` to `Confirmed`, and the comment above it extended to name review 3).

This is the one kind of commit that condition 3 of same-PR final verification allows. The head's parent is `84c4d052`, the head is up to date with `main`, and the Repository Gate now passes. Still to happen before merge: the result of this recheck is recorded, and the merge is a merge commit.

## Step 4: commands and results

At `ec37382f`, `PYTHONDONTWRITEBYTECODE=1`; the worktree stayed clean.

| Command | Result |
| --- | --- |
| `python3 -m tools.repository_validator` | Repository contract passed (exit 0) |
| `python3 -m tools.evidence_state_check` | Evidence-state integrity passed (exit 0) |
| `python3 tools/hypothesis_register.py check` | built register matches `research/hypotheses/` (exit 0) |
| `python3 tools/repository_intelligence.py --config governance/repository-intelligence-config.json verify` | context is fresh (exit 0) |
| `python3 tools/repository_gate.py ... --base d21fec3a... --head HEAD` | Repository Gate passed (exit 0) |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 471 tests, OK |

Originals, downloaded with `curl -sL` on 2026-12-31, SHA-256 of the PDF:

- arXiv 2609.21194v1 (P-2026-15): `fedfae3936ad7c097a370a130460fff174e5dc46addcd1f3e0f0c50982a03bb6`
- arXiv 2604.18538v1 (P-2026-10): `8ed0fe3361656d014d953626e3358504bd515bbf456af5d01d722727d7bab2b0`
- arXiv 2302.07427v2 (P-2023-03): `eb6d2ca1794d709f5c3fe6b1133211bbe6f4ac309e801106e73fd5e4b968456a`

## Material findings

None.

## Non-material points

All four are in text that this change did not write. Applying any of them now changes the head and, under condition 3, needs a repeated review; I recommend taking them up in a later change.

**N1. The brief of P-2026-10 does not say what "team performance" is.** `evidence/primary/2026-gardella-pair-programming-retention.md`, lines 109 to 111. The score mixes tasks completed and time left (§3.6.3, p. 9), and §4.1 (p. 10) says most teams completed all tasks in both conditions, faster with AI. So the gain is largely speed. The label is unaffected.

- Present: `- **Performance (favourable to AI, Table 1).** Team performance B = 14.09, 95% CI`
- Replacement: `- **Performance (favourable to AI, Table 1).** Team performance (a 100-point score from the number of the four tasks completed and the time left, §3.6.3, Eq. 2) B = 14.09, 95% CI`
- Also, after `74.30).` in line 111, insert: `§4.1: most teams completed all tasks in both conditions, faster with AI.`

**N2. The brief of P-2023-03 does not say what "completion" counts.** `evidence/primary/2023-kazemitabaar-novice-code-generators.md`, lines 106 and 107. Table 2 defines it as seen tasks over all tasks, "regardless of correctness of tasks or skips" (the text of §5.1.1 calls them finished tasks). Labeller B recorded that the brief does not define it.

- Present: `completion 90.9% versus` / `79.0% (p = .006)`
- Replacement: `completion rate (tasks seen, solved or skipped, over all training tasks; Table 2) 90.9% versus` / `79.0% (p = .006)`

**N3. "Recall of one's own code" is narrower than the measure of P-2026-15.** §3.5.3 (p. 4): the ten questions "mixed general programming concepts with questions about specific edge cases and implementation details of the submitted solutions". The first question is recall of one's own line, so the phrase is partly right. Outside COD-1; the text is on `main` already.

- `evidence/primary/2026-bergh-chatgpt-retention-ownership.md` line 96: `ten open questions about the participant's own code` to `ten open questions on general programming concepts and on the submitted solutions`
- same file, lines 155 and 156: `recall of one's own` / `code` to `recall about the tasks and one's own solutions`
- same file, lines 198 and 199: `cued recall of` / `one's own code` to `cued recall about the tasks and one's own solutions`
- `research/hypotheses/HUM-3/card.md` line 181: `P-2026-15: lower cued recall of one's own code with AI assistance` to `P-2026-15: lower cued recall about the tasks and one's own solutions with AI assistance`; then rebuild the register (line 3753).

**N4. A non-detection is written as equality.** Same brief of P-2026-15, line 122. The source reports "no significant difference" at Task 1.

- Present: `Mental effort: groups equal at Task 1 (p = .953)`
- Replacement: `Mental effort: no difference detected at Task 1 (p = .953)`

## Matters for the maintainer

1. **Four originals are still not opened by any reviewer of this change:** P-2026-01, P-2025-11, P-2026-03 and P-2025-10. Their hosts are refused. Their rows are unresolved in the sense of `governance/independent-review.md` and are not validated by this review. P-2026-01 carries the only `Consistent` row of the first part and one of the two of the narrowed part, and the label of P-2025-11 changed. Whether to merge with this recorded limit is your decision.
2. **Rubric text.** The fit item knows a direct measure or a neighbour. For a row that measures neither (`no-measure`), the rules give no separate derivation, so P-2026-10 keeps `Moderate` as "indirect fit". No verdict depends on it at present.
3. **Approved record.** It states the direct outcome "per assigned task", but reading 2 names only lines, commits and pull requests as activity. A task experiment with fixed assigned tasks therefore always reads `no-measure`. Both labellers note this; the list of method findings in the labelling record does not name it in these words.
4. If this report is filed, that is a second record-only commit; the recheck of condition 3 then covers it too.

## Limits of this review

- I am a Claude-family model, as are the author, the labellers, the raters and the earlier reviewers. Other sessions of my model were reviewers 1 to 3, labeller A and rater A.
- My labels were not fully blind. A `grep` showed me the record's entry of 2026-12-31 (on P-2026-04). The task said that both verdicts change. The `validator-pitfalls` skill loaded with my role contains the example "COD-1: Open". I saw no row label for the three sources before step 1.
- P-2026-01, P-2025-11, P-2026-03 and P-2025-10 were not opened and not tried.
- I checked the three rows and the last commit only. The other rows, verdict text and corrected briefs rest on reviews 1 to 3.
- Figures were read as extracted text, not viewed. Online appendices of P-2026-10 and the ACM version of P-2023-03 were not opened.
- The findings of the briefs outside COD-1 were checked where I met them, not as a full audit.
- I did not compare the filed report of review 3 with its original, did not open the project thread or GitHub, and have not verified any approval recorded there.

## Independent review

- Primary agent or reviewer: session of #236, `claude-opus-5-6`
- Independent reviewer: `independent-reviewer` role, review 4
- Reviewer model ID and session: `claude-sonnet-5-6`; a new subagent session for this review
- Access to the author's notes or session: None
- Flow reviewed: re-labelling of COD-1 (three rows) and the record-only commit of same-PR final verification
- Materials independently checked: listed in the start-of-work declaration
- Originals opened by the reviewer (exact version and location; unopened originals): arXiv 2609.21194v1, 2604.18538v1, 2302.07427v2 (PDF). Unopened: P-2026-01, P-2025-11, P-2026-03, P-2025-10
- Numbers recomputed (script or method; where not possible, why): `tools/claim_check.py` as above; row and reason counts of the first-part matrix by script
- Applicable rival selection, predictions/results and diagnostic conclusions checked: no rival bears on a `no-measure` row; ALT reasons of other rows not checked
- Full-check scope (load-bearing uses, changed rows and verdicts) and sampled uses by location: the three changed COD-1 rows and each statement about them in the node, register, labelling record and briefs; no sample of other uses
- Review round (1, 2, or maintainer decision after two): a further reading after review 3, to complete the full check of changed rows
- verification_id confirmed by this review, when it confirms a Verified state: none; review 3 named `issue-236-2026-12-31-cod1-briefs-review`, and the last commit keeps its conditions
- Model-diversity check for the cluster, when applicable: Model-diversity check unavailable
- Outcome: Confirmed
- Discrepancies found: N1 to N4, non-material
- Corrections completed: none (read-only review)
- Human decision required: matter 1 above
- Review date: 2026-12-31

## Outcome

**Confirmed** (the three rows and the last commit).
