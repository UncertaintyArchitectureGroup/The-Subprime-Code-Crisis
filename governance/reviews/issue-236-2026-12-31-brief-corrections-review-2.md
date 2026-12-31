# Issue #236, eight briefs corrected: independent review 2

- **Reviewer:** independent reviewer (role `independent-reviewer`), a Claude-family model, `claude-sonnet-5-6`, a subagent session.
- **Author:** `claude-opus-5-6` (the change and its records). Matrix rows first written by `claude-opus-5-5` and `claude-fable-5-2`.
- **Finished:** 2026-12-31 13:12:22 UTC
- **Reviewed head:** `f37dd811e51a3690325061fe0a1c9bec2202e445` (worktree `/tmp/rv257-3`, clean before and after). **Base:** `7b06ab44968d813a244b45a6cdb47f2bb89c25f4`. Corrections read: `f46eae0..f37dd81`.
- **Outcome:** Corrections required (M1, M2). This is the second `Corrections required` on this change (see *Matters for the maintainer*, 1).

## Start-of-work declaration

Role: `independent-reviewer`. Repository `UncertaintyArchitectureGroup/The-Subprime-Code-Crisis`; issue #236 step 6; live plan #143; Flow D with same-PR final verification; read-only. Source IDs: P-2025-11, P-2026-03, P-2025-10, P-2026-01, P-2026-10, P-2023-03, P-2026-15, P-2026-14. A substantive-change discussion is not triggered by this review.

Read in full: `AGENTS.md`, the role file, skills `independent-review` and `validator-pitfalls`, `governance/independent-review.md`, `governance/status-model.md`, `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`, the COD-1 pre-registration record, both reports of review 1, in `governance/hypothesis-evaluation.md` the sections *Consistent and Not informative* (with *Coherence line*), *Source strength rubric* and *Derived verdicts*, the P-2026-14 brief, the labelling record, the implementation record and the work record. `DOCTRINE.md`, `GLOSSARY.md` and `evidence/README.md` were read after the checks, which departs from the reading order.

The P-2025-10 brief was read in full too.

Read in part: of the other six briefs only what the diffs show; `evidence/SOURCES.md` (the changed rows); the #208 rating record (opening sections and every line that names P-2026-14); the card, register, CHANGELOG and memory entries through their diffs and searches; `governance/templates.md` (the review record).

## Commands and results

`PYTHONDONTWRITEBYTECODE=1`, at the head.

| Command | Result |
| --- | --- |
| `python3 -m tools.repository_validator` | passed |
| `python3 -m tools.evidence_state_check` | passed |
| `python3 tools/hypothesis_register.py check` | register matches |
| RI `verify` | fresh |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 471 tests, OK |
| `tools/repository_gate.py ... --base 7b06ab44...` | one failure, the expected one (eight `Verified` transitions need `Confirmed`) |
| `tools/claim_check.py`, `pdftotext -raw` text | P-2026-14: 2 quotes and 13 numbers not found (SHA-256 `bfb687ed...`); P-2025-10: 6 and 20 (`b9582993...`); P-2026-01: 1 and 36 (`6ccde897...`). The misses on the changed lines are figure reads, checked from the drawings. The other misses were not traced again; review 1 reports on them |
| Own scripts `scripts/fig4.py`, `scripts/calc.py` under `/tmp/rv257-3-scratch` (`python3 -I`) | Figure 4 coordinates; ratios and the starter threshold |

E7 was not run for the five briefs that the corrections did not touch.

Originals opened (SHA-256 prefix): Balepur arXiv 2607.26375v1 (`774a5755`), DORA 2025 v. 2025.2 (`b403c537`), NBER w35275 September 2026 (`a11c3c74`, equal to the brief's). The other five were not opened in this review.

## What I checked and found

### 1. The points of review 1

| Point | Settled? |
| --- | --- |
| A M1; A M3; A M4 | Yes |
| A M2 (with B N6) | No: one more place in the DORA brief (M1) |
| B M1 (with A N3) | Yes: card, brief (row and derived calculations), labelling record, implementation record, CHANGELOG, handoff |
| B M2 | Yes; no present "no person accepts" sentence is left (the one left is quoted as history) |
| B M3 | Yes, with N2 |
| B M4 | Yes, with the fix of M1 and N5 |
| B M5 | Yes; see item 2 and matter 2 |
| A N1, N2, N5; B N1 to N5, N7 | Yes, with N7 |
| A N4 | Yes, with N3 |
| A N6 | No: the record says it was done and it was not (M2) |
| B N6 | Done by another route than asked; the difference is not stated (N5) |

The other stated differences from the reviewers' words are right.

### 2. Truth of the corrected sentences

- **Starter files:** right (§3.2: "HTML/CSS/JS starter files"; the source gives no length). The judge prompt names a starter `renderBoard()`.
- **Threshold:** right. 31.9 lines from the three-decimal means, 31.3 from 0.95 and 0.55. The chatbot whisker of initial accuracy reaches 0.0, so nothing suggests that the starter files alone meet a rule.
- **Acceptance of edits; two authors' scoring:** right (§3.2: diffs users "can accept/reject"; ten and ten users, 98% of rules, kappa 0.96 with Author A).
- **Code reasoning mean:** right. The circle in Figure 4(d) gives 0.6852; Table 7's two types average 0.6855. All other Figure 4 means read the same as the brief.
- **Figure 9:** right (total effect 0.038, SE 0.103).
- **Intervals beside higher throughput:** right where added (Figure 28: about -0.001 to 0.059); one use lacks it (M1).
- **Docker:** right. Appendix E.3: "Docker itself likely has a positive productivity effect"; Table OA-10 values agree. See N7 for the order of the card's sentences.
- **#208, rubric and verdict:** that the first-task reading was rated `Weak`, that direct fit would give `Moderate` under rule 2 (randomised, no major concern, p and d without an interval) and that the verdict would then have to be derived again are right. N2 and N3 on two compressions.
- **Approval statement:** it claims no approval and says so plainly. Whether `AGENTS.md` asked for approval before the card text was written is for the maintainer (matter 2).

### 3. What the corrections broke

M2 and N1 arise in text the corrections wrote; N4 and N6 are compressions in the records. Front matters, top sections, registry rows and the work record agree with each other and with `status-model.md` for a same-PR head before confirmation. The trace has its column and its new row. I found no location in it with a wrong action; D-4 is one place short (M1). The other locations of the trace that the corrections did not touch rest on review 1.

### 4. The eight sources

- P-2025-11, P-2026-03, P-2026-10, P-2023-03, P-2026-15: the corrections do not touch their briefs; review 1's confirmations stand.
- P-2026-01, P-2026-14: the new sentences agree with the originals; the confirmations stand.
- P-2025-10: the intervals stand. The brief is not yet complete on its own uses (M1).

## Material findings

### M1. The DORA brief still has one use of higher throughput without the interval, and calls it "activity"

`evidence/primary/2025-dora-ai-assisted-development.md`, lines 245 to 247. Present:

```
**Source hypothesis comparison.** The same pattern (activity up, instability up)
is predicted by H0-B and by ALT-2 (early instability while teams adapt); a
cross-sectional survey cannot tell them apart.
```

Evidence: the source measures no coding activity (the Code card: "without an activity measure"). The nearest result is delivery throughput ("how many changes can move through the system"), whose interval in Figure 28 includes zero. If "activity" were meant as individual effectiveness, the word is still wrong: that is a self-reported outcome, not a count of activity. So the bullet *Added* (lines 24 to 25, "also where this brief itself uses higher throughput") and the implementation record's "Four places" are not complete. Neither part of review 1 named this place.

Replacement:

```
**Source hypothesis comparison.** The same pattern (higher instability beside a
throughput that the report's text gives as higher, with an 89% interval in Figure 28
that includes zero; no measure of coding activity) is predicted by H0-B and by
ALT-2 (early instability while teams adapt); a cross-sectional survey cannot tell
them apart.
```

Apply also:
- Brief, lines 31 to 32: "this brief's repository interpretation and its H0-A, H0-B and ALT-2 rows" to "this brief's repository interpretation, its H0-A, H0-B and ALT-2 rows and its source hypothesis comparison".
- Implementation record, line 56 (D-4): "(repository interpretation; rows for H0-A, H0-B and ALT-2)" to "(repository interpretation; rows for H0-A, H0-B and ALT-2; source hypothesis comparison)".
- Line 81: "Four places in that brief ... its rows for H0-A, H0-B and ALT-2 and its repository interpretation." to "Five places in that brief ... its rows for H0-A, H0-B and ALT-2, its repository interpretation and its source hypothesis comparison."
- Line 97: "Eight places of the brief and the registry row" to "Nine places of the brief and the registry row".

### M2. The record says the work record names the reports the verification event covers; it does not

`governance/reviews/issue-236-2026-12-31-brief-corrections-implementation.md`, line 107. Present: "| A, N6: the event is not the name of a report | The work record names the reports that the event covers | |".

Evidence: `governance/work-records/2026-12-31-issue-236-brief-corrections.toml` does not mention the event `issue-236-2026-12-31-brief-corrections-review`. Its only comment (line 5) names the two parts of review 1 at head `f46eae0`, both `Corrections required`; the event covers no confirmation by them. So the statement is false and A N6 is open.

Fix: keep the row, and add after line 5 of the work record:

```
# The verification_id issue-236-2026-12-31-brief-corrections-review covers the reports governance/reviews/issue-236-2026-12-31-brief-corrections-review-<n>[-part-<x>].md, among them the one that confirms the head.
```

Rebuild RI. This has to be in the head that is reviewed, not in the record-only commit.

## Non-material points

- **N1.** Labelling record, line 42. The list of passages changed after the copies were made leaves out the added sentences on the two authors' scoring (98%, kappa 0.96), which bear on the first of the three readings. Present: "the sentence on acceptance, the sentence on standard errors". Fix: "the sentence on acceptance, the added sentences on the two authors' scoring, the sentence on standard errors".
- **N2.** "Rated `Weak` in #208" is half of it: rater C and a discarded rater A session gave `Weak`; the two raters of record gave a conditional `Moderate` on the extension result. Labelling record, line 36. Present: "was rated `Weak`." Fix: "was rated `Weak` by rater C and by a rater A session that was discarded; the two raters of record rated the row on the extension result." Implementation record, line 82. Present: "the row was rated `Weak` in #208". Fix: "rater C and a discarded rater A session rated the row `Weak` in #208".
- **N3.** Labelling record, line 12. The note of 2026-12-20 speaks of the "±" values of Table 7; the rest of Table 7 is in the brief. Present: "once Table 7 and Figures 4 to 7 are recorded". Fix: "once the \"±\" values of Table 7 and Figures 4 to 7 are recorded".
- **N4.** `CHANGELOG.md`, line 6. Only two of the source's rows were labelled (REV-1 and REV-2 were not). Present: "Two models labelled the rows of this source again". Fix: "Two models labelled two of its rows again (in COD-1 and HUM-3)".
- **N5.** Implementation record, line 105. B N6 asked for the registry row in trace row D-2; it stands in D-4. Present in the difference cell: "B, N1: A's sentence on Docker is used, with B's last sentence". Fix: append "; B, N6: the registry row stands in D-4 and not in D-2, because it is changed".
- **N6.** Implementation record, line 92 paragraph. Part A asks whether the `Moderate` is rated again, and part B that the open questions can move a verdict. Present: "Both labels are confirmed, and no strength or verdict is in question." Fix: "Both labels are confirmed, and neither part asks for a change of a strength or a verdict in this change; what each leaves open goes to the maintainer."
- **N7.** `research/hypotheses/nodes/COD.md`, lines 249 to 251. "So" follows the authors' remark on Docker's productivity, from which the conclusion does not follow. Present: "They also say that Docker itself likely has a positive productivity effect (Appendix E.3). So such a gap can appear without AI." Fix: "They also say that Docker itself likely has a positive productivity effect (Appendix E.3). It is still not an AI tool, so such a gap can appear without AI." Rebuild the register and RI.

## Matters for the maintainer

1. **Round limit.** Review 1 (two parts) and this review are two `Corrections required` outcomes. Under `governance/independent-review.md` the author does not start a third round alone: the maintainer decides to correct, accept with a recorded limit, or stop. An acceptance is not `Confirmed` and permits no `Verified` transition, so the eight sources could then not merge as `Verified`. M1 and M2 are small and local; my advice is to correct them and have the corrections read.
2. **Approval of the card text.** The record states that none was asked and offers acceptance at merge. The approval gate of `AGENTS.md` speaks of approval before a change that may alter evidence interpretation; the lifecycle rule allows routine corrections inside an approved issue. I could not check what step 6 of #236 covers. Acceptance, if given, should be recorded before merge.
3. **The extension pair.** The implementation record says that with all three readings decided so the row would be material. The approved record does not say how the extension pair (ratio 0.44, both groups with the chatbot) would then count, and whether the row would be `Weakens` or `mixed-results` (part B, matter 2). Decide it with the three questions.
4. The matters of review 1 stay: whether the COD-1 `Moderate` is rated again, and the older words in the registry *Source* cell of P-2026-14.

## Limits of this review

- I am a Claude-family model. Labeller A and both reviewers of review 1 are other sessions of my model; labeller B and the author are `claude-opus-5-6`. This is not a model-diversity check.
- Everything outside the corrections and what they touch rests on review 1, including the two labels, the five briefs not touched, the trace locations not changed, the Faros, METR, Gardella, Kazemitabaar and Bergh originals, and the labelling copies and hashes. I did not label the two rows again.
- Not checked: the GitHub issues, the project thread message of 12:37 UTC, the scope approval of #236, any session files.
- Figure values are my reads of drawing coordinates.
- Originals were used as supplied; nothing was downloaded.
- The harness loaded two skills and the project instructions from `/home/user`; I opened no file there. In the output directory I counted the files and read none.

## Independent review

- Primary agent or reviewer: `claude-opus-5-6` (hypothesis-steward session of #236)
- Independent reviewer: subagent in role `independent-reviewer`
- Reviewer model ID and session: `claude-sonnet-5-6`; its own session ID was not given to it
- Access to the author's notes or session: None
- Flow reviewed: D with same-PR final verification
- Materials independently checked: see *What I checked and found*
- Originals opened by the reviewer: Balepur arXiv v1, DORA 2025 v. 2025.2, NBER w35275 September 2026 (supplied copies); not opened: P-2025-11, P-2026-03, P-2026-10, P-2023-03, P-2026-15
- Numbers recomputed: Figure 4 means from coordinates, ratios and starter threshold by script; Figure 28 by the rendered page; Table OA-10 and Figure 9 by reading
- Applicable rival selection, predictions/results and diagnostic conclusions checked: the H0-B and ALT-2 comparison of the DORA brief (M1); ALT-5 wording beside the placebo
- Full-check scope and sampled uses: every passage changed in `f46eae0..f37dd81` outside the filed review reports and generated files; no separate sample beyond the corrections
- Review round: 2
- verification_id confirmed by this review: none
- Model-diversity check: Model-diversity check unavailable
- Outcome: Corrections required
- Discrepancies found: M1, M2, N1 to N7
- Corrections completed: none
- Human decision required: yes (matter 1)
- Review date: 2026-12-31

## Outcome

**Corrections required**
