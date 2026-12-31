# Issue #236, COD-1 labelled again and two briefs corrected: independent review 3

- **Reviewer:** `independent-reviewer` role, `claude-sonnet-5-6` (a Claude-family model). The session that wrote part B of review 1. No access to the author's notes or session.
- **Author:** `claude-opus-5-6`. Rows first written by `claude-opus-5-5` and `claude-fable-5-2`.
- **Finished:** 2026-12-31 11:37 UTC.
- **Reviewed head:** `84c4d052a08590d716f73e96ae74a0fd0a62086b`. **Base of the corrections:** `da838080d5760a64bcd52c87d584fdf6d5da0955`. **Base of the change:** `d21fec3a177834aeddb89648f3c9fd147927eb34`, which is still `main`.
- **Outcome:** Confirmed, for `verification_id` `issue-236-2026-12-31-cod1-briefs-review`. No material finding; three non-material points.

## Scope

The diff `da838080..84c4d052`, without the generated RI file, and what it touches. For everything else this outcome rests on reviews 1 and 2: the labels, strengths, verdicts, coherence lines, both added results and the figure readings (part A of review 1); the card, register, matrix form, brief notes and records as part B of review 1 read them; and review 2's check of the applied points of review 1. I did not open those again.

## Commands and results (at the reviewed head, `PYTHONDONTWRITEBYTECODE=1`)

| Command | Result |
| --- | --- |
| `python3 -m tools.repository_validator` | Repository contract passed |
| `python3 -m tools.evidence_state_check` | Evidence-state integrity passed |
| `python3 tools/hypothesis_register.py check` | built register matches `research/hypotheses/` |
| `python3 tools/repository_intelligence.py ... verify` | fresh |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 471 tests, OK |
| `python3 tools/repository_gate.py ... --base d21fec3a --head HEAD` | exit 1, one issue: the `Verified` transitions of P-2025-01 and P-2026-04 need `independent_review = "Confirmed"`. Expected |
| `git status --short`; `git ls-remote origin refs/heads/main` | clean; `d21fec3` |
| SHA-256 of my report of review 1 and of the filed part B | identical, `b558f93d5fb39790a39f6bdb670be9e70ab2a8236cd0979a8dc2ac4d30877e1c` |
| `git grep` for the terms of the trace, and for `METR` as a word | see item 2 |
| `curl` of arXiv 2607.26375v1, `pdftotext` (SHA-256 `774a575510539b7ca3b7b3e91927eccb67fae537e86a23ea455841c3f5ae5e30`) | Figure 4, Tables 5 and 6, for the added sentence on P-2026-14 |
| A script of mine that searches the tree for the replacement texts of review 1 | see item 4 |

## Findings by item

**1. The points of review 2.** All nine are applied, and the differences named in the record are real and right.

- M1: the brief, *Every use was traced* and row M01-6 carry the reviewer's words. All four briefs that name P-2025-01 are covered; the P-2025-10 line 88 and P-2025-12 line 318 are pointers only.
- M2: rows C04-9 to C04-11 are the reviewer's, with the assessment history added to C04-10 (register line 132). M01-7 names more places and leaves out §5.3; the earlier HUM-3 records give §5.3 to P-2026-14 and "a possible time breakdown" to P-2025-01. The sentence on what the table leaves out is replaced and also names test fixtures and generated files.
- N1 to N3, N5 and N6: applied. N4: applied; the cell keeps the N10 difference, as the record says. N7: `review_rounds = 2` was set in `fdb96be`.
- N2, the facts: Figure 4(b) of the original prints p = 0.45 (d = 0.2) for accuracy on the extension task; Table 6 gives 144.79 against 103.56 lines, which is +39.8% (see N2 below).

**2. The trace.** I found no use of P-2026-04 or P-2025-01 that the named search finds and that is neither in the table nor excluded by its first paragraph. I also looked for `METR` as a word in every other file; the other mentions stand for P-2025-02 or P-2026-03. No file under `protocols/` names either source.

- C04-9: claim and locator agree with the system model; none of its statements rests on the growth of merged pull requests. "Keep" is right.
- C04-10: locations, locator and action are right; the claim cell is shorter than what those places say (N1 below).
- C04-11: right.
- M01-4: right. The dependence notes that the row named before are now in M01-7.
- M01-6: right in every place.
- M01-7: claim, locator, relationship and action agree with *E-PENG*, the independence notes, the two tables, the closing section and HUM-3 card line 506.

**3. New and rewritten sentences.** True and supported, except for the two points of wording in N2 and N3.

- The brief's *Uses* bullet, `COD.md` with the rebuilt appendix, `state.toml`, the work record and the paragraph of the labelling record on P-2026-14 are right. The last agrees with part A: its first table has `no-exposure`, and Figure 4(b) comes after it.
- The account of review 2 agrees with the filed report (head, session, model, outcome, two findings).
- The maintainer's decision (2026-12-31, 11:32 UTC, "Звірити ще раз", for this time) is in the implementation record and the work record. **I could not open the project thread and have not verified it.**
- I read the filed report of review 2 and could not compare it with its original, which I may not read.

**4. Part B of review 1.** The filed file is my report, unaltered. M1 and M2 carry my replacement words exactly. N1 to N3 and N5 to N10 and N13 are applied; N4 is applied in the shorter form that the record names; N11 is in both briefs as one sentence; the N12 checkpoint is in the issue (09:27 UTC, head `da83808`). The dated node text of N3 now says "see above ... and below", which is better than my words.

**5. What no longer fits.** Nothing found in the changed files or in the generated appendix, beyond the points below.

**6. Same-PR final verification: the conditions that can be checked now are met.**

- Registry and both briefs carry `Verified`, `Last verified` 2026-12-31, and the new `verification_id`; the front matter says `independent_review = "Confirmed"`; the review date is the date in the head.
- Every correction is in the head, and every gate that I ran passes, apart from the expected one. The head is level with `main`.
- The trace and one protocol outcome (**No protocol change**) are present.
- Still to come: one record-only commit (this report under `governance/reviews/`, the work record's `independent_review = "Confirmed"`, the regenerated RI); the recheck `git diff --name-only 84c4d052 HEAD` with its result recorded; the gates on the final head; a merge commit while `main` is still `d21fec3`.

This outcome confirms `verification_id` **`issue-236-2026-12-31-cod1-briefs-review`** for P-2026-04 and P-2025-01.

## Material findings

None.

## Non-material points

They do not block. Any edit of them now changes the head, needs a new review, and goes beyond a permission given for this one time. I recommend leaving them as recorded here.

- **N1.** Implementation record, row C04-10. Register lines 446 to 455 and 705 also say that activity and completion patterns converge with NBER and that review-process coverage is added, without a measured common mechanism. The claim cell names only identity and the COD-1 row. Fix: claim "Identity of the study and edition; activity and completion patterns that agree with P-2026-01, with added review-process coverage and no measured common mechanism; the row of COD-1 has results in both directions"; locator "Figures 3, 4 and 7, pp. 51–55; §4.3, p. 31; identity"; relationship "Direct and synthesis". "Keep" stays.
- **N2.** Implementation record, first matter for the maintainer: "while the files still differ in lines (+39.8%, initial code included)". Tables 5 and 6 compare the JavaScript file only. Fix: "while the JavaScript files still differ in lines". The words are review 2's.
- **N3.** Implementation record, account of review 2: "the brief of P-2025-01 says that ... name it", "the trace above leaves out uses". On the corrected tree neither is so. Fix: "said", "named", "left out".

## Matters for the maintainer

- `review_rounds` in `research/hypotheses/COD-1/state.toml` is 2, which is right on this head. A record-only commit cannot raise it for this third reading, so after the merge the field will be one short unless a later change sets it.
- The two matters that the implementation record already puts to you (the code of P-2026-14; H0-A and H0-B) are unchanged.

## Limits

- I am a Claude-family model; other sessions of my model were labeller A, rater A and the reviewer of review 2 and part A. Part of what I checked is the application of my own words.
- The project thread was not opened. A background note given to me when I started says that the option was chosen; its author is not established, and I do not count it.
- The search for uses was by the named terms, IDs and `METR`. A paraphrase with none of them can be missed.
- I opened one original, for one added sentence. The rest of the source readings rest on reviews 1 and 2.
- There is no pull request for this branch yet, so I saw no CI run, PR body or merge tree. I reviewed no later commit.
- The last checkpoint that I saw on #236 is that of 09:27 UTC; review 2 and the decision are recorded in the tree, not there.
- Model-diversity check unavailable.

## Independent review

- Primary agent or reviewer: session of #236, `claude-opus-5-6`
- Independent reviewer: `independent-reviewer` role, review 3
- Reviewer model ID and session: `claude-sonnet-5-6`; the subagent session that wrote part B of review 1
- Access to the author's notes or session: None
- Flow reviewed: the corrections after review 2; Flow D with same-PR final verification for P-2026-04 and P-2025-01
- Materials independently checked: the diff `da838080..84c4d052`, the reports of review 1 part B and review 2, the parts of part A cited above, the trace against a search of the tree, the comments on #236
- Originals opened by the reviewer (exact version and location; unopened originals): arXiv 2607.26375v1, `https://arxiv.org/pdf/2607.26375v1`. P-2026-04 and P-2025-01 originals not opened again: no correction changes a statement of their findings
- Numbers recomputed (script or method; where not possible, why): 144.79 / 103.56 = 1.398 and 124.89 / 83.08 = 1.503, by hand; p = 0.45 read from Figure 4(b)
- Applicable rival selection, predictions/results and diagnostic conclusions checked: not touched by the corrections
- Full-check scope (load-bearing uses, changed rows and verdicts) and sampled uses by location: every changed sentence; trace rows C04-9 to C04-11 and M01-4, M01-6, M01-7 place by place; no matrix row or verdict changed
- Review round (1, 2, or maintainer decision after two): maintainer decision after two
- verification_id confirmed by this review, when it confirms a Verified state: `issue-236-2026-12-31-cod1-briefs-review`
- Model-diversity check for the cluster, when applicable: Model-diversity check unavailable
- Outcome: Confirmed
- Discrepancies found: N1 to N3, non-material
- Corrections completed: none (read-only review)
- Human decision required: none from this review beyond the matters above
- Review date: 2026-12-31

## Outcome

**Confirmed.**
