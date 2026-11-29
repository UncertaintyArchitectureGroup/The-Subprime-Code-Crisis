# Issue #158 implementation record — Flow C re-review of P-2025-02 and P-2026-04

Date: 2026-11-29. Owning issue: [#158](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/158)
(parent [#146](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/146)).
Live plan: [#143](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143).
Branch `issue-158-flow-c`, from `main` at `a5c5725` (merge of PR #159, #146 C1).

This is the author's record, written before independent review. It does not
state that anything is reviewed, verified, merged or ready for merge.

## Start-of-work declaration

- Active issue and live master plan: #158; #143.
- Maintainer approval: the maintainer's "Роби" of 2026-11-29 for #158; the
  Edition 1 direction of 2026-11-29 on #143
  ([comment](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143#issuecomment-7255882585)).
  #158 was raised by the #146 independent reviews as a mandatory Flow C
  escalation.
- Selected primary flow: **Flow C — Changed source**, for P-2025-02 and P-2026-04.
- Source IDs in scope: P-2025-02 (METR task horizon, arXiv 2503.14499) and
  P-2026-04 (Chen–Stratton, Jellyfish).
- Evidence review required: Yes (re-review). Integration audit required: Yes
  (complete re-audit of every use).
- Content synchronization assessment required: Yes (registry, briefs, index,
  bibliography, README, Chapter 2, register).
- Independent reviewer available: not in this session; proposed: another Claude
  model in a clean session without these notes.
- Substantive-change discussion potentially required: Yes, if a figure or claim
  strength changed, or a verdict would change. For P-2025-02 no claim wording or
  strength changed; for P-2026-04 nothing changed. No verdict changes.
- Read: `AGENTS.md`, `governance/status-model.md`,
  `governance/integration-audit.md`, the two current briefs, the #146 C1
  implementation record and work record, the #153 Batch B record and work
  record, `evidence/SOURCES.md`, `REFERENCES.md`, the register's Code and Review
  cards, E-CHEN-STRATTON, E-METR-Horizon, comparisons C2 and C8, and every use
  found by the searches below.

**Branch currency.** `git fetch origin` on 2026-11-29: `origin/main` is
`a5c5725`, the branch base (0 commits behind).

## Access method and its limits

- `curl` through the egress proxy was refused for `fion.ac` and arxiv.org (HTTP
  403). Originals were read with **WebFetch**, which converts a page or PDF to
  text and answers through a helper model. Key quotes were confirmed with
  exact-string prompts against that conversion; this is **not a byte-level
  comparison**. No file was downloaded, so no SHA256 or page count was taken.
  WebFetch refuses quotes over about 125 characters; long sentences are quoted
  in part.
- **P-2025-02.** Abstract pages for the current listing and v2; the v4 HTML (to
  character 107,373, ending in Appendix B.2); the v4 PDF conversion (119,578
  characters, read in full in two passes; it ends inside Appendix H.6, so H.7–J
  were not reached); the v3, v2 and v1 PDFs for spot checks; the NeurIPS 2025
  proceedings page. Twelve v4 strings confirmed exact (one with a footnote marker
  between words).
- **P-2026-04.** The PDF conversion ends at about 94,700 characters, part-way
  through §4.4 (printed page 32). §5 (review bottleneck), every figure with
  coefficients, standard errors and pre-period estimates, and all appendices
  were not reached. Neither author page links another copy; a web search found
  only secondary write-ups and earlier versions, which are not substitutes.

## P-2025-02 — version comparison

| Version | Date | Title | Checked here |
| --- | --- | --- | --- |
| v1 | 18 March 2025 | *Measuring AI Ability to Complete Long Tasks* | Reviewed 21 October 2026 (brief history); key strings re-checked |
| v2 | 30 March 2025 | same as v1 | Spot check: title, 212 days (171–249), App. B.2 scoring sentence, 13 models in the introduction, 170/169/149 task totals |
| v3 | 25 February 2026 | *Measuring AI Ability to Complete Long Software Tasks* | Spot check: title, 207 days (166–240), 204-day 80% doubling, App. C.2 scoring sentence, 170/169 counts, 12/11 models, Chris Painter in the PDF author list |
| v4 | 10 July 2026 | as v3 | **Reviewed (current, pinned).** arXiv comment: author added to the listing to match the PDF. Journal reference NeurIPS 2025 |

What changed from v1 to v4, and whether it reaches a repository use:

| Item | v1 | v4 | Reaches a use? |
| --- | --- | --- | --- |
| Title | …Long Tasks | …Long Software Tasks | Yes: citations updated |
| Publication | Preprint | NeurIPS 2025, Main Conference Track (proceedings page) | Yes: REFERENCES and registry status updated; no claim depends on it |
| Locators | §§3–4, §4.2, §6.4, App. B2 p.31, §8.2 | §§2–3, §3.2, §4, App. C.2, App. C.1.4, App. E.3 | Yes: locators updated |
| 50% doubling | 212 days (171–249) | 207 days (166–240); abstract still "approximately every seven months" | No: uses say "about seven months" |
| 80% horizon | "roughly 5x shorter" (§1), "approximately 5x shorter" (§8.3); 213-day doubling (§4.2.1) | "roughly 5x shorter" (§1) and "4-6x shorter" (§3.2.1); 204-day doubling | No |
| Model count | 13 / 11 / 12 | 12 (+4 near-frontier) / 11 | No |
| Task count | 170 / 169 / 149 (133 baselined) | 170 / 169 (148 baselined); 149/133 not found in the converted text | No |
| Internal-PR scoring | 3.5 / 8 minutes per run; all faster to score than complete (App. B2) | Unchanged (App. C.2), exact strings confirmed | Locator only |
| Forecast | late 2028 to early 2031, central late 2029 (§1, §7.1) | mid-2028 to mid-2031 (§1), central mid-2029 (§5); Discussion interval mid-2028 to mid-2030 does not match | No: no forecast adopted |

Conclusion: v3/v4 do not change the content the repository relies on (the
definition, "about seven months", the dependence on suite, scaffold, baselining
and success level, and the scoring counterexample). The current version is
pinned as v4.

## P-2025-02 — per-use audit trace

Searches: `P-2025-02`, `2503.14499`, `METR`, `time horizon`, `task horizon`,
`Long Tasks`, `Kwa`, `metr-horizon`, `E-METR-Horizon`, `212`, `3.5 minutes`, the
brief file name; across `README.md`, `report/`, `protocols/`, `REFERENCES.md`,
`evidence/`, `governance/` (excluding dated review records), `DOCTRINE.md`,
`GLOSSARY.md`. Uses of METR's productivity studies (P-2025-01, P-2026-03) are
separate sources and out of scope.

| Claim ID | Location | Repository wording (before) | v4 locator and result | Numbers/units | Fit | Action |
| --- | --- | --- | --- | --- | --- | --- |
| M158-01 | `README.md` evidence table, row "Primary empirical research: coding and delivery" | "METR v1 long-task methods and verification limits" | Whole paper | — | Fits | Link text → "METR long-task methods (arXiv v4, NeurIPS 2025) and verification limits" |
| M158-02 | `report/02_broken_mechanics.md`, Measurement Box ¶1 | "METR's pinned March 2025 paper v1, §§3–4, defines a 50% task-completion horizon …" | Abstract; §3.1 | — | Fits | Version and locator → "pinned at arXiv v4 (10 July 2026; first released March 2025), §§2–3"; definition unchanged |
| M158-03 | same box ¶2 | "doubling estimate of about seven months"; dependence on task distribution, scaffolding, baselining, success level; blog embeds later data | §3.2: 207 days (166–240); abstract "approximately every seven months"; §2.2, App. C | about seven months (207 days ≈ 6.8 months) | Fits | Keep |
| M158-04 | same box ¶3 | "scoring each issue took less time than completing it" | App. C.2 "all issues being faster to score than to complete" | — | Fits | Add "(v4 Appendix C.2; unchanged from v1)" |
| M158-05 | same box ¶4 (hypothesis to test) | Repository hypothesis, H3 | — | — | Fits; repository inference labelled | Keep |
| M158-06 | `report/02_broken_mechanics.md` sources list | "METR (March 2025): Pinned v1 definition and review boundary" | — | — | Fits | → "METR (March 2025; arXiv v4, July 2026): Pinned v4 definition …" |
| M158-07 | Register, E-METR-Horizon | "arXiv v1 … §§3–4, 6.4, 8.2 and Appendix B.2"; #146 version note "pending Flow C re-review" | v4 §§2–4, App. C.1.4, C.2, E.3 | — | Fits | Citation and locators → v4 (v1 locators kept); #146 note replaced by a dated #158 version note |
| M158-08 | Register, "Versions and comparison rules" table (#110 baseline) | "arXiv 2503.14499v1 … §4.2 p.10; §6.4 and Appendix B.2 pp.29–31" | §3.2; §4; App. C.2 | — | Fits as historical baseline | Keep v1 row; append "current v4 … results used unchanged" and v4 locators |
| M158-09 | Register, comparison C8 | 3.5 / 8 minutes; scoring quicker than completion; "Original v1, §4.2 and Appendix B.2, p.31" | App. C.2 exact strings | 3.5 and 8 minutes per run, means | Fits | Append "unchanged in the current v4, §3.2 and Appendix C.2" |
| M158-10 | Register, Review assessment, REV-1 mechanism paragraph | "(arXiv v1; later versions not yet reviewed, pending Flow C re-review …)" | App. C.2 | — | Fits | → "(arXiv v1, unchanged in the current v4, Appendix C.2 …)" |
| M158-11 | Register, Review assessment, REV-2 paragraph | "METR's scoring counterexample bounds effort claims (arXiv v1, pending Flow C re-review …)" | App. C.2 | — | Fits | → "(arXiv v1, unchanged in the current v4 …)" |
| M158-12 | Register, REV-1 mechanism matrix | `P-2025-02 | Weakens | Weak | metr-horizon` | App. C.2 | — | Fits | Retain (see below) |
| M158-13 | Register, REV-2 matrix | `P-2025-02 | Cannot distinguish | Weak | metr-horizon` | App. C.2; B.2 | — | Fits | Retain |
| M158-14 | Register, Review card ¶ "existing METR scoring counterexample remains relevant to effort claims" (after #86) | — | App. C.2 | — | Fits | Keep |
| M158-15 | Register, claim classes D1 and F3; diagram node "D1 and F3" | "METR v1: fitted horizon at a chosen success level"; "scoring faster than implementation" | §3.1; App. C.2 | — | Fits | D1 link text → "METR, arXiv v4 (definition unchanged from v1)"; F3 and diagram keep |
| M158-16 | Register, H3 row and *Independence* rows ("METR horizon versus METR productivity") | No version-specific wording | — | — | Fits | Keep |
| M158-17 | `REFERENCES.md` P-2025-02 | Blog title, "Pinned arXiv v1 …", "Preprint/original measurement report" | arXiv listing; proceedings page | — | Status outdated | → v4 citation with v1 first-release note, blog kept separately, "Conference paper" |
| M158-18 | `evidence/primary/README.md` | "pinned March 2025 v1 methods/trend …" | — | — | Outdated version | → "pinned arXiv v4 (10 July 2026; NeurIPS 2025) with v1–v4 version history …" |
| M158-19 | `evidence/SOURCES.md` P-2025-02 row | v1 reviewed; v2–v4 not yet reviewed (Flow C); Needs re-review / Needs re-verification / — | — | — | Outdated | → v4 re-reviewed under #158, v1–v3 as history, NeurIPS 2025; states unchanged (see *State and the transition gate*); `Current use` unchanged |
| M158-20 | `evidence/secondary/2026-horn-capability-commentary.md` | "registered as P-2025-02 and belongs to #63" | — | — | Routing note only | Keep |
| M158-21 | `CHANGELOG.md`, `governance/memory.md` (#146 entries) | Dated history | — | — | Historical | Keep; new dated entries added |
| — | `protocols/` | No use found | — | — | — | No protocol change |

`Current use` (`README.md`; `report/02_broken_mechanics.md`;
`report/appendices/mechanism-hypotheses.md`; `REFERENCES.md`) matches actual
locations and is unchanged in registry and brief.

**Matrix rows retained (M158-12, M158-13).** The counterexample is the same
five-issue (six-task) exercise in one internal repository, with manual scoring
of benchmark submissions, not production assurance. Conference publication does
not enlarge it. `Weakens` / `Weak` for the REV-1 mechanism (it weakens only the
equation of checking time with doing time) and `Cannot distinguish` / `Weak` for
REV-2 stand.

## State and the transition gate (deviation from the plan)

The plan was a same-PR final verification for P-2025-02: Reviewed brief /
Verified / 2026-11-29 in registry and brief, with brief
`independent_review = "Confirmed"`. A trial on this tree failed the
evidence-state transition gate
(`PYTHONPATH=. python3 tools/evidence_transition_gate.py ... --base origin/main`):

```text
::error::P-2025-02: changed source identity requires Evidence review = Needs re-review
::error::P-2025-02: changed source identity requires Integration audit = Needs re-verification
::error::P-2025-02: changed source identity requires Last verified = —
```

`validate_transition` (`tools/repository_validator/evidence_state.py`) treats
any change to the registry's citation cell as a changed source identity and
then requires the reset states, as `AGENTS.md` (*Canonical source state model*)
says. Recording v4 in the registry is required for synchronization; keeping the
v1 cell ("later versions … not yet reviewed") would leave the registry wrong.
So this change keeps P-2025-02 at **Needs re-review / Needs re-verification /
—** in registry and brief, with the brief's `independent_review` unchanged
(`Confirmed`, the earlier v1 reviews). Restoration to Reviewed brief / Verified
needs a separate final verification PR after this change is independently
confirmed and merged; with the identity then unchanged, the gate allows it.
The work record keeps its pre-review placeholder; this change introduces no
`Verified` transition.

## P-2026-04 — re-review stopped

The re-review stopped at the access step. Under the caller's rule and the
evidence-review rule (original over summaries), the 19 November edition cannot
be re-reviewed from pages 1–32. The repository's uses rest on the review-process
estimates, their intervals and the pre-period movement, which are in §5 and the
figures. The introduction gives only summary percentages.

Observed on pages 1–32, recorded in the brief to identify the change (not
reviewed, not used): "Current: November 19, 2026"; "for 720,542 workers at 655
firms", "covering 445M work events"; data "between January 2021 and August
2026"; the text reports **coefficients twelve months after adoption** (§4.2),
not the pooled coefficients the 4 August brief records, for example agents' PRs
opened +1.73 on a 4.83 baseline per worker-month (35.7%, §4.3); agents' lines of
code +2,113.6 on 4,806.1 (44.0%, "marginally insignificant"); commits +9.51 on
26.43 (36.0%); assistants' lines +1,045.9 on 3,445.3 (30.4%, "marginally
insignificant"), commits +3.11 on 18.55 (16.8%), PRs +0.734 on 3.52 (20.9%).
Introduction: agents' issues +13.7% ("borderline significant") and epics +18.0%;
assistants' issues −1.5% and epics +3.4%; employment +3.0% (assistants) and
−2.6% (agents); agents' submission-to-merge time "increases by 56.1%", backlog
wait +59.9%, active review +58.5%, share of changes with a review comment
+13.1%, comments per change +38.6%; assistants show no significant effect on
these margins. The caller's list of new figures (655 firms, 720,542 workers,
data to August 2026, PRs +35.7%, issues +13.7% borderline, epics +18.0%,
submission-to-merge +56.1%) matches these pages. Standard errors, the
review-outcome baselines and pre-period estimates were not available. Because
the estimand changed (month-12 rather than pooled), the two editions' figures are
not directly comparable, and substituting "+56.1%" for "about 49%" would mix an
unreviewed summary with a different estimand.

State: unchanged, `Needs re-review` / `Needs re-verification` / —. Uses
unchanged, in particular: `README.md` line 19 ("about **49% longer** elapsed
time from PR submission to merge", undated, links the 4 August brief) and the
README evidence table ("Chen–Stratton, August 2026"); `report/01_the_illusion.md`
(opening, "+3.45 days from a 7.03-day baseline", sources list, all dated 4
August/August 2026); `report/02_broken_mechanics.md` (four uses, "August 2026");
register E-CHEN-STRATTON (with its #146 edition note), comparison C2, the
versions table, the COD-1, REV-1 and REV-2 matrix rows and assessment sentences
(marked superseded since #146); `REFERENCES.md` ("4 August 2026");
`evidence/primary/README.md` ("pinned August 2026 working paper"); the Faros
brief's comparison with Chen–Stratton. The brief gains a dated "Flow C
re-review attempt — 2026-11-29, #158: blocked by access" section.

**COD-1 and REV-1 (AC-3).** Not reassessed against the new edition, because the
new edition was not re-reviewed. Both keep their verdicts and rows; the Code and
Review cards gain a dated "Assessment after #158, 2026-11-29" paragraph that
says so. No verdict proposal is made. (The #146 record's note that a later
upgrade limited to review elapsed time "could be considered after the Flow C
re-review of Chen–Stratton" remains open for that re-review.)

## What changed

- `evidence/primary/2025-metr-task-horizon.md`: front matter unchanged
  (Needs re-review / Needs re-verification / —, see above); new current section with version
  table, access limits, v1→v4 changes, re-checked findings, funding and
  bearings; the #146 Flow C section and the v1 assessment are kept and marked as
  history.
- `evidence/SOURCES.md`: P-2025-02 row (citation and scope note; states unchanged).
- `README.md`, `report/02_broken_mechanics.md`,
  `report/appendices/mechanism-hypotheses.md`, `REFERENCES.md`,
  `evidence/primary/README.md`: METR uses as in the trace; two dated #158
  assessment paragraphs in the register.
- `evidence/primary/2026-chen-stratton-firm-production.md`: dated blocked-attempt
  section; state unchanged.
- `CHANGELOG.md`, `governance/memory.md`: dated entries.
- `governance/work-records/2026-11-29-issue-158-flow-c.toml`: work record,
  `independent_review = "Corrections required"` as a pre-review placeholder.
- `governance/repository-intelligence/agent-context.json`: regenerated.
- This record.

## Completion checklist (P-2025-02; author's check, before independent review, for the later final verification)

- [x] Current `AGENTS.md` and mandatory playbooks were read before work.
- [x] Correct source version and source-ground-truth fields were checked (v4, with v1–v3 history; limits above).
- [x] Reviewed, indexed evidence brief exists.
- [x] Every repository mention, attributed number, uncited paraphrase, diagram, caption, summary and implicit protocol dependency was searched and inspected.
- [x] Inspectable claim-to-source trace exists for every material use (M158-01 to M158-21).
- [x] Numbers, units, populations, periods, uncertainty checked (3.5 / 8 minutes are means per run; "about seven months" against 207 days).
- [x] Claim strength and nearby argument fit match source design and scope (no wording strengthened).
- [x] Applicable source hypothesis comparisons (C8) match the original results and every material use.
- [x] Report, README claims/tables/diagrams/maps and neighbouring conclusions assessed.
- [x] Protocol implications: **No protocol change**.
- [x] No substantive change requiring separate approval (version identity and locators only; verdicts retained).
- [x] `Current use` records actual locations.
- [x] Brief, registry, index, `REFERENCES.md`, links, versions synchronized.
- [ ] Independent review is `Confirmed` — pending.
- [x] Brief and registry have matching status and date (reset states in this change).
- [ ] No unresolved correction or human decision remains — pending review.

P-2026-04: checklist not run; re-review blocked at the source-ground-truth step.

## Issue acceptance mapping

- AC-1: P-2025-02 met (pending review; state restoration in a later final verification PR); P-2026-04 **not met** (blocked).
- AC-2: P-2025-02 met (pending review); P-2026-04 **not met** (uses unchanged).
- AC-3: **not met** — COD-1/REV-1 cannot be reassessed without the re-review; retained.
- AC-4: **not met in this PR** — the transition gate does not allow `Verified` in the same change as the identity update (V1 same-PR path unavailable); review pending; for P-2026-04 not reachable.

## Follow-ups

- Obtain the full 19 November 2026 Chen–Stratton PDF through a route that yields
  the whole document (a maintainer-supplied copy, or a read-only GitHub-hosted
  access check with SHA256, as #110 did for NBER), then rerun its Flow C
  re-review and re-audit: README line 19 first, then chapters 1–2, E-CHEN-STRATTON,
  C2, the COD/REV matrix rows and sentences, `REFERENCES.md`, the primary index
  and the Faros brief comparison. Reassess COD-1 and REV-1 then (AC-3).
- After this PR is confirmed and merged: a final verification PR for P-2025-02
  (Reviewed brief / Verified / date), up to date with `main` and merged by merge
  commit.
- #158 stays open after this PR; P-2026-04 remains under Flow C.
- The independent reviewer should re-check the v4 strings and the absence of
  v1's 149/133 statement in the unread tail (Appendices H.7–J).

## Correction round 1 (2026-11-29)

The independent review of ed29482 (`governance/reviews/issue-158-2026-11-29-independent-review.md`) returned Corrections required with three findings in the P-2025-02 brief. None of them reaches a repository use.

1. 80% horizon: the v1 wording is now "roughly 5x shorter" (§1) and "approximately 5x shorter than the 50% horizons" (§8.3) with the 213-day 80% doubling (§4.2.1). v4 is recorded as giving both "roughly 5x" (§1) and "4-6x" (§3.2.1). The implementation table row is corrected too.
2. Trend bullet: "2024–2025 models 143 days" now reads "a fit on 2024 models gives 143 days (§4.1)".
3. Forecast row: the v1 dates (late 2028 to early 2031, central late 2029) are given, and the v4 inconsistency between §1 and the Discussion/§5 is recorded. "Not adopted" stands.

Finding 4 (unread Appendices H.7–J) is disclosed. It must be resolved, or accepted by the maintainer, before the final verification PR sets `Reviewed brief`. Finding 5 (two-PR path) is the gate-compatible state and is kept.

Next: independent review of this delta; then a record-only commit.

## Correction round 2 (2026-11-29)

The repeat review of dc307ea (`governance/reviews/issue-158-2026-11-29-rereview.md`) found two locator errors.

6. The v4 central estimate "mid-2029" is now located in §5 ("80% CI width about 2 years, central estimate mid-2029"), not §1, in both the brief and this record.
7. In this record, §8.3's wording is quoted as "approximately 5x shorter", separately from §1's "roughly 5x shorter".

Next: independent review of this delta; then a record-only commit.

## Closing note (2026-11-29)

Review 3 (`issue-158-2026-11-29-review-3.md`) confirmed head d33943f. A Codex finding on PR #160 then showed that status statements still said review was pending. They were synced in 6e0367d and its follow-up, and checked in review 4 and its repeat. Earlier "pending" and "Next:" lines in this record are dated history.
