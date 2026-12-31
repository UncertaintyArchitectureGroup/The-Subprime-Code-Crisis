# Issue #236, COD-1 labelled again and two briefs corrected: independent review 6

- **Reviewer:** independent-reviewer role, `claude-sonnet-5-6`, a Claude-family model, in a session that did not write the change.
- **Author:** `claude-opus-5-6` (the change and its records). Rows as first written: `claude-opus-5-5` and `claude-fable-5-2`.
- **Finished:** 2026-12-31 12:15 UTC
- **Head:** `0ad63cab03559112d27ff169d164e251b4ceae07`. **Base:** `main` `d21fec3a177834aeddb89648f3c9fd147927eb34`.
- **Limit on independence:** other sessions of my model were reviewers 1 to 5, labeller A and strength rater A. I share their likely blind spots. This is not a model-diversity check.

## Start-of-work declaration

Role: independent-reviewer. Issue #236, step 6, PR #256. Flow under review: re-labelling of both COD-1 matrices and the Flow D corrections; this session checks only the two P-2026-01 rows (full check against the original) and the commits after `84c4d052`. Source ID in scope: P-2026-01. Integration check of its COD-1 use; no content change by me, so no content synchronization assessment. Read in full: `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`, the role file, the `independent-review` skill, `governance/independent-review.md`; the named sections of `governance/hypothesis-evaluation.md`; the pre-registration record without its last entry (step 1). Read in part, after step 1: `evidence/SOURCES.md` (the P-2026-01 row), the brief, the register, `nodes/COD.md`, the labelling and rating records and reports.

## Original

NBER Working Paper 35275, revised September 2026, 134 pages, SHA-256 `a11c3c7442a4299b54654ba303e791c92166e807d2b6e4f12af50087ee713711`. It equals the hash that the brief pins. I read the main text, the appendices on samples, outcomes (C.4), estimation (D.2 to D.6) and robustness (E), Tables OA-1 to OA-12 as far as they bear, and rendered Figure 10 and Figures OA-5, OA-10 to OA-13. Page numbers below are printed pages unless marked PDF.

## Step 1 labels, as written

Written 2026-12-31 12:11:31 UTC, from the original (SHA-256 a11c3c74...37ee713711 as computed) and the pre-registration record without its final entry. No matrix, brief, node, register, labelling record or review of the change had been opened.

#### COD-1 (correct accepted useful change)

Label: `Consistent`, reason `ALT-3, ALT-5, neighbour`.

Deciding passages:
- Abstract: "These gains, however, attenuate sharply across the production hierarchy: the 240% cumulative effect falls to 80% for the number of projects, and to 30% for actual releases."
- Section 6.1, Table 6 (p. 33), weeks 21-30: PRs created / releases are 18.3 / 9.0 (autocomplete), 86.0 / 19.8 (sync), 178.9 / 39.4 (Claude Code), 65.5 / 17.3 (GitHub Sync), 61.2 / 5.2 (Codex sync). No release effect for async tools.
- Appendix C.4.8 (p. OA-28): the release outcome counts, among repositories the developer touched in the last twelve weeks, those with at least one release created that week. It uses only repository and creation date.
- Section 6.2 (p. 36): under experimentation developers "may simply be choosing among equally good alternatives". Appendix D.4 (p. OA-41): "calendar-time shocks are not differenced out".

Measures. Coding activity: lines changed, added, deleted; files touched; commits (human, agent); PRs created; repositories touched; branches created and deleted. Correct, accepted useful change: no direct measure (correctness, acceptance and completed work are not measured). Neighbour: releases. Merged PRs appear only as a platform-wide monthly series (Figure 10(b), p. 42) with no commits, opened PRs or lines of the same sample and no adoption contrast, so it gives no pair. Quality-side readings that are not an outcome: bug-fix share of commits stable (Figure OA-16), no fall in commit size (Table 7), comment share not rising. Marketplace app counts and usage (section 7.2) are not tied to adoption of a developer and have no activity side.

Pairs (ratios in the script table below): releases / PRs created is 0.49, 0.23, 0.22, 0.26, 0.08 in Table 6. Robustness samples: 0.44, 0.21, 0.22, 0.25, -0.07 (OA-7 panel A); 0.33, 0.18, 0.19, 0.20, 0.11 (panel B); 0.71, 0.31, 0.28, 0.28, 0.17 (OA-8 panel A); 0.24 (OA-9, sync). No pair reaches nine tenths; none goes the other way. Every ratio is below nine tenths.

Difference tested: no. Each growth has a standard error; no test of release growth against activity growth is printed. The autocomplete (9.0, SE 5.0) and Codex sync (5.2, SE 5.5) release effects are by themselves not distinguishable from zero. The activity rises are detected, so point estimates give the direction.

Other explanations in the source: scope (lines per commit +33% / +67%, files per commit +6% / +22%, Table 7; median lines per release 5.21k to 13.42k over 2021-2026) judged to explain "only a small fraction"; experimentation (deletions, branches, abandoned repositories) judged to explain most; verbosity ruled out; selection and activity bias addressed by matching, flat pre-trends, non-AI placebos; adoption timing and calendar time remain (cross-tool differences "could partly reflect who adopts"). Release definition: see C.4.8; release batching is not tested directly.

Strongest alternative: `Supports`, on the ground that the paper tests scope and selection. Not chosen: the record makes releases a neighbour, so `neighbour` blocks in any case; the paper's own explanation (exploration) is one ALT-3 names; and adopter selection and calendar-time change are not removed by a matched design with controls one year earlier.

#### COD-1 (activity versus delivery output)

Label: `Consistent`, reason `ALT-3, ALT-5`.

Deciding passages: as above; here releases are the direct measure. Section 6.1: "smaller still for repositories and releases". Introduction: "ship only modestly more software".

Measures. Coding activity: commits and PRs created (compared here), lines. Later-stage output: releases (repository releases). No resolved issues. Merged PRs are on neither side.

Pairs: the same as above. All in the predicted direction, none reverses, no test of the difference.

Strongest alternative: `Supports`. The paper tries to remove rivals (scope measures, pre-trends, placebos) and the gap does not close. Not chosen: the scope check is partial (release batching untested, release size only as a calendar trend over adopters' repositories, not an adoption contrast), "useful exploration" is affirmed rather than removed, and selection into adoption plus calendar time remain. The record says ALT-3 and ALT-5 remain rivals of this part.

Script output for the pairs (weeks 21-30, per cent; `scripts/ratios.py` in my scratch directory):

```
T6 Autocomplete (p.33)             rel=    9.0 PRs=  18.3 rel/PRs= 0.49  rel/commits= 0.30  rel/lines= 0.038
T6 Sync pooled (p.33)              rel=   19.8 PRs=  86.0 rel/PRs= 0.23  rel/commits= 0.13  rel/lines= 0.021
T6 Claude Code (p.33)              rel=   39.4 PRs= 178.9 rel/PRs= 0.22  rel/commits= 0.13  rel/lines= 0.029
T6 GitHub Sync (p.33)              rel=   17.3 PRs=  65.5 rel/PRs= 0.26  rel/commits= 0.14  rel/lines= 0.018
T6 Codex sync (p.33)               rel=    5.2 PRs=  61.2 rel/PRs= 0.08  rel/commits= 0.04  rel/lines= 0.007
OA7A Autocomplete (p.OA-73)        rel=    9.2 PRs=  21.1 rel/PRs= 0.44  rel/commits= 0.26  rel/lines= 0.037
OA7A Sync                          rel=   15.2 PRs=  72.9 rel/PRs= 0.21  rel/commits= 0.16  rel/lines= 0.030
OA7A Claude                        rel=   36.7 PRs= 168.2 rel/PRs= 0.22  rel/commits= 0.14  rel/lines= 0.031
OA7A GH Sync                       rel=   13.9 PRs=  56.0 rel/PRs= 0.25  rel/commits= 0.17  rel/lines= 0.023
OA7A Codex                         rel=   -3.2 PRs=  44.1 rel/PRs=-0.07  rel/commits=-0.07  rel/lines=-0.034
OA7B Autocomplete                  rel=    6.4 PRs=  19.5 rel/PRs= 0.33  rel/commits= 0.12  rel/lines= 0.003
OA7B Sync                          rel=   28.2 PRs= 154.2 rel/PRs= 0.18  rel/commits= 0.10  rel/lines= 0.002
OA7B Claude                        rel=   55.1 PRs= 296.7 rel/PRs= 0.19  rel/commits= 0.10  rel/lines= 0.004
OA7B GH Sync                       rel=   22.5 PRs= 115.2 rel/PRs= 0.20  rel/commits= 0.10  rel/lines= 0.002
OA7B Codex                         rel=   14.1 PRs= 130.1 rel/PRs= 0.11  rel/commits= 0.05  rel/lines= 0.001
OA8A Autocomplete (p.OA-74)        rel=    7.9 PRs=  11.1 rel/PRs= 0.71  rel/commits= 0.54  rel/lines= 0.113
OA8A Sync                          rel=   35.0 PRs= 112.4 rel/PRs= 0.31  rel/commits= 0.34  rel/lines= 0.094
OA8A Claude                        rel=   42.4 PRs= 151.1 rel/PRs= 0.28  rel/commits= 0.31  rel/lines= 0.088
OA8A GH Sync                       rel=   20.0 PRs=  71.2 rel/PRs= 0.28  rel/commits= 0.15  rel/lines= 0.032
OA8A Codex                         rel=   10.7 PRs=  64.7 rel/PRs= 0.17  rel/commits= 0.12  rel/lines= 0.018
OA9 sync deciles avg (p.OA-75)     rel=   28.4 PRs= 120.2 rel/PRs= 0.24  rel/commits= 0.11  rel/lines= 0.019
OA9 sync deciles weighted          rel=   27.8 PRs= 113.8 rel/PRs= 0.24  rel/commits= 0.12  rel/lines= 0.021
```

## 1. Comparison with the matrices

No difference.

| Part | My label | Matrix | Strength in matrix |
| --- | --- | --- | --- |
| Correct accepted useful change | `Consistent` (`ALT-3, ALT-5, neighbour`) | `Consistent` (`neighbour, ALT-3, ALT-5`) | `Weak` |
| Activity versus delivery output | `Consistent` (`ALT-3, ALT-5`) | `Consistent` (`ALT-3, ALT-5`) | `Weak` |

One point I did not weigh in step 1 and checked afterwards, because it bears on whether ALT-5 is removed. The source says its non-AI placebos show "no attenuation" (section 6.1; Table OA-10, p. OA-76, PDF 131). In that table Docker has PRs +13.6 (1.2) and releases -5.3 (2.6), and GitHub Pro has PRs +23.4 (7.9) and releases +12.1 (22.1). This gives no result that ALT-5 does not predict: in the Docker sample a gap between PRs and releases appears without any AI tool. ALT-5 stays a blocking reason. The labels do not change. See N1 and matter 1.

`Cannot distinguish` to `Consistent` in both rows is confirmed against the original, as *After a rule change* asks.

## 2. Statements about the source

Checked and found correct:

- **Matrix rows.** Direction, reasons, family. No row text beyond these.
- **Node, 2026-12-31.** 9.0 against 18.3 (autocomplete) and 19.8 against 86.0 (synchronous agents, incremental), Table 6; "the source does not test the difference" (each estimate has a standard error; no test of release growth against activity growth is printed); "for each kind of tool that they report both for" (also true of the three synchronous products in Table 6; no release estimate exists for asynchronous agents); "No registered source measures correct, accepted useful change", as far as this source goes; "neither source removes them", as far as this source goes. The counting sentences for both parts meet the wording and citing rules.
- **Node, narrowed-part history paragraphs** that name this source: 97.2% (OA-7 panel A), 85.5% (OA-11), common sample +103.0%, +112.4%, +35.0% (SE 6.1) (OA-8 panel A).
- **Labelling record.** Both table rows (ratios 0.49 and 0.23; Table 6). The May-edition figures (+10.2% against +11.0%) I checked only against the brief's history section, not against the May PDF.
- **Register E-NBER.** 240%, 80%, 30% (Figure 1); release definition (C.4.8); no async release estimate; model-calibrated complementarity; "modest Android usage growth" (section 7.2.3, which is narrower than the abstract's "no increase in total usage"; the brief says so). "Consistent with both of its parts" names the blocking reasons in the same sentence.
- **Register C1.** Its figures for this source (+153.2% SE 2.7, +19.8% SE 2.9, common sample +35.0% SE 6.1) and its design description.
- **Brief, dated paragraph of 2026-12-31.** Matches the matrices.
- **Brief, findings on which the label rests.** All 17 estimates and their standard errors in the Table 6 summary; the two derived intervals; Figure 1; the release definition (C.4.8); matched-pair units (Table OA-6, PDF 98); 521,329 (section 4.3); OA-7, OA-8 and OA-11 values; matching with controls one year earlier; the interrupted time series for agent-authored outcomes; winsorization and clustering; PDF page locators 35, 76, 98, 126, 128, 129, 132.

**Does the original report a result for either side that the brief leaves out?** Yes, three kinds. None reverses or changes a label.

1. The per-product rows of Table 6 (p. 33). The brief prints only the pooled rows. PRs created against releases: Claude Code 178.9 / 39.4, GitHub Sync 65.5 / 17.3, Codex sync 61.2 / 5.2 (SE 5.5, not distinguishable from zero). Ratios 0.22, 0.26, 0.08. The record says the comparison is made for each tool, time point and sample that the source reports.
2. Activity-side magnitudes from Table 7 (lines added, deleted, branches), which the brief names without numbers. They cannot change a direction, since releases are far below PRs and commits already.
3. Platform-wide merged pull requests and new repositories per month (Figure 10, p. 42). No activity series of the same sample and no adoption contrast stands beside merged PRs, so it gives no pair. Marketplace app entry, which the brief does carry, is also no pair.

## 3. Strength

`Weak` in both rows is what E6 gives. Design is quasi-experimental. The brief's checklist has two major concerns (selection, conflict of interest); `Moderate` allows at most one. In the first part the fit is also indirect (a neighbour). Both raters gave `Weak`, and the rating record matches the matrix. The selection mark fits the original (tool traces, activity restrictions, outcome-specific samples). Of the conflict-of-interest facts, the PDF shows the funding, the notice of a disclosed relationship and the Microsoft data; the authors' Microsoft roles come from the NBER web page, which I did not open.

## 4. Would another label change the coherence line or the verdict?

| Other label for this source's row | Coherence line | Verdict |
| --- | --- | --- |
| `Supports`, either part | changes | changes to `Provisional support` |
| `Not informative`, first part | `consistent: 0/0`, `not informative: 18`, no blockers | stays `Open` |
| `Not informative`, narrowed part | `consistent: 1/1`, `not informative: 4`, blockers ×1 | stays `Open` |
| `Weakens` at `Weak`, either part | changes | stays `Open` (not material under E1) |

Only `Supports` would move a verdict. It is not available: `neighbour` blocks it in the first part, and in both parts ALT-3 (the source's own explanation is experimentation) and ALT-5 are not removed.

## Step 3: commits after 84c4d052

Yes. `ec37382` files review 3, records it in the work record and rebuilds Repository Intelligence. `0ad63ca` files reviews 4 and 5, sets `independent_review` to `Confirmed` in the work record and rebuilds Repository Intelligence. The diff without the three review files and the generated file is only the two changed lines of the work record. No claim, matrix row, verdict, brief or rule changes. See N2 on the wording of the record.

## Step 4: commands

| Command | Result |
| --- | --- |
| `python3 -m tools.repository_validator` | passed, exit 0 |
| `python3 -m tools.evidence_state_check` | passed, exit 0 |
| `python3 tools/hypothesis_register.py check` | register matches, exit 0 |
| `repository_intelligence.py ... verify` | fresh, exit 0 |
| `repository_gate.py ... --base d21fec3a... --head HEAD` | passed, exit 0 |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 471 tests, OK |

The worktree was clean afterwards.

**E7.** `python3 tools/claim_check.py evidence/primary/2026-writing-code-vs-shipping-code.md --source <pdftotext -layout copy>`; text SHA-256 `09d93d5a5e6f21e0a1d5bf28bd46430bce5e424d11c86e6f34620a7eb51b56a9`. Quotes: 0 found, 1 not found, 0 not checked. Numbers: 155 found, 36 not found, 0 not checked. The missing quote is one the brief takes from the P-2024-07 brief, not from this source. Of the missing numbers, those of the current sections are matched-pair counts that the text layer splits after the comma, one derived interval bound (-0.8) and page references; I checked the counts in Table OA-6. The rest are May-edition figures in the history sections, not checkable against this PDF.

## Material findings

None.

## Non-material points

**N1. The brief lacks the per-product results and the placebo rows that bear on the comparison.** `evidence/primary/2026-writing-code-vs-shipping-code.md`, after line 236 (the paragraph that begins "Transcription checks:"). No label depends on it, and no statement of the brief is false. Insert as a new paragraph:

> **Per-product and placebo rows (added from the unchanged original).** Table6 (PDF35), weeks21–30, PRs created against releases, standard errors in parentheses: Claude Code 178.9 (6.6) against 39.4 (6.8); GitHub Sync 65.5 (2.3) against 17.3 (3.8); OpenAI Codex sync 61.2 (3.8) against 5.2 (5.5), the last not distinguishable from zero. Commits for the same three are 295.5 (7.7), 126.3 (3.2) and 118.8 (4.6). Async rows have no release estimate. For the non-AI placebo tools (Table OA10, PDF131): GitHub Pro 23.4 (7.9) against 12.1 (22.1); Docker 13.6 (1.2) against −5.3 (2.6). The authors read the placebos as showing no attenuation.

It can go in this change or in the next one that touches the brief. It is a change to the findings text of a `Verified` brief, so whoever applies it follows the status rules.

**N2. The work record's list of full checks does not yet include this source.** `governance/work-records/2026-12-31-issue-236-cod1-labelling.toml`, the comment line 5. Present text:

> Full check of the changed rows whose originals reviews 1 to 3 had not opened: cod1-labelling-review-4.md (P-2026-15, P-2026-10, P-2023-03) and cod1-labelling-review-5.md (P-2025-11, P-2026-03, P-2025-10), both Confirmed for these rows.

P-2026-01 was also not opened by reviews 1 to 3, and review 5 says it does not cover it. So at this head `independent_review = "Confirmed"` was set before the last full check. The sentence names its sources and claims nothing about this one, and filing this review closes the gap, so I rate it non-material. It must be applied before merge. Replacement, with this report filed as `governance/reviews/issue-236-2026-12-31-cod1-labelling-review-6.md`:

> Full check of the changed rows whose originals reviews 1 to 3 had not opened: cod1-labelling-review-4.md (P-2026-15, P-2026-10, P-2023-03), cod1-labelling-review-5.md (P-2025-11, P-2026-03, P-2025-10) and cod1-labelling-review-6.md (P-2026-01, head 0ad63ca), each Confirmed for these rows.

Then rebuild Repository Intelligence.

## Matters for the maintainer

1. **The source's placebo sentence is stronger than its release column.** Docker adopters show more PRs (+13.6) and fewer releases (-5.3). It does not change any COD-1 label. It matters if the placebo is ever cited as removing selection (ALT-5).
2. **What "releases" counts.** It is the number of recently touched repositories with at least one release in a week, at most one per repository and week (C.4.8). More releases per repository would not show. The approved record names "repository releases" as a direct outcome; the limit falls under counting and release batching (ALT-3).
3. **Outside this change.** The brief's source-strength item on precision (b) says it could not tell whether the async row of Table 6 is the agent-authored time-series estimate. The original says it is (section 5.2, p. 25). A later edit of the brief could settle that mark.

## Limits of this review

- Only the two P-2026-01 rows and the commits after `84c4d052` are covered. Other rows, other briefs and the P-2025-11 brief findings that review 5 raised are not.
- The May edition, the NBER web page and the online disclosure were not opened.
- Marketplace claims of the brief were not rechecked beyond what E-NBER says.
- I did not reread README or report uses of this source; this change alters none of them.
- No sample of other uses was drawn: the task limits this review to two rows and two commits.
- Figures other than those named under *Original* were not rendered.

## Independent review record

- Primary agent or reviewer: `claude-opus-5-6`
- Independent reviewer: independent-reviewer role
- Reviewer model ID and session: `claude-sonnet-5-6`, sixth review session of this change
- Access to the author's notes or session: None
- Flow reviewed: re-labelling of COD-1 (two rows of P-2026-01) and record-filing commits
- Materials independently checked: as listed above
- Originals opened by the reviewer (exact version and location; unopened originals): NBER WP 35275, September 2026, 134 pages, the maintainer-supplied PDF, SHA-256 `a11c3c74...37ee713711`; unopened: May 2026 edition
- Numbers recomputed (script or method; where not possible, why): ratios by script; `claim_check.py`; tables read in the text layer
- Applicable rival selection, predictions/results and diagnostic conclusions checked: ALT-1, ALT-3, ALT-5 against the original
- Full-check scope (load-bearing uses, changed rows and verdicts) and sampled uses by location: the two P-2026-01 rows and the statements under item 2; no sample
- Review round (1, 2, or maintainer decision after two): completion of the full check, after the maintainer's decision on the round limit
- verification_id confirmed by this review, when it confirms a Verified state: none
- Model-diversity check for the cluster, when applicable: Model-diversity check unavailable
- Outcome: Confirmed
- Discrepancies found: N1, N2
- Corrections completed: none by the reviewer
- Human decision required: none for the two rows; N1 may be deferred
- Review date: 2026-12-31

## Outcome

**Confirmed**, for the two P-2026-01 rows and the commits after `84c4d052`. N2 is to be applied in the commit that files this review.
