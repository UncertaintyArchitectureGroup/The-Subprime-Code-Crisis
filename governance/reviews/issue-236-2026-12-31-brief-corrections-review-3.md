# Issue #236, eight briefs corrected: independent review 3

- **Reviewer:** independent reviewer (role `independent-reviewer`), a Claude-family model, `claude-sonnet-5-6`, a subagent session.
- **Author:** `claude-opus-5-6` (the change and its records). Matrix rows first written by `claude-opus-5-5` and `claude-fable-5-2`.
- **Finished:** 2026-12-31 13:26:08 UTC
- **Reviewed head:** `ddeab09be960c5bb66334454be32ff56c109c36a` (worktree `/tmp/rv257-4`, clean before and after). **Base:** `7b06ab44968d813a244b45a6cdb47f2bb89c25f4`. Corrections read: `f37dd81..ddeab09`.
- **Outcome:** Confirmed. No material finding; two non-material points (N1, N2).

## Start-of-work declaration

Role: `independent-reviewer`. Repository `UncertaintyArchitectureGroup/The-Subprime-Code-Crisis`; issue #236 step 6; live plan #143; Flow D with same-PR final verification; read-only. Source IDs: P-2025-11, P-2026-03, P-2025-10, P-2026-01, P-2026-10, P-2023-03, P-2026-15, P-2026-14. The content synchronization assessment is the author's and was checked only where the corrections touch it. This review raises no substantive-change discussion.

Read in full: `AGENTS.md`, the role file, skill `independent-review` (and `validator-pitfalls` as the harness gave it), `governance/independent-review.md`, `governance/status-model.md`, `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`; in `governance/hypothesis-evaluation.md` the sections *Consistent and Not informative* (with its subsections up to *Occurrence parts*), *Source strength rubric* and *Derived verdicts*; the COD-1 pre-registration record; the reports of review 1 (parts A and B) and review 2; the P-2025-10 brief; the implementation record; the work record; the diff `f37dd81..ddeab09` except the filed review 2 (read separately) and the generated inventory.

Read in part: the labelling record of P-2026-14; the #208 rating record (opening sections, resolutions, limits and the lines that name P-2026-14); the Code node, CHANGELOG and memory (the parts on this change and on COD-1); the registry rows; the briefs of P-2026-01 and P-2026-14 (changed and searched passages); the front matters of the eight briefs.

Scope: the corrections and what they touch. Everything else rests on reviews 1 and 2.

## Commands and results

At the head, `PYTHONDONTWRITEBYTECODE=1`.

| Command | Result |
| --- | --- |
| `python3 -m tools.repository_validator` | "Repository contract passed." |
| `python3 -m tools.evidence_state_check` | "Evidence-state integrity passed." |
| `python3 tools/hypothesis_register.py check` | register matches `research/hypotheses/` |
| RI `verify` | fresh |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 471 tests, OK |
| `tools/repository_gate.py ... --base 7b06ab44...` | one failure, the expected one: eight `Verified` transitions need `independent_review = "Confirmed"` |

E7, `tools/claim_check.py` against `pdftotext -raw` copies:

| Brief | Text SHA-256 | Quotes found / not found | Numbers found / not found |
| --- | --- | --- | --- |
| P-2025-10 | `b9582993...` | 20 / 6 | 65 / 20 |
| P-2026-01 | `6ccde897...` | 0 / 1 | 193 / 36 |
| P-2026-14 | `bfb687ed...` | 31 / 2 | 168 / 13 |

The corrections since review 2 add no quotation and no number to these briefs that needed a new read beyond those below. I did not trace the other misses again. E7 for the other five briefs: not checked, because their briefs did not change.

Originals used (supplied copies, copied to `/tmp/rv257-4-scratch/orig`, SHA-256 prefix): DORA 2025 v. 2025.2 (`b403c537`): p. 38 rendered, Figure 28, pp. 55-59 and text searches; NBER w35275 September 2026 (`a11c3c74`): Appendix E.3 and Table OA-10; Balepur arXiv 2607.26375v1 (`774a5755`): text searches for the starter files, the acceptance of edits, the two authors' scoring and Table 7. My scripts are in `/tmp/rv257-4-scratch/scripts`.

## What I checked and found

### 1. The points of review 2

| Point | Settled? |
| --- | --- |
| M1 | Yes. The comparison paragraph, the bullet on uses, trace row D-4 and both counts follow. I read the whole brief and the registry row: every other use of higher throughput gives the interval, or quotes the report's text as the report's (*Directly observed findings*, where the interval follows; the p. 42 quotations). I found no further word for activity that the source did not measure; see N1 on the new wording |
| M2 | Yes. Line 6 of the work record names the report files by pattern, so the row "A, N6" of the implementation record is now true |
| N1 to N6 | Yes, in the reviewer's words at each place named. N2: see N2 below |
| N7 | Yes, in the card and in the built register; RI is fresh |

The implementation record states no difference from review 2's words. I compared the replacement texts and found none that it should state.

### 2. Truth of the corrected sentences

- **Figure 28:** the drawn line of delivery throughput starts just left of 0.00 and ends near 0.059; the text on the same page says "Higher levels of software delivery throughput". The new comparison paragraph agrees. None of the ten outcomes of the figure measures coding activity (N1).
- **Docker:** Appendix E.3 says that Docker "likely has a positive productivity effect" and calls it an upper bound. Table OA-10: PRs 13.6 (1.2), releases -5.3 (2.6), commits 6.6 (1.4), lines changed -82.5. The reordered sentences of the card now follow from each other. The same reading in the P-2026-01 brief, marked as a repository reading, agrees.
- **#208:** rater C and the discarded rater A session gave `Weak` on the first-task reading, with a neighbouring fit. The replacement rater A session and rater B gave `Moderate` on the condition that the row relies on the extension result. The new sentences agree with this (N2 on one term).
- **Note of 2026-12-20:** the record says Table 7 "±" values and Figures 4-7; the labelling record now says the same.
- **Passages changed after the copies:** the diff `f13de58..ddeab09` of the P-2026-14 brief holds the passages that the record lists and no other change of substance.
- **CHANGELOG:** "two of its rows ... (in COD-1 and HUM-3)" is right.
- **"Both labels are confirmed, and neither part asks for a change ...":** right for parts A and B.
- **The paragraph on review 2 and the work record:** they agree with each other and with the round limit. The decision card itself I could not see (limits).

### 3. What the corrections broke

Nothing found. No present sentence of the briefs, the card, the records, the CHANGELOG, `governance/memory.md` or the work record contradicts a corrected one. The eight front matters and the eight registry rows agree (`Reviewed brief`, `Verified`, 2026-12-31; the same `verification_id`; `Confirmed` as the proposed value), as `status-model.md` asks of a same-PR head. The work record says `Corrections required`, the last outcome before this one.

### 4. The eight sources

In `evidence/`, the corrections touch only the P-2025-10 brief. The registry did not change after review 2. The confirmations of reviews 1 and 2 for P-2025-11, P-2026-03, P-2026-01, P-2026-10, P-2023-03, P-2026-15 and P-2026-14 still hold. For P-2025-10, the point that review 2 left open (M1) is closed.

## Material findings

None.

## Non-material points

Under the same-PR rule only the record-only commit may follow this review. These two points therefore go to a next change of the files, or the head is changed and reviewed again. Neither is needed for this confirmation.

- **N1.** `evidence/primary/2025-dora-ai-assisted-development.md`, lines 246-247. Present: "that includes zero; no measure of coding activity) is predicted by H0-B and by". The report does hold two self-reported items on activity, version-control commit frequency (p. 56; Figure 38, p. 57) and lines of code in the most recent change (p. 58; Figures 40-42, p. 59), as moderators of AI's association, outside the pages that the brief read. It gives no estimate of AI adoption's association with either that I found, so the comparison is not changed. Exact text: "that includes zero; no outcome that measures coding activity) is predicted by H0-B and by". The Code node's "P-2025-10 has no measure of activity" is older text of a merged change and reads the same way.
- **N2.** `governance/reviews/issue-236-2026-12-31-p-2026-14-labelling.md`, line 36. Present: "the two raters of record rated the row on the extension result." The #208 record uses "of record" for raters A and B, and also says that the pair which meets E6 is A and C, of whom C is named just before as giving `Weak`. A reader can take the two statements to concern different pairs. Exact text: "raters A and B, whose tables that record calls the tables of record, gave `Moderate` on the condition that the row relies on the extension result."

## Matters for the maintainer

1. **Text of the card and the briefs.** The records state that no approval of its own was asked and that the text is for the maintainer to accept or reject at merge. An acceptance should be recorded before merge. The choice on the round is not such an acceptance.
2. **The extension pair.** The implementation record, the labelling record and the card treat the first-task result as the one that would count if all three readings were decided so. The approved record does not say how the extension pair (ratio 0.44, both groups on the chatbot in that task) would then count. My reading of *The conditions compared* is that it gives no direction, because the two arms do not differ in the tool in that task; with another reading the row could be `mixed-results`. Decide this with the three questions (raised by review 1 part B and by review 2).
3. The other matters of review 1 stay open: whether the COD-1 `Moderate` of P-2026-14 is rated again, the older words in its registry *Source* cell, and Figure 6 of P-2026-14 against the sentence of its §4.3.
4. **Models.** Reviews 1, 2 and 3 all ran on `claude-sonnet-5-6`, which is another model than the author's. If the choice of 13:21 UTC meant a model other than that of the earlier reviews, this review does not meet it.

## Limits of this review

- I am a Claude-family model. Labeller A, both reviewers of review 1 and the reviewer of review 2 are other sessions of my model; labeller B and the author are `claude-opus-5-6`; the reviewers of the earlier change were also sessions of my model. This is not a model-diversity check.
- Everything outside the corrections and what they touch rests on reviews 1 and 2, including the two labels, the five briefs not touched since review 1, the unchanged trace rows, Figure 4 and the labelling copies and hashes. I did not label any row.
- Not checked: the decision card, its wording and time; whether the remaining findings and both positions were put to the maintainer as the round limit describes; the message of 12:37 UTC; the GitHub issues; the scope approval of #236; whether the filed review 2 equals the report as returned.
- `origin/main` in the worktree is the stated base; I did not fetch, so I did not check the live `main`. Recheck before merge that the head is up to date with it.
- The Faros, METR, Gardella, Kazemitabaar and Bergh originals were not opened in this review.
- The harness loaded project instructions and two skills from `/home/user`; I opened no file there. In the output directory I counted the files and read none. I read one saved copy of my own command output.

## Independent review

- Primary agent or reviewer: `claude-opus-5-6` (hypothesis-steward session of #236)
- Independent reviewer: subagent in role `independent-reviewer`
- Reviewer model ID and session: `claude-sonnet-5-6`; its own session ID was not given to it
- Access to the author's notes or session: None
- Flow reviewed: D with same-PR final verification
- Materials independently checked: see *What I checked and found*
- Originals opened by the reviewer: DORA 2025 v. 2025.2, NBER w35275 September 2026, Balepur arXiv 2607.26375v1 (supplied copies); not opened: P-2025-11, P-2026-03, P-2026-10, P-2023-03, P-2026-15
- Numbers recomputed: none newly computed by script; Figure 28 checked on the rendered page, Table OA-10 and the #208 values by reading, because the corrections add no new calculation
- Applicable rival selection, predictions/results and diagnostic conclusions checked: the H0-B and ALT-2 comparison of the DORA brief; the card's Docker reading beside ALT-3 and ALT-5
- Full-check scope (load-bearing uses, changed rows and verdicts) and sampled uses by location: every passage changed in `f37dd81..ddeab09` outside the filed report and generated files; the whole P-2025-10 brief for M1; no matrix row or verdict changed; no separate sample beyond the corrections
- Review round: 3, by the maintainer's decision after two `Corrections required`, as the implementation record states it
- verification_id confirmed by this review: `issue-236-2026-12-31-brief-corrections-review`, for head `ddeab09be960c5bb66334454be32ff56c109c36a`, with `Verified` and `Last verified` 2026-12-31 for P-2025-11, P-2026-03, P-2025-10, P-2026-01, P-2026-10, P-2023-03, P-2026-15 and P-2026-14
- Model-diversity check for the cluster: Model-diversity check unavailable
- Outcome: Confirmed
- Discrepancies found: N1, N2 (non-material)
- Corrections completed: none (read-only)
- Human decision required: none for this confirmation; see *Matters for the maintainer*
- Review date: 2026-12-31

The confirmation holds only if the sole later commit is the record-only one (this report under `governance/reviews/`, the work record's `independent_review` value and the regenerated Repository Intelligence), the diff from `ddeab09` to the final head holds nothing else, every required check passes on that head, and the pull request is merged with a merge commit. There is no pull request yet.

## Outcome

**Confirmed**
