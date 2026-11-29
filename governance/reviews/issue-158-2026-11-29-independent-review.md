# Issue #158 — independent review of the Flow C re-review of P-2025-02 and the blocked re-review of P-2026-04

Date: 2026-11-29. Owning issue: [#158](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/158)
(parent [#146](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/146)).
Owner plan: [#143](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143).
Candidate: branch `issue-158-flow-c`, head `ed2948281a855905b642b68910278248174143c4`,
base `origin/main` `a5c5725aa3425ab7bd4a58fa4c40a0e93ebe3eeb` (the head is 0
commits behind). Reviewed object: exactly `git diff a5c5725 ed29482` (13 files).

This is a pre-merge candidate review. It does not state that anything is merged,
canonical, verified or ready for merge. The review was made before this record
existed in the tree. Adding this record makes Repository Intelligence stale until
it is rebuilt.

## Independent review

- **Primary agent or reviewer:** the author of commit `ed29482` and of the [implementation record](issue-158-2026-11-29-implementation.md).
- **Independent reviewer:** Claude Fable 5.2 (claude-fable-5-2), separate clean-context session; did not write the change.
- **Reviewer model ID and session:** `claude-fable-5-2`. The review ran as a separately launched agent context with no earlier conversation. Disclosure: this reviewer's attribution names the umbrella session `session_01K7YjAy8yhFUUMo9CiazAm9`.
- **Access to the author's notes or session:** No access to the author's conversation, notes or reasoning. Inputs disclosed: (1) the committed implementation record and work record; (2) the launching brief, which listed the scope, the focus points and the checks to run; (3) the #146 C1 independent review record, read for the record shape.
- **Flow reviewed:** Flow C — changed source, for P-2025-02 (re-review against arXiv v4 and re-audit of every use) and P-2026-04 (re-review stopped at access).
- **Materials independently checked:** `AGENTS.md`; the status-model and integration-audit playbooks (completion checklist) and the access rule of the evidence-review playbook; the #158 issue body; the full diff; the P-2025-02 brief (new section and the retained v1 history); the P-2026-04 brief addition; the registry rows for both sources; every changed use in `README.md`, `report/02_broken_mechanics.md`, `report/appendices/mechanism-hypotheses.md`, `REFERENCES.md`, `evidence/primary/README.md`; repository-wide searches for remaining v1-as-current wording.
- **Originals opened by the reviewer:** see [Originals opened](#originals-opened). Appendices H.7–J of arXiv v4 could **not** be reached (finding 4). The Chen–Stratton 19 November 2026 edition could be read only to printed page 32, as the author reports.
- **Numbers recomputed:** 207 days ÷ 30.44 ≈ 6.8 months ("about seven months" holds); 97 + 7 + 66 = 170 tasks.
- **Applicable rival selection, predictions/results and diagnostic conclusions checked:** Yes for the two P-2025-02 matrix rows and comparison C8; no verdict changes and none is proposed.
- **Outcome:** `Corrections required`
- **Discrepancies found:** five numbered findings below. Findings 1 to 3 are inaccuracies in the brief's new v1→v4 comparison and re-checked findings (and their copies in the implementation record). None reaches a repository use. Findings 4 and 5 are limits and a state question for the maintainer, not defects of this head.
- **Corrections completed:** None by the reviewer. The reviewer edited no file other than this record.
- **Human decision required:** Yes, two points. (a) The state rule in finding 5: the transition gate forces `Needs re-review` on a completed re-review, where Flow C names `Reviewed brief`. (b) The route to the full Chen–Stratton PDF, without which AC-1 to AC-3 for P-2026-04 stay open.
- **Review date:** 2026-11-29.

## What the outcome covers

`Corrections required` applies to the whole diff at head `ed29482`. The
corrections are confined to the P-2025-02 brief and the implementation record.
They need a commit that is not record-only, so the review is repeated on the new
head; a review of that delta is enough if nothing else changes.

| Item | Result on this head |
| --- | --- |
| P-2025-02 version history (v1–v4 dates, sizes, title, comment, journal reference, authors) | Agreed |
| NeurIPS 2025 publication claim | Agreed (proceedings page: volume 38, Main Conference Track, 25 authors, no Chris Painter) |
| 212 → 207 days and intervals; "approximately every seven months" | Agreed |
| Content the repository relies on (definition, seven months, Appendix C.2 scoring) unchanged from v1 | Agreed |
| v1 → v4 comparison, 80% horizon and forecast rows | Not accurate as written (findings 1 and 3) |
| Re-checked findings, "2024–2025 models 143 days" | Not accurate as written (finding 2) |
| Every changed use (README, Chapter 2, register, `REFERENCES.md`, primary index, registry) | Agreed; no claim strength changes |
| REV-1 mechanism `Weakens` / `Weak` and REV-2 `Cannot distinguish` / `Weak` rows | Unchanged in the diff and still right |
| P-2025-02 state `Needs re-review` / `Needs re-verification` / — | Acceptable and conservative; the gate allows no other state (finding 5) |
| P-2026-04 blocked-access section and the two "Assessment after #158" paragraphs | Agreed; they claim nothing unread |
| COD-1, COD-2, REV-1, REV-2 verdicts retained | Agreed; nothing was reassessed, and the text says so |

## Originals opened

Direct `curl` through the proxy to `arxiv.org`, `export.arxiv.org`,
`proceedings.neurips.cc` and `fion.ac` returned `CONNECT tunnel failed, response
403`. Originals were read through WebFetch (page or PDF converted to text and
answered by a helper model that quotes only short strings). "Exact" means an
exact-string question against that conversion, not a byte comparison. No file
was downloaded and no SHA256 was taken.

| Source | Opened | Result |
| --- | --- | --- |
| arXiv listing | `https://arxiv.org/abs/2503.14499` | Title *Measuring AI Ability to Complete Long Software Tasks*; 26 authors, Chris Painter 19th; comment "v4: added Chris Painter as listed author, consistent with listing in the pdf"; journal reference NeurIPS 2025; v1 18 Mar 2025 (27,258 KB), v2 30 Mar 2025 (27,258 KB), v3 25 Feb 2026 (6,625 KB), v4 10 Jul 2026 (6,625 KB). |
| v4 HTML | `https://arxiv.org/html/2503.14499v4`, 107,373 characters, ends mid-word in Appendix B.2 | Twelve brief strings checked: ten exact; "models' 80% time horizons are 4-6x shorter" exact apart from a curly apostrophe; "We perform 8 runs per agent/task pair" interrupted by a footnote marker, as the brief says. |
| v4 PDF | `https://arxiv.org/pdf/2503.14499v4`, 119,578 characters, ends inside Table 10 of Appendix H.6 | Appendix C.2 strings exact: the 8 and 3.5 minutes sentence; "all issues being faster to score than to complete"; "We collected five real, recent, uncontaminated issues from an internal repository"; "as if they were pull requests"; 1.0 "if the PR could be merged as is"; six task IDs (issue 9 split). Also exact: the RE-Bench sentence (C.1.2), the baseliner-context sentence (E.3), "skilled professionals" (§2.2), "over 800 baselines totaling 2,529 hours", 21 estimated HCAST tasks, 10,000 hierarchical bootstrap samples, the §4 maintainer and contractor conclusion, the five Appendix B.2 limits, the two affiliation footnotes, and the acknowledgments heading with no funder named. No venue statement is printed. |
| v3 PDF | `https://arxiv.org/pdf/2503.14499v3` | New title; Chris Painter in the author list; 207 days (166-240); 204-day 80% doubling; Appendix C.2 scoring sentences; 170 tasks; 148 of 169; 12 frontier models (introduction) and 11 (discussion). All as the brief states. |
| v2 PDF | `https://arxiv.org/pdf/2503.14499v2` | Old title; 212 days; Appendix B.2 scoring sentence; 13 frontier models; 170 tasks; 148 of 169; 149 and 133 (Appendix B.1). All as the brief states. |
| v1 PDF | `https://arxiv.org/pdf/2503.14499v1` | Old title; "has doubled every 212 days", interval 171–249; "approximately every seven months"; definition sentence identical to v4; Appendix B.2 scoring sentences identical to v4 Appendix C.2; 13 and 11 model totals; 170, 169, 149 and 133. The 80% horizon and forecast wording differ from the brief's v1 column (findings 1 and 3). |
| NeurIPS proceedings page | The abstract page linked in the brief | Retitled paper; *Advances in Neural Information Processing Systems 38*, Main Conference Track; 25 authors, no Chris Painter; abstract says "approximately every seven months since 2019". The proceedings PDF returned a server error and was not read. |
| Chen–Stratton, 19 November 2026 | `https://fion.ac/jellyfish.pdf`, 94,697 characters, ends mid-sentence in §4.4 after the page-32 marker | Every string and figure in the brief's new section and in the implementation record is exact on pages 1–32: title-page dates, 720,542 workers at 655 firms, 445M work events, January 2021 to August 2026 (§2.1.1), the month-12 estimand sentence (§4.2), the §4.3 coefficients and baselines, and the introduction's percentages including 56.1%. §5, the appendices and the references are not in the text. |

## Checks run

All on head `ed29482`, with `PYTHONDONTWRITEBYTECODE=1`, before this record was
added. The working tree was clean before and after.

| Check | Result |
| --- | --- |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 190 tests, OK |
| `python3 -m tools.repository_validator` | Repository contract passed |
| `python3 -m tools.evidence_state_check` | Evidence-state integrity passed |
| `PYTHONPATH=. python3 tools/evidence_transition_gate.py --policy-root . --candidate-root . --repo . --base origin/main` | Evidence-state transitions passed |
| `python3 tools/repository_intelligence.py --config governance/repository-intelligence-config.json verify` | Context is fresh |
| `python3 -m tools.repository_gate --policy-root . --candidate-root . --repo . --base origin/main --head HEAD` | Repository Gate passed |

**State trial (scratch copy in `/tmp`, repository untouched).** With the
registry row and brief front matter of P-2025-02 edited together, the transition
gate gave:

| Trial state | Evidence-state check | Transition gate |
| --- | --- | --- |
| `Reviewed brief` / `Needs re-verification` / — | Passed | Failed: "changed source identity requires Evidence review = Needs re-review" |
| `Brief in progress` / `Needs re-verification` / — | Passed | Failed, same error |
| `Reviewed brief` / `In progress` / — | Passed | Failed on both dimensions |
| `Reviewed brief` / `Verified` / 2026-11-29 | Passed | Failed on all three fields |

So the head's state is the only one the gate accepts while the citation cell
differs from `main`.

## Uses checked

Searches across `README.md`, `report/`, `protocols/`, `evidence/`,
`REFERENCES.md`, `DOCTRINE.md` and `GLOSSARY.md` for `METR` with `v1`, `March
2025`, `Long Tasks`, `B.2` or `preprint`, and for `212`, `143 days`, `pending
Flow C re-review` and `not yet reviewed`. No remaining use names v1 as the
current version. The v1 mentions that remain are labelled history or baseline:
the register's versions table (v1 row with the v4 note), comparison C8 (v1
locator plus "unchanged in the current v4"), the two Review sentences ("arXiv
v1, unchanged in the current v4"), and the brief's history sections. No protocol
uses the source. No repository use quotes 212, 207, 143, an 80% horizon or a
forecast date.

- `README.md` evidence table: link text only; accurate.
- Chapter 2 Measurement Box: version and locator changed; the definition, "about seven months" and the scoring sentence are unchanged and match v4. Sources list: accurate.
- Register: E-METR-Horizon citation, locators and version note match v4; the versions table, C8, D1 and the two Review sentences are accurate. The two matrix rows are untouched by the diff. They rest on the same five-issue exercise in one repository, so their direction and strength still fit.
- `REFERENCES.md`, `evidence/primary/README.md`, `evidence/SOURCES.md`: accurate and synchronized with the brief. `Current use` is unchanged and matches the actual locations.

## Findings

1. **v1's 80% horizon is misquoted in the version comparison.**
   *Location:* `evidence/primary/2025-metr-task-horizon.md`, "What changed between v1 and v4", row "80% horizon"; the same row in the implementation record.
   *Problem:* the v1 cell quotes "substantially shorter" (p.12). That string is not in v1. v1 says "horizons are roughly 5x shorter" (§1) and "approximately 5x shorter than the 50% horizons" (§8.3); the Figure 6 caption says "horizons are substantially lower"; §4.2.1 gives an 80% doubling time of 213 days against 212. The row therefore presents "4-6x shorter" and a numeric doubling time as new in v4, when v1 already gave both. v4 §1 also still says "roughly 5x shorter" beside the §3.2.1 "4-6x".
   *Required correction:* replace the v1 cell with the v1 wording and the 213-day figure; note that v4 gives both "roughly 5x" (§1) and "4-6x" (§3.2.1). Correct the implementation record's row. No use changes.

2. **"2024–2025 models 143 days" does not match §4.1.**
   *Location:* the brief, "Re-checked findings in v4", bullet "Trend".
   *Problem:* v4 §4.1 reads "the doubling time predicted by HCAST + SWAA + RE-bench using 2024 models is 143 days". The figure belongs to a fit on 2024 models, stated for the SWE-bench comparison. Appendix H.4 ("2024–2025 Horizon growth trend") gives no doubling time in the text reached.
   *Required correction:* say "a fit on 2024 models gives 143 days (§4.1)".

3. **The forecast row understates v1 and omits a v4 inconsistency.**
   *Location:* the brief, same table, row "Forecast"; the implementation record's row.
   *Problem:* the v1 cell says only "Extrapolation with omitted trend-change uncertainty". v1 already gave dates: a >1 month horizon "between late 2028 and early 2031" (§1), central estimate late 2029 (§7.1). The change is therefore a shift of about half a year, not a new forecast. Within v4 the introduction says "between mid-2028 and mid-2031", while the Discussion gives an 80% interval "from mid-2028 to mid-2030" and §5 a width of "about 2 years". The brief records the other internal discrepancies (model and task counts) but not this one.
   *Required correction:* give the v1 dates in the v1 cell and record the v4 discrepancy. The effect column ("Not adopted, as before") stands.

4. **Appendices H.7–J of v4 remain unread, by the author and by this reviewer.**
   *Location:* the brief, "Access route and its limits"; the implementation record, "Follow-ups".
   *Problem:* the PDF conversion stops inside Appendix H.6 and the HTML conversion inside Appendix B.2 at every offset tried. `curl`, a reader proxy, the alphaXiv PDF copy (robots refusal) and the proceedings PDF (server error) all failed. The author's request to check the tail for v1's 149/133 statement could not be met; that statement is absent from every part reached. The repository's uses rest on the abstract, §§2–4 and Appendix C.2, all read and confirmed, so the unread tail is unlikely to change them. It is still unread text of the pinned version.
   *Required correction:* none on this head; the limit is disclosed accurately. Before the final verification PR sets `Reviewed brief`, either read the tail through a route that yields the whole document or have the maintainer accept the disclosed limit explicitly.

5. **`Needs re-review` on a completed re-review is a gate constraint, not the Flow C end state.**
   *Location:* `evidence/SOURCES.md` P-2025-02 row; brief front matter and "Current state"; implementation record, "State and the transition gate".
   *Problem:* the status model's Flow C text says "After the brief is complete, set `Reviewed brief`". The gate rejects that state, and `Brief in progress`, whenever the citation cell differs from `main` (trial above), following the `AGENTS.md` sentence that a changed source identity requires the reset states. The #146 change already reset this source and recorded v2–v4 in the same cell; recording v4 as current changes the cell again. The head's state is conservative, claims no review or verification, and is explained in the brief, the registry cell, the changelog and the work record. It is consistent with "Do not restore final states early". The cost is a registry row that says "re-reviewed under #158" beside `Needs re-review`, and a second PR.
   *Required correction:* none on this head. The maintainer should confirm the two-PR path (this PR, then a final verification PR that sets `Reviewed brief` / `Verified` with a date). Whether the gate should allow `Reviewed brief` in the PR that records a re-reviewed version is a governance question and outside this change.

## P-2026-04 (Chen–Stratton)

The new brief section and the two "Assessment after #158" paragraphs are
accurate. Every figure they cite is on pages 1–32 and is labelled as observed,
not reviewed and not used. The statement that the reported estimand changed to
month-12 coefficients rests on the §4.2 sentence, confirmed exact. The statement
that the model is now §3 and the effects §4 is consistent with the reviewed 4
August brief, which places the effects in §3. No use, row or verdict changed.
This reviewer reached the same stopping point (94,697 characters, §4.4), so §5,
the standard errors and the pre-period estimates stay unread. The state
`Needs re-review` / `Needs re-verification` / — is correct.

## Issue acceptance, as observed

- AC-1: P-2025-02 met subject to findings 1 to 3; P-2026-04 not met (blocked by access).
- AC-2: P-2025-02 met; P-2026-04 not met (uses unchanged, correctly).
- AC-3: not met; COD-1 and REV-1 were not reassessed, and the register says so.
- AC-4: not met. This review is `Corrections required`, and no `Verified` transition is in this change.

#158 stays open after this change.
