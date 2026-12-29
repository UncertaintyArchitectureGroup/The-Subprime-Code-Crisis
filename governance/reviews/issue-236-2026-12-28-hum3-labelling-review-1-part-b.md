# Issue #236, HUM-3 labelled again: independent review 1, part B

- **Reviewer:** independent reviewer, `claude-sonnet-5-6`, a Claude-family model.
- **Author of the change and its records:** `claude-opus-5-6`. The rows were first written by `claude-fable-5-2`.
- **Finished:** 2026-12-28, 22:39 UTC.
- **Reviewed head / base:** `8dde86b18a5bbf7a7181cd21e22db14c92c552f3` / `6a3cace300be30f365f4cc51dcc3a5706f107001` (PR #252, open, draft, same head when checked).
- **Outcome for part B: Corrections required** (7 material findings, 7 non-material points).

## Start-of-work declaration

- **Role:** `independent-reviewer`, review 1, part B of PR #252 (#236, step 4). Read-only.
- **Read:** `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`, the role file, the skills `independent-review` and `validator-pitfalls`, and `governance/independent-review.md`.
- **Read for this task:** the sections of `hypothesis-evaluation.md` and `templates.md` that the task names, the `evidence-review.md` and status-model points on the register, both pre-registration records (mainly the 2026-12-28 remedy entry), the HUM-3 files, and comment 8125325449.
- **Read in part:** `evidence/SOURCES.md`, the briefs (diffs and targeted passages) and the labellers' reports.

## Commands and results

All exit 0, with `PYTHONDONTWRITEBYTECODE=1`, at the reviewed head.

| Command | Result |
| --- | --- |
| `python3 -m tools.repository_validator` | Repository contract passed |
| `python3 -m tools.evidence_state_check` | Evidence-state integrity passed |
| `python3 tools/hypothesis_register.py check` | matches |
| `python3 tools/repository_intelligence.py ... verify` | fresh |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 471 tests, OK |
| `python3 tools/repository_gate.py ... --base 6a3cace --head HEAD` | Repository Gate passed |

The worktree stayed clean.

## What I checked

1. **Division.** The 2026-12-28 pre-registration entry matches section 3 of comment 8125325449 line for line (74 of 74, by script, heading marks aside). Card part 3, its table and falsifiers agree with the entry. The 13 remedy rows are in their assigned parts (10 and 3). The items of section 8 are done, and I found nothing unapproved. The section 5 disclosures are in the card. The three commits it names exist.
2. **Card.** Defects B-M1, B-M2, B-M3 and B-M7. I checked changed-label rows against originals: P-2026-34, P-2026-41, P-2026-12 (mechanism and AI tools), P-2026-31 and P-2026-13. The figures I checked agreed. Causal verdicts stand beside the occurrence verdict, and the text after its coherence line starts as required.
3. **Indicator of AI use.** The limits the P-2026-12 brief records are stated beside the occurrence verdict. I found nothing stated that the brief does not record.
4. **Register.** The counts recompute correctly: premise 0/2/4/7, mechanism 0/0/1/22, AI tools 0/7/1/2, prose 0/2/0/1, and four parts without a row. The history sentence is correct. The three "May be stale" items are adequate, and my search found no other citation they miss.
5. **Briefs.** A script compared all 29 sources. The 15 edited state sentences match the matrices, and every source whose label changed or that has a remedy row is edited. The 14 unedited briefs are still true. No finding, quote, locator, mark, state or date changed, and no `current_use` changed. Not resetting source states is right for these dated state notes. The added history of reviews 2 and 3 matches those reports.
6. **Records.** Defects B-M4, B-M5 and B-M6.
7. **Flow.** The approval of the division (2026-12-27 16:59 UTC, "Approve as proposed") is recorded in comment 8125692267. #236 step 4 covers the full relabelling. There is one new work record, and `memory.md` is within its limit. The work record's `Review unavailable` is a correct placeholder.

## Material findings

After any card fix, run `python3 tools/hypothesis_register.py build` and rebuild Repository Intelligence. This carries the fix into `report/appendices/mechanism-hypotheses.md`.

### B-M1. The list of rows set aside omits P-2026-04 in the mechanism

- **Location:** `research/hypotheses/HUM-3/card.md`, lines 948-949, bullet "Rows set aside because the exposure is not measured, whose result goes against the prediction".
- **Present:** "In part, beside results in the predicted direction: P-2026-16, P-2026-31, P-2026-33."
- **Evidence:**
  - The mechanism row of P-2026-04 is `Not informative` (`no-exposure`).
  - "Elapsed merge or review time without active time" is a named neighbour of the mechanism.
  - The brief records detected falls in merge time after assistant adoption in four subgroups (App. Fig. A21 and A27). The card's premise bullet, lines 916 onward, reports them.
  - The rule (`hypothesis-evaluation.md`, lines 526-528) requires every such row to be listed.
  - Neither labeller listed this one. Both described the mechanism result by the agent estimates, and B noted only a non-detection for assistants.
- **Replacement:** "In part, beside results in the predicted direction: P-2026-04 (after firms adopted assistants, merge time fell in the four subgroups named under the premise, above), P-2026-16, P-2026-31, P-2026-33."

### B-M2. The attribution for P-2023-03 is false

- **Location:** `card.md`, lines 949-952.
- **Present:** "By one labeller's reading also P-2023-03 (a subgroup with more prior knowledge did better with the code generator), and by the other's P-2026-36 (more fixation time on code labelled as AI-written) and P-2026-40 (more correct answers with the AI pipeline's comments)."
- **Evidence:** both labellers read that subgroup as against, in `...-hum3-labelling-mechanism.md`.
  - A: "does not favour (subgroup only; pooled tests give no result)".
  - B: "High pre-test subgroup better with Codex at retention ... exploratory; against."
- **Replacement:** "Both labellers also read a subgroup of P-2023-03 as against (learners with more prior knowledge did better with the code generator). By one labeller's reading the same holds for P-2026-36 (more fixation time on code labelled as AI-written) and P-2026-40 (more correct answers with the AI pipeline's comments)."

### B-M3. The merge-time rise after agent adoption has no comparator

- **Location:** `card.md`, lines 914-916, premise bullet.
- **Present:** "After firms adopted agents, the time from submission to merge rose by 1.99 days and pull requests opened per worker by 1.73 a month."
- **Evidence:**
  - The P-2026-04 brief says the estimate is a contrast with firms that had not yet adopted (lines 203-205 and 612-614).
  - Adopters' own mean merge time did not rise (2.49 to 2.36 days, App. Fig. A6).
  - As written, the card says their time rose.
- **Replacement:** "After firms adopted agents, the time from submission to merge rose by 1.99 days relative to firms that had not yet adopted them (the adopters' own mean did not rise: 2.49 to 2.36 days, untested), and pull requests opened per worker rose by 1.73 a month."

### B-M4. The CHANGELOG gives a false reason for the P-2026-13 change

- **Location:** `CHANGELOG.md`, line 7.
- **Present:** "P-2026-13 no longer reads against, because its study detected no difference and reports no estimate."
- **Evidence:**
  - The study did detect differences: longer responses (p = 0.022) and under-specified against exact comments (p = 0.037). The card reports both.
  - The study has not changed. The card says what changed is the division of the part, by which a cost or no gain gives no direction.
- **Replacement:** "P-2026-13 no longer reads against. The study is the same, but in the divided remedy part a cost or a lack of gain from AI-written prose gives no direction, and no gain in accuracy was detected (no estimate is reported)."

### B-M5. Wrong pull request number

- **Locations (all three):**
  - `governance/reviews/issue-236-2026-12-28-hum3-labelling-implementation.md`, line 8: "Its text is in the pre-registration record since #248."
  - The same file, line 22: "also the history of the reviews of #248".
  - The PR #252 body, "Exact approved change": "in the pre-registration record since #248".
- **Evidence:** the dated entry (commit `1c16cd1`) and the brief reviews came in PR #249 (merge `ccb7d3a`). #248 is the system-analyst change (`e6de200`), and `1c16cd1` is not its ancestor.
- **Replacement:** write `#249` in all three places.

### B-M6. The CHANGELOG cites a consistent count without what the citing rule requires

- **Location:** `CHANGELOG.md`, line 6.
- **Present:** "Two have evidence: AI tools for the person who receives the work (10 rows, 7 against, 1 consistent with it) and AI-written explanations that cannot be checked against the work, for which the card predicts no benefit (3 rows, 2 against). The other four have no registered source."
- **Evidence:** *Coherence line* in `hypothesis-evaluation.md` requires the verdict, the against, null and not-informative counts and the blocking reasons in the same or next sentence. *Wording* requires the blocking reason in the sentence that says "consistent with".
- **Replacement:** "Two have evidence: AI tools for the person who receives the work, and AI-written explanations that cannot be checked against the work, for which the card predicts no benefit. Of the 10 rows on AI tools, a part that stays `Open`, 1 is consistent with it, on a neighbouring measure and also predicted by the rival that the remedy costs more than it gives (ALT-6b); 7 are against it, 1 found no clear difference and 1 is not informative. Of the 3 rows on explanations, also `Open`, none is consistent with the part, 2 are against it and 1 found no clear difference. The other four have no registered source."

### B-M7. The P-2026-17 finding is misstated

- **Location:** `card.md`, line 978.
- **Present:** "fewer seeded defects found (P-2026-17)".
- **Evidence:** the source (arXiv 2608.21298v1) and the brief (lines 102-105) report about 8% lower F1 with ChatGPT, with overlapping 95% intervals. F1 combines precision and recall. It is not a count of defects found.
- **Replacement:** "a lower F1 score in finding seeded requirement defects, with overlapping intervals (P-2026-17)".

## Non-material points

- **B-N1.** `card.md`, lines 890-892: "the record names who resolved each row". Nothing is resolved at this head, and the record names the tie-break. Fix: "the record names each such row, the label each labeller gave and how it was resolved."
- **B-N2.** `card.md`, about line 1001 (P-2026-13): "and mean responses were longer with a comment" reports model means. Fix: "and estimated mean responses were longer with a comment", as at line 315.
- **B-N3.** Register gap map, REV-1 observation: "for REV-1, a response that follows the content per reviewer at an equal count of changes". The card says this separates only once REV-1's owning task specifies count or content. Fix: add ", which separates the two only once REV-1 specifies whether its demand counts changes or content".
- **B-N4.** Register summary, prose row, "What would change it": it omits a demonstrated benefit. Fix: "A demonstrated benefit from the prose, or time or gaze on the artifact and on the prose, against a condition without prose".
- **B-N5.** `CHANGELOG.md`, lines 5-9: a non-insider cannot read `Open`, `Weak` or the `P-` numbers unaided. Fix: add once, "`Open` means no conclusion yet, `Weak` is the lowest strength a source can have, and P- numbers identify registered sources."
- **B-N6.** The review histories added to the P-2026-12 and P-2026-13 briefs stop at review 3. Fix: add "Review 4 returned `Confirmed` ([report](../../governance/reviews/issue-236-2026-12-28-hum3-briefs-review.md))", after checking its head and model against that report.
- **B-N7.** The PR body and work record still say the review has not been done. Update both with the outcomes of parts A and B.

## Matters for the maintainer

These are not defects of this change. The labelling record already puts the first, second and fourth.

- The mechanism's exposure has two terms, and P-2026-12 counts only on a lenient reading.
- The rules do not say when a contrary result needs the registered comparator (P-2026-12, AI tools).
- One labeller noted that the neighbour "understanding after AI-assisted work without a volume measure" can never give a direction, because the exposure is still required.
- No rule limits what one subgroup among many can do (P-2026-04).

## Originals opened

One `curl -sL` each, stored in `/tmp/rv252-b-scratch/orig`.

| Source | Version | Note |
| --- | --- | --- |
| P-2026-34 | arXiv 2607.05677v1 | |
| P-2026-12 | arXiv 2607.01904v4 | |
| P-2026-31 | arXiv 2611.22793v1 | |
| P-2026-13 | arXiv 2607.08885v1 | |
| P-2026-41 | arXiv 2411.11401v3 | |
| P-2026-39 | arXiv 2403.02491v1 | |
| P-2026-17 | arXiv 2608.21298v1 | |
| P-2026-40 | arXiv 2407.13648v1 | Not the version the brief relies on, so its figures were checked against the brief only |

**Not opened:** P-2026-04 (the proxy refused the host) and the journal version of P-2026-40 (the proxy refused `dl.acm.org`). B-M1 and B-M3 therefore rest on the P-2026-04 brief.

**Numbers:** recomputed by script for the matrix and register counts. `tools/claim_check.py` was run on the briefs of P-2026-12, -13, -31, -34, -39, -41 and -17 as information only, since this change alters no brief finding. I did not work through its unmatched items.

## Limits of this review

- I am `claude-sonnet-5-6`. Other sessions of my model were labeller A and strength rater A, and reviewed several briefs. Other sessions of `claude-opus-5-6` were labeller B and rater B, wrote parts of several briefs and authored this change. All are Claude-family, so this is no model-diversity check.
- The project `CLAUDE.md` and two skill texts were put into my context by the harness. I read nothing under `/home/user` myself.
- Labels, strengths, the labelling record's detail, the passages file and the copies belong to part A. I used them only where a card or record statement depends on them.
- I did not see the maintainer's decision cards. Approvals were checked against the records on #236 and in the repository.

## Independent review record

- **Primary agent or reviewer:** `claude-opus-5-6`, session of #236 (`hypothesis-steward`).
- **Independent reviewer:** `independent-reviewer` subagent, part B.
- **Reviewer model ID and session:** `claude-sonnet-5-6`; subagent of the calling session (`session_01K7YjB1KYFN27bYPXvtxJa3`).
- **Access to the author's notes or session:** None.
- **Flow reviewed:** re-labelling of an existing card after a rule change, with the approved division of the remedy part.
- **Materials independently checked:** as under "What I checked".
- **Originals opened by the reviewer:** as in the table above.
- **Numbers recomputed:** as above.
- **Rivals, predictions and diagnostic conclusions checked:** the six parts' predictions, rivals and falsifiers against the approved entry, and the blocking reasons in card and register.
- **Full-check scope and sampled uses:** the card's new and rewritten text, register, gap map, system-model stale list, all 15 edited briefs' state sentences, records and CHANGELOG; originals sampled for six changed-label rows.
- **Review round:** 1.
- **verification_id confirmed:** none.
- **Model-diversity check:** Model-diversity check unavailable.
- **Outcome:** Corrections required.
- **Discrepancies found:** B-M1 to B-M7; B-N1 to B-N7.
- **Corrections completed:** none (read-only).
- **Human decision required:** none for these corrections; the method questions above are open to the maintainer.
- **Review date:** 2026-12-28.

**Outcome for part B: Corrections required.**
