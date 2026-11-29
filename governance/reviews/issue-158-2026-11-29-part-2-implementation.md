# Issue #158 (part 2) implementation record — METR appendices and final verification; Chen–Stratton 19 November edition

Date: 2026-11-29. Owning issue: [#158](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/158)
(parent [#146](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/146)).
Live plan: [#143](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143).
Branch `issue-158-flow-c-part-2`, from `main` at `c56bd54` (merge of PR #160,
#158 part 1). Part 1 record:
[issue-158-2026-11-29-implementation.md](issue-158-2026-11-29-implementation.md).

This is the author's record, written before independent review. It does not
state that anything is reviewed, verified, merged or ready for merge.

## Start-of-work declaration

- Active issue and plan: #158; #143. Scope approval: the maintainer's "Роби" of
  2026-11-29 for #158. Decision card on P-2025-02, answered "Ні, спершу
  дочитати" (2026-11-29): Appendices H.7–J must be read before verification.
  Maintainer uploads of 2026-11-29: the full arXiv v4 PDF of P-2025-02 and a text
  extract of the 19 November 2026 Chen–Stratton edition.
- Primary flow: **Flow C — Changed source**, P-2025-02 and P-2026-04.
- Evidence review: yes for both (P-2025-02 completion of the unread tail;
  P-2026-04 full re-review). Integration audit: yes, every use of both.
- Content synchronization assessment: yes (registry, briefs, index, references,
  README, chapters 1–2, register).
- Independent reviewer: not in this session; proposed: another Claude model in
  a clean session without these notes.
- Substantive change: report and README figures change to the current edition,
  within #158 AC-2 as approved. No verdict changes; one conditional verdict
  proposal is recorded below for the maintainer, not implemented.
- Read: `AGENTS.md`, `governance/status-model.md`,
  `governance/integration-audit.md`, `governance/hypothesis-evaluation.md`, the
  part 1 record and its five review records, both briefs, the registry rows, and
  every use listed in the traces below.
- Branch currency: `origin/main` = `c56bd54`, the branch base.

Uploaded material was treated as source text only (read with `sed`/`grep`;
nothing in it was executed).

## P-2025-02 — appendices H.7–J and final verification

**Copy used.** `/tmp/src/metr-v4.pdf`, SHA256
`29216eb3af4daa417666757a462ab7c7b5f8c18c188ee5a56e258b04116211f7`, 6,195,770
bytes, 45 pages; title *Measuring AI Ability to Complete Long Software Tasks*;
stamp "arXiv:2503.14499v4 [cs.AI] 10 Jul 2026"; 26 printed authors including
Chris Painter. Its `pdftotext -layout` extraction (SHA256
`1340ee69337c95f035e8844454d3fcef9871fac94422d168a89748a7f492b63b`) is
byte-identical to a fresh extraction with poppler 24.02.0. arxiv.org was not
reachable, so the copy is identified by content, not compared with arXiv's file.

**Everything after H.6 (pp.38–45).** Tables 10–11 (messiness definitions); H.7
randomized file names (one HCAST task; o1 34% → 50% success on the scrambled
variant, baseliner time 24 → 53 minutes; "only one limited example"); H.8
cross-model correlation of success (0.71) and of excess success (0.38); Figures
20–26 (captions); I code availability (partial); J author contributions,
including "Chris Painter suggested substantial framing and presentation
changes". No funding source is named anywhere. The v1 "149 total / 133
baselined" statement does not appear in v4.

**Effect on uses.** None. The horizon definition, "about seven months" (207
days, 95% CI 166–240), and the Appendix C.2 scoring finding are unchanged by the
tail. One brief statement is corrected: page 1 prints the NeurIPS template
footer "Preprint. Under review."; publication status still rests on the arXiv
journal reference and the proceedings page.

**Re-audit.** M158-01 to M158-21 (part 1 trace) re-checked against the full text:
all fit, no wording change. One sync change: the register's E-METR-Horizon
version note, which said the state "stays `Needs re-review`", now says the
appendices were read and points to the registry. Matrix rows retained.

**State.** Registry and brief: Reviewed brief / Verified / **2026-11-29**; brief
`independent_review = "Confirmed"` on the head under review, per the #153/#146
pattern. The registry citation cell is unchanged from `main`, so the transition
gate does not see an identity change (checked; see *Checks*). The work record
keeps the `"Corrections required"` placeholder, so the Repository Gate is
expected to fail on this head by design until a record-only commit after a
`Confirmed` review. The PR must merge by merge commit, up to date with `main`.

## P-2026-04 — version comparison

Object: maintainer-supplied text extract of the 19 November 2026 edition, SHA256
`dbd7eea48b51c6f2b89612e0459b3c7013ad024110c2a06d4f43318b7e0fb32e`, 5,646 lines,
printed pp.1–122. Not the PDF; figure plots are absent, so pre-period points and
graph-only confidence intervals cannot be read. The full comparison table is in
the [brief](../../evidence/primary/2026-chen-stratton-firm-production.md#what-changed-from-the-4-august-edition).
Key figures (agents unless stated):

| Item | 4 August 2026 (pooled) | 19 November 2026 | Which statistic |
| --- | --- | --- | --- |
| Sample | 718 firms, 725,938 workers, Jan 2021–Mar 2026 | 655 firms, 720,542 workers, Jan 2021–Aug 2026 | — |
| Added lines | +1,494.39 (582.83) on 5,016.57, +29.8% | +2,113.65 (1,401.59) on 4,806.06, +44.0%, marginally insignificant; pooled +1,084.59 (715.68), +22.6% | 19 Nov text: month 12 |
| Commits | +4.57 (1.12) on 22.58, +20.2% | +9.51 (3.50) on 26.43, +36.0%; pooled +3.99 (1.79), +15.1% | month 12 |
| PRs opened | +1.22 (0.29) on 5.34, +22.8% | +1.73 (0.58) on 4.83, +35.7%; pooled +0.79 (0.28), +16.4% | month 12 |
| Issues resolved | +0.12 (0.17) on 3.67, +3.3% (−5.8% to +12.4%) | +0.35 (0.22) on 2.55, +13.7% (−3.2% to +30.6%; authors: rule out > 30.7%); pooled +0.16 (0.12), +6.3% (−2.9% to +15.5%) | month 12 |
| Submission to merge | +3.45 days (1.60) on 7.03, +49.1% (+0.31 to +6.59 days) | +1.99 (0.64) on 3.56, 56.1% (+0.74 to +3.24 days); pooled +1.09 (0.35), +30.6% (+0.40 to +1.78 days) | month 12 |
| Wait to first human comment | — | +1.67 days on 2.78, 59.9% (PRs with a comment; SE not printed) | month 12 |
| First comment to merge ("active review") | — | +2.33 days on 3.98, 58.5% (same subset; SE not printed) | month 12 |
| Formal change requests | +11.84 pp (1.01) on 13.00% | +1.07 pp on 2.77%, 38.5%, marginally insignificant | month 12 |
| Comments per PR | +0.58 (0.11) on 1.66, +34.9% | +0.629 on 1.63, 38.6% (significance not stated) | month 12 |
| Share of PRs with a comment | — | +4.61 pp on 35.17%, 13.1%, marginally insignificant | month 12 |
| Reviewer participation | +4.14 pp (1.28) on 29.42% | not reported | — |
| Jira bug reports | — | −0.06 (0.15) on 1.09; pooled −0.02 (0.08); no significant change | month 12 |
| Engineering employment (log) | −0.04 (0.05) | −0.03 (0.07); pooled −0.02 (0.03) | month 12 |
| AI review tools | near 80% of firms by March 2026 | 79.1% by July 2026; 23.3% of comments, 10.8% of PRs | descriptive |

Derived percentages and normal intervals are this author's, from printed rounded
values. The merge-time baseline halves between editions under the same outcome
name; the text does not explain it.

## Per-use audit trace (P-2026-04)

Searches: `P-2026-04`, `Chen`, `Stratton`, `Jellyfish`, `jellyfish`, `fion.ac`,
`49%`, `49.1`, `3.45`, `7.03`, `718`, `725,938`, `23% more`, `30% more`,
`−6% to +12%`, `change request`, `reviewer participation`, `merge time`,
`submission-to-merge`, `firm study`, `e-chen-stratton`, anchors into the brief;
across `README.md`, `report/`, `protocols/`, `REFERENCES.md`, `evidence/`,
`DOCTRINE.md`, `GLOSSARY.md`, `TERMINOLOGY_AND_ATTRIBUTION.md`, `SCOPE.md`,
`governance/` (dated review records excluded).

| ID | Location | Before | 19 Nov locator and check | Fit | Action (after) |
| --- | --- | --- | --- | --- | --- |
| CS-01 | `README.md` l.19 | "about **49% longer elapsed time from PR submission to merge** after agent adoption. Non-random adoption and pre-adoption trends limit causal interpretation" | §5.2 p.37; Fig. 7A p.55: month 12 +1.99 on 3.56 (56.1%); pooled +1.09 (≈31%); wait +59.9% | Outdated figure and estimand | "twelve months after agent adoption, about **56% longer** … (1.99 days on a 3.56-day baseline; about 31% averaged over the post-adoption months), with longer waits for a first reviewer comment. Non-random adoption, and a pre-trend check reported only for added lines, limit causal interpretation" |
| CS-02 | `README.md` evidence table | "August 2026 … more formal change requests, comments and reviewer participation … pre-period movements" | §5.2 pp.37–38 | Change requests marginally insignificant; participation not reported | "19 November 2026 edition … longer … elapsed time (both the wait for a first reviewer comment and the time after it) and more comments per PR; the rise in formal change requests is marginally insignificant … pre-trend check reported only for added lines" |
| CS-03 | `report/01_the_illusion.md` opening ¶ (l.42) | "4 August 2026 … 30% more added lines and 23% more submitted PRs … 3.45 additional days … 7.03-day baseline … 49% longer … visible pre-adoption movements" | Fig. 3D/F p.51; Fig. 4B p.52; Fig. 7A | Outdated | "19 November 2026 edition … twelve months after agent adoption, roughly 36% more submitted PRs and 36% more commits … completion (13.7%) … 1.99 additional days … 3.56-day baseline … 56% longer (about 31% averaged …) … longer waits … more comments per PR"; last sentence: "pre-trend check only for added lines" |
| CS-04 | same, l.58 "More review is not necessarily failed review" | Source interpretation allows stricter standards | §3.1 p.19 (senior review for complex changes); p.5 interview (new approval rules) | Fits | Keep; anchor now points to the current interpretation section |
| CS-05 | same, "Firm Evidence" ¶1 (l.404) | pooled ≈30% lines, 23% PRs; issues ≈3% (−6% to +12%); Figures 6–7 pp.39–40 | Figs. 3–4 pp.51–52 | Outdated | month 12: 36% PRs, 36% commits; lines 44% marginally insignificant; issues ≈14% (−3% to +31%); pooled +16% vs +6% |
| CS-06 | same, ¶2 (l.406) | pooled +3.45 days on 7.03; more change requests, comments, reviewer participation; Figures 11–13 | Fig. 7 p.55; §5.2 | Outdated | +1.99 on 3.56 (pooled +1.09); wait and post-comment time; comments per PR; change requests marginally insignificant; bug reports null; "active review" is elapsed |
| CS-07 | same, ¶3 (l.408) | "visible pre-period movements. Earlier assistant estimates do not show …" | §4.4 p.32; App. Fig. A14 p.82 | Pre-period statement not checkable for this edition | "pre-trend check only for added lines, and the review measures have none (the 4 August edition showed visible pre-period movements). Assistant estimates do not show significant increases …" |
| CS-08 | same, sources list (l.475) | "4 August 2026 Job Market Paper" | Title page | Outdated | "19 November 2026 edition; 4 August 2026 edition as history" |
| CS-09 | `report/02_broken_mechanics.md` l.16 | "longer submission-to-merge elapsed time and more formal change requests and comments" | §5.2 | Change requests marginally insignificant | "… including a longer wait for a first reviewer comment, and more comments per PR" |
| CS-10 | same, l.91, l.154 source lists | "August 2026" | — | Outdated date | "19 November 2026 edition" |
| CS-11 | same, l.127 | No figure; "adds review-process observations" | §5 | Fits | Keep |
| CS-12 | Register E-CHEN-STRATTON | 4 Aug figures; #146 edition note | §§4–5; Figs. 3–4, 7; A12–A13 | Outdated | Rewritten for 19 Nov; dated edition note keeps 4 Aug figures as history and supersedes the #146 note |
| CS-13 | Register *Versions and comparison rules* row | "4 August 2026 working paper; §§2–3; Figures 6–7, 11–13" | — | Outdated | 19 Nov object and locators, 4 Aug kept in parentheses |
| CS-14 | Register comparison C2 | 718 firms; pooled 4 Aug figures; "Formal change requests, comments and reviewer participation also rise"; ALT-2/1 "More reviewers"; ALT-5 "Material pre-period movement" | as above; Table 4 p.62; Table 5 p.63 | Outdated | 655 firms; month-12 figures with pooled merge time; ALT-3 adds null bug reports and marginal change requests; ALT-2/1 now names the model-inferred labor shift; ALT-5 names the added-lines-only pre-trend check; 4 Aug figures kept as history |
| CS-15 | Register H0-B "Assessment after #87" | "more formal change requests and comments, and broader reviewer participation" | §5.2 | Dated history, now partly superseded | Kept; dated edition note added after it |
| CS-16 | Register H0-A #87, assessment history l.127, Independence section | No figures | — | Fits (NBER citation still the May edition, p.116) | Keep |
| CS-17 | Register Code card, COD #146 ¶ | 4 Aug "+23% PRs … +3% (−6% to +12%)", marked superseded | — | Dated history | Kept; new "Assessment after #158 (part 2)" paragraph |
| CS-18 | Register Review card, REV-1 #146 ¶ and REV-2 #146 ¶ | 4 Aug figures, pretrend, "near-80%", marked superseded | — | Dated history | Kept; new "Assessment after #158 (part 2)" paragraphs |
| CS-19 | COD-1 matrix row | `Supports` / `Moderate` | see reassessment | Fits | Retain |
| CS-20 | REV-1 (process) row | `Supports` / `Moderate` | see reassessment | Fits | Retain |
| CS-21 | REV-1 (mechanism) row | `Cannot distinguish` / `Moderate` | see reassessment | Fits | Retain |
| CS-22 | REV-2 row | `Cannot distinguish` / `Weak` | §5.3 p.39 | Fits | Retain |
| CS-23 | `REFERENCES.md` | "4 August 2026 … 78-page original" | Title page | Outdated | 19 Nov edition current, 4 Aug history; 122 pages, maintainer text extract |
| CS-24 | `evidence/primary/README.md` | "pinned August 2026 working paper" | — | Outdated | "19 November 2026 edition (maintainer-supplied text extract), with the 4 August 2026 edition as history" |
| CS-25 | `evidence/SOURCES.md` row | 4 Aug reviewed; 19 Nov not yet reviewed; scope "pre-period movements" | — | Outdated | Citation → 19 Nov edition with extract hash and 4 Aug history; scope note updated; states unchanged (gate); `Current use` unchanged |
| CS-26 | `evidence/primary/2025-faros-ai-productivity-paradox.md` comparison | "Chen–Stratton (firm telemetry, also longer review elapsed time)" | §5.2 | Fits | Keep (no change to a P-2025-11 use) |
| CS-27 | `evidence/primary/2026-writing-code-vs-shipping-code.md` (P-2026-01) l.147–152 | Approval history of the comparison | — | History | Keep |
| CS-28 | Brief's NBER comparison table | 4 Aug column | p.116 | History | Kept as history; current section adds an edition note, NBER column untouched |
| CS-29 | `CHANGELOG.md`, `governance/memory.md` older entries | Dated history | — | Historical | Keep; new dated entries |
| — | `protocols/`, `DOCTRINE.md`, `GLOSSARY.md`, `TERMINOLOGY_AND_ATTRIBUTION.md` | No use found | — | — | No protocol change |

`Current use` (`README.md`; `report/01_the_illusion.md`;
`report/02_broken_mechanics.md`; `report/appendices/mechanism-hypotheses.md`;
`REFERENCES.md`) matches the actual locations and is unchanged.

**Neighboring P-2026-01 text.** Chapter 1's firm section and C2 sit next to NBER
text; no NBER claim, figure or wording changed. The reviewer should confirm that
this does not amount to a changed P-2026-01 use (Flow D).

## Reassessment of COD-1 and REV-1 (AC-3)

Paragraphs "Assessment after #158 (part 2), 2026-11-29" are added to the Code
and Review cards. No verdict and no matrix row changes.

- **COD-1 (Provisional support, retained).** The new edition widens the
  activity/completion contrast in point estimates (PRs +35.7% vs issues +13.7% at
  month 12), but the reasons the verdict was not raised after #146 remain: Jira
  resolution is not correct accepted useful change, no difference test (the issue
  upper bound lies inside the PR interval), a pre-trend result stated in the
  text only for added lines (the completion event study's pre-period
  coefficients are plotted but not inspected from the extract), ALT-3/ALT-5 live. The verdict-table definition of a stronger verdict is
  not met. **No proposal.**
- **REV-1 review-process component (Provisional support, retained).** Scope:
  review elapsed time is longer with AI or agent adoption (association). The new
  edition adds direct elapsed decompositions (wait to first human comment,
  first comment to merge). Two independent `Supports` / `Moderate` families
  (`jellyfish-firm-telemetry`, `cmu-vasilescu-group`) converge on elapsed review
  time. Why not now: (1) P-2026-04 stays `Needs re-review` in this change, and
  the #146 practice uses only `Verified` sources for verdicts; (2) a pre-trend test
  result is stated in the text only for added lines (p = 0.624); the review
  outcomes' event-study pre-period coefficients are shown in Figure 7A–B (from
  month −8) but could not be inspected from the text extract; only the
  Figure 7C–D decomposition has no pre-period; the 4 August
  plots showed pre-period movement in merge latency; (3) the merge-time baseline
  halved between editions without explanation; (4) SEs for the decomposition are
  not printed.

  **Conditional proposal for the maintainer (not implemented).** After (a) the
  19 November PDF's Figure 7A and the review event-study plots are inspected for
  pre-period movement, and (b) both moderate families' sources, P-2026-04 (Chen–Stratton)
  and P-2026-12 (He et al., currently Needs re-verification), are Reviewed
  brief / Verified (the #146 practice uses only `Verified` sources for
  verdicts), consider moving REV-1's review-process component to **Plausible —
  triangulated**, with its scope narrowed explicitly to *longer review elapsed
  time (including waiting for a first reviewer comment) associated with AI or
  agent adoption in the observed settings*. Rationale: two independent moderate
  families with convergent results on the same measure, which the verdict table
  allows when methodological adequacy and contrary evidence are addressed
  (He et al.'s receding 90th-percentile cycle time and Chen–Stratton's assistant
  nulls would stay listed as limiting evidence). Alternatives: no change (keep
  Provisional support until a pre-trend-checked second edition or a third
  family); or retain and narrow the scope wording only. Recommended: no change
  now; revisit after (a) and (b). Reversible; affects the Review card, its matrix
  label and the edition criterion mapping only.
- **REV-1 mechanism and consequences (Open, retained).** Model-derived labor
  shift and quality channel; capacity not measured independently of the queue;
  bug reports null; no ownership measure. Row retained.

## State and the transition gate

- P-2025-02: Reviewed brief / Verified / 2026-11-29 (proposed, same-PR).
- P-2026-04: the registry citation cell changes to the 19 November edition, a
  changed source identity, so the gate requires Needs re-review / Needs
  re-verification / —. Those states are kept in registry and brief, although the
  brief and audit are complete for review. `Reviewed brief` / `Verified` needs a
  separate final verification PR after this change is confirmed and merged.

## Checks

Recorded in the PR and the handoff report (all with `PYTHONDONTWRITEBYTECODE=1`).

## Completion checklist

P-2025-02 (for the proposed same-PR verification; author's check before review):

- [x] Current `AGENTS.md` and mandatory playbooks were read before work.
- [x] Correct source version and source-ground-truth fields were checked (full v4 PDF, SHA256 above).
- [x] Reviewed, indexed evidence brief exists.
- [x] Every repository mention, attributed number, uncited paraphrase, diagram, caption, summary and implicit protocol dependency was searched and inspected (part 1 trace re-checked).
- [x] Inspectable claim-to-source trace exists for every material use.
- [x] Numbers, units, populations, periods, uncertainty checked.
- [x] Claim strength and nearby argument fit match source design and scope.
- [x] Applicable source hypothesis comparisons (C8) match the original results and every material use.
- [x] Report, README claims/tables/diagrams/maps and neighboring conclusions assessed.
- [x] Protocol implications: **No protocol change**.
- [x] No substantive change requiring separate approval (state sync only).
- [x] `Current use` records actual locations.
- [x] Brief, registry, relevant index, `REFERENCES.md`, links, versions and removed claims synchronized.
- [ ] Independent review is `Confirmed` — pending.
- [x] Brief and registry have matching status and date.
- [ ] No unresolved correction or human decision remains — pending review.

P-2026-04 (not proposed for `Verified` in this change):

- [x] Current `AGENTS.md` and mandatory playbooks were read.
- [x] Source version checked: 19 November 2026 edition, from a maintainer-supplied text extract (not the PDF; plots unavailable).
- [x] Brief rewritten for the current edition, 4 August kept as history.
- [x] Every use searched and inspected (CS-01 to CS-29).
- [x] Claim-to-source trace for every material use.
- [x] Numbers, units, statistic (month 12 vs pooled), populations, periods, uncertainty checked.
- [x] Claim strength fits design (elapsed time not labor; marginal results labelled).
- [x] C2 and the matrix rows match the original results.
- [x] README, report and register assessed.
- [x] Protocol implications: **No protocol change**.
- [x] Report figure changes are within #158 AC-2 as approved; no verdict change.
- [x] `Current use` records actual locations.
- [x] Brief, registry, index, `REFERENCES.md` synchronized.
- [ ] Independent review `Confirmed` — pending.
- [x] Brief and registry match (Needs re-review / Needs re-verification / —).
- [ ] No unresolved decision — the REV-1 proposal awaits the maintainer; the pre-period plots remain uninspected.

## Issue acceptance mapping

- AC-1: P-2025-02 met (pending review); P-2026-04 met from a text extract
  (pending review; plots not inspected).
- AC-2: met for both (pending review).
- AC-3: met — reassessed, retained, one conditional proposal for the maintainer.
- AC-4: P-2025-02 reachable in this PR (pending review and merge commit);
  P-2026-04 needs a later final verification PR (gate).

## Follow-ups

- Independent review of this head; then the record-only commit.
- Obtain the 19 November PDF (or images of Figure 7A and the review event
  studies) to inspect pre-period movement; then a final verification PR for
  P-2026-04.
- Maintainer decision on the conditional REV-1 proposal.
- Reviewer to confirm that the Chapter 1 and C2 edits do not change a P-2026-01
  use.
- Dates: every date in this change is 2026-11-29, the date of the maintainer
  decisions, the uploads and this work. (A first draft used 2026-11-30 for the
  records and the proposed `Last verified`; that was corrected before review.)

## Correction round 1 (2026-11-29)

The [independent review](issue-158-2026-11-29-part-2-review.md) of head
`8aff2a6` returned `Corrections required` (findings 4–8 and an addition under
finding 9). Every correction is applied in one commit, which also adds the review
record unchanged. Every statement below was re-checked against the text extract
(SHA256 `dbd7eea4…e0fb32e`). No number, state, verdict or matrix row changes, and
no P-2025-02 file changes.

| Finding | Fix |
| --- | --- |
| 4 — pre-period wording presented an access limit as a property of the paper | p.30: the authors assess parallel trends "by examining pre-period coefficients, displayed in the results"; Figures 4A–B, 5, 7A and 7B (pp.52–53, 55) and A12 (p.80) have event-time axes from month −8. Each use now says that a pre-trend test result is stated in the text only for added lines (p = 0.624, §4.4 p.32); that the review event studies' pre-period coefficients (Figure 7A–B, from month −8) are plotted but could not be inspected from the text extract; and that only the Figure 7C–D decomposition has no pre-period. Changed: chapter 1 l.42 and l.408; README l.19 and evidence-table row; `evidence/SOURCES.md` scope cell; register E-CHEN-STRATTON, the Code card and Review card "Assessment after #158 (part 2)" paragraphs; the brief's identification paragraph, *Limitations* and ALT-5 bearing; this record's COD-1 and REV-1 reasons. C2's ALT-5 row is unchanged, as the review allows. |
| 5 — "much smaller" | Chapter 1 l.42: "much smaller and statistically uncertain" → "smaller and statistically uncertain". |
| 6 — "averaged over the post-adoption months" | The extract prints "Pooled β = …" beside each event study and does not define it. Uses now name it as the paper does: README l.19 and chapter 1 l.42 "about 31% averaged over the post-adoption months" → "pooled post-adoption coefficient … about 31%"; chapter 1 l.404 and register Code card "averaged/pooled over the post-adoption months the contrast is" → "the pooled post-adoption coefficients give"; chapter 1 l.406 "pooled over the post-adoption months, +1.09 days" → "pooled post-adoption coefficient, +1.09 days"; register E-CHEN-STRATTON "pooled over the post-adoption months:" → "pooled post-adoption coefficients:". Brief: the units note says the statistic is printed as "Pooled β" and not defined; *Reporting ambiguities* gains item 8 (other uses of "pooled": "the pooled specification", p.33; "the pooled estimates", Figure A9 notes; whether it averages months 0–12 or includes the binned tail is not stated). |
| 7 — bug-report locator | Chapter 1 l.406 locator now reads "Figure 7, p55; §4.5, p34; App. Figure A12, p80; source measures" (§4.5 bug-report paragraph on p.34; Figure A12B, p.80). |
| 8a — tercile test | Brief heterogeneity bullet: "whether the tercile difference is statistically tested is not given in the text" → the authors say they report each group's last-month effect and "test whether it is equal across groups" (§5.4, pp.39–40); the test results are not readable from the extract. |
| 8b — moments | Brief *Model*: "six month-12 moments" → six moments measured as App. G.2 describes (p.108): percent changes from the last post-period of the event study, rates from the slope between the first and last post-periods, the bug-rate change in levels. |
| 9 — REV-1 proposal | Condition (b) now requires both moderate families' sources, P-2026-04 and P-2026-12 (He et al., `Needs re-verification` / — in the registry), to be Reviewed brief / Verified, keeping the #146 practice. The proposal is otherwise unchanged and still not implemented. |

The *Per-use audit trace* table above keeps the "Action (after)" text written before
review. For CS-01, CS-02, CS-03, CS-05, CS-06, CS-07, CS-12 and CS-25, the wording
in this round replaces the quoted pre-period, "averaged over" and locator text.
The work record keeps `independent_review = "Corrections required"`.

Next: independent review of this delta; then a record-only commit.
