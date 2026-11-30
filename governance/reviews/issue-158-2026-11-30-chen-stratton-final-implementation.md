# Issue #158 — Chen–Stratton final verification: PDF provenance, event-study pre-periods, and the REV-1 proposal

Date: 2026-11-30. Owning issue: [#158](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/158)
(parent [#146](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/146)).
Live plan: [#143](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143).
Branch `issue-158-chen-stratton-final`, from `main` at `64f5096` (merge of PR
#164). Previous records:
[part 2 implementation](issue-158-2026-11-29-part-2-implementation.md),
[part 2 review](issue-158-2026-11-29-part-2-review.md),
[part 2 re-review](issue-158-2026-11-29-part-2-rereview.md).

This is the author's record, written before independent review. It does not
state that anything is reviewed, verified, merged or ready for merge.

## Start-of-work declaration

- Active issue and plan: #158; #143. Scope approval: the maintainer's "Роби" of
  2026-11-29 for #158; the maintainer's PDF upload of 2026-11-30 ("Бери архів").
- Primary flow: **Flow C completion and final verification**, P-2026-04 only.
  PR #161 (#158 part 2) re-reviewed the 19 November 2026 edition from a text
  extract and changed the registry citation, so the source stayed Needs
  re-review / Needs re-verification / —. The one item that blocked final
  verification was the uninspected event-study plots.
- Evidence review: completion of the re-review (plots). Integration audit: every
  use carrying the #161 pre-period wording re-checked and updated; every other
  use re-checked against the PDF for unchanged fit.
- Content synchronization assessment: required (report, README, register,
  registry, brief, references, primary index).
- Independent reviewer: not in this session; proposed: another Claude model in
  a clean session without these notes.
- Substantive change: the replacement of "could not be inspected" with what the
  plots show changes the stated limits of a load-bearing claim. It stays within
  #158 AC-1/AC-2 (re-review and re-audit of every use) as approved. No verdict
  or matrix row changes.
- Read: `AGENTS.md`, `governance/status-model.md` (same-PR final verification),
  `governance/integration-audit.md` (checklist), the three part 2 records, the
  P-2026-04 brief and registry row, and every use listed below.
- Branch currency: `origin/main` = `64f5096`, the branch base.

The PDF and its extraction were treated as untrusted data: read with
`pdftotext`, `pdftoppm` and `pdftocairo`, and parsed by a script kept outside
the upload directory and run with `python3 -I`. Nothing in the upload was
executed.

## PDF provenance and comparison with the extract

- **Byte-level copy.** `jellyfish.pdf`, uploaded by the maintainer in a zip
  archive on 2026-11-30. SHA256
  `56cdeb6df4f0da8777bdbd13cbdc1489ff0c3143fb3926b89c0afb1bed3c6bb9`; 122
  pages; producer pdfTeX; CreationDate 2026-11-20 02:00 UTC; title page
  "Current: November 19, 2026", "First: January 7, 2026". `fion.ac` is still
  refused by the egress proxy, so the copy is identified by content, not compared
  with the server's file.
- **Extract used in #161.** SHA256
  `dbd7eea48b51c6f2b89612e0459b3c7013ad024110c2a06d4f43318b7e0fb32e`, 5,646
  lines (a second copy, `jellyfish2.txt`, is byte-identical).
- **Comparison** with `pdftotext -layout` of the PDF (6,590 lines):
  - all 50 printed event-study statistic lines ("Baseline mean …, β12/β16 …,
    Pooled β …") are identical after whitespace normalization;
  - "Baseline mean" (32) and "Pooled" (52) occur equally often;
  - key strings occur equally often: "Current: November 19, 2026", 720,542,
    "655 firms", 445M, "1.99 days, or 56.1%", "Baseline mean = 3.56", "1.67
    days, or 59.9%", "displayed in the results", 79.1%, 23.3%, 30.7%, "−15.6% to
    10.5%", 0.552, 2.91;
  - word tokens 44,882 against 44,719; the multiset differences are mathematical
    notation rendering (for example "ln𝐴𝐶" against "ln 𝐴𝐶") and split
    years ("20" "26" against "2026"); number multisets differ only by those
    splits.

  The extract is a text rendering of this PDF; every figure and quotation used
  in #161 stands.

## How the plots were read

The figures are vector graphics. Each figure page was converted with
`pdftocairo -svg`. For each panel, the axis tick marks, the plotted point
markers and the interval segments were taken from the drawing coordinates and
scaled to the printed tick labels. Each reading was checked visually on 200–600
dpi renders. **Validation:** each panel's plotted end-of-window coefficient and
interval reproduce the printed β and ±1.96 × its printed SE (Figure 7A 1.993,
interval 0.729–3.257, against 1.99 and SE 0.64; 7B 0.513 against 0.51 (0.07); 3B
2,113 against 2,113.65; 3D 9.508 against 9.51 (3.50); 3F 1.725 against 1.73
(0.58); 4B 0.350 against 0.35 (0.22); 5B −0.026 against −0.03; A12B −0.062
against −0.06; A13A/B 0.719/1.081 against 0.72/1.08; A14A −0.443 against −0.44).
The intervals are therefore 95% intervals. The heterogeneity figures A21–A28
say so in their notes. Readings are accurate to about ±0.01 axis units.

## Figure-by-figure pre-period reading

Months −8 to −2, relative to month −1 (= 0). "Excl. 0" marks a 95% interval that
excludes zero.

| Figure, page | Outcome, tool | Pre-period coefficients [95% interval] | Reading |
| --- | --- | --- | --- |
| **7A, p.55** | Submission to merge (days), agents; baseline 3.56, β12 +1.99 | −8: −0.42 [−1.22, 0.38]; −7: −0.42 [−1.15, 0.31]; −6: −0.47 [−1.11, 0.18]; −5: −0.54 [−1.06, −0.02] excl. 0; −4: −0.35 [−0.79, 0.08]; −3: −0.35 [−0.64, −0.06] excl. 0; −2: −0.15 [−0.31, 0.02]. Month 0: +0.19 [0.05, 0.34] | All seven negative; upward drift from about −0.4/−0.5 to −0.15; two of seven intervals exclude zero (months −5 and −3; −5 only just) |
| **7B, p.55** | Backlog size, agents; baseline 0.51, β12 +0.51 | −0.026, −0.017, −0.012, −0.017, −0.006, −0.010, −0.019; all intervals include zero (month −2: [−0.041, 0.004]) | Flat near zero |
| 3B, p.51 | Added lines, agents | −257, +404, −21, −20, −122, −36, +27; all include zero | Flat, noisy |
| 3D, p.51 | Commits, agents; baseline 26.43, β12 +9.51 | −1.70, −0.89, −0.45, −1.31, −0.65, −0.57, −0.11; all include zero | Negative, upward drift |
| 3F, p.51 | PRs opened, agents; baseline 4.83, β12 +1.73 | −0.10, −0.03, +0.08, −0.12, +0.01, +0.01, +0.04; all include zero | Flat |
| 4B, p.52 | Jira issues resolved, agents; baseline 2.55, β12 +0.35 | −0.15, −0.10, −0.06, −0.07, −0.04, +0.04, −0.03; all include zero | Mostly negative, upward drift |
| 4D, p.52 | Epics resolved, agents | −0.009 to +0.004; all include zero | Flat |
| 5B, p.53 | Log engineering employment, agents | 0.000, −0.005, −0.016, −0.008, −0.008, −0.006, −0.003; all include zero | Flat |
| A12B, p.80 | Jira bug reports, agents; baseline 1.09 | −0.07, −0.06, −0.07, −0.05, −0.02, −0.01, 0.00; all include zero | Negative, upward drift |
| A13B, p.81 | PRs merged, agents | −0.01, +0.03, +0.10, −0.07, +0.03, +0.04, +0.04; all include zero | Flat |
| A16B, p.84 | Log LinkedIn employment, agents; β12 +0.04 | −0.021, −0.018, −0.015, −0.013, −0.011, −0.007, −0.004; all include zero (upper bounds about 0.000–0.005) | Steady upward drift, continuing after adoption |
| 3A, 3E, 4A, 4C, 5A, A12A | Assistants: lines, PRs, issues, epics, employment, bugs | no interval excludes zero; PRs slightly negative from −8 to −3 | No marked drift |
| 3C, p.51 | Commits, assistants; baseline 18.55 | −1.84, −2.29, −2.02, −1.46, −1.14, −1.29, −0.21; months −8, −7, −6, −5 and −3 exclude zero | Clearly negative, then near zero at −2 |
| A14A, p.82 | Submission to merge (days), assistants; β16 −0.44 | +0.22, +0.42, −0.07, +0.33, +0.11, +0.23, +0.33; all include zero | Mostly positive; post-period turns negative |

Also read from the PDF: the month-12 plotted 95% intervals in Figure 7C–D, whose
SEs are not printed. Wait for a first human comment: +1.67 [+0.50, +2.84] days.
First comment to merge: +2.33 [+0.77, +3.88]. Change requests: +1.07 [−0.40,
+2.54] pp. Share with a comment: +4.61 [−1.38, +10.60] pp. Comments per PR:
+0.629 [+0.20, +1.06]. These match the text's "marginally insignificant"
labels; comments per PR, whose significance the text does not state, excludes
zero.

**The reading in the handoff, checked.** "Pre-period coefficients about −0.4 to
−0.5 days at months −8 to −5 rising toward ≈ −0.15 at −2, with some intervals
(around month −3) appearing to exclude zero, i.e. an upward drift before
adoption; 7B flat near zero": **confirmed**. To be precise, the values are −0.42,
−0.42, −0.47 and −0.54 at months −8 to −5, −0.35 at −4 and −3, and −0.15 at −2.
Two intervals exclude zero, month −3 (upper −0.06) and month −5 (upper −0.02,
only just). The month −2 interval just includes zero.

**Size of the 7A drift (this record's illustration, not a test).** An unweighted
linear fit to the seven plotted pre-period points has a slope of 0.039 days per
month; with the month −1 reference (0) included it is 0.058. Extended to month
12, the drift would add about 0.50 to 0.75 days over the month −1 level. That is
roughly 25% to 38% of the 1.99-day estimate. The post-adoption coefficients rise
about 0.15 days per month, and month 0 is already +0.19. The fit ignores the
coefficients' covariance and the binned tails. No joint pre-trend test for merge
time is printed. For resolved issues the same illustration gives +0.26 to +0.30
by month 12, against the +0.35 estimate. For PRs opened it gives +0.15 to +0.20,
against +1.73. For commits it gives about +2.4, against +9.51.

The authors say they assess parallel trends "by examining pre-period
coefficients, displayed in the results" (p.30), and that remaining confounders
would generally bias estimates upward (p.30). The 7A drift is in that direction.
The text does not discuss the merge-time pre-period.

## Per-use changes (old → new)

All locations listed in the task as carrying the #161 pre-period wording, plus
two current-provenance statements. The registry citation cell is **not** changed.

| ID | Location | Old | New |
| --- | --- | --- | --- |
| F-01 | `README.md` l.19 | "Non-random adoption limits causal interpretation (the text states a pre-trend result only for added lines; the review event-study plots are not yet inspected); elapsed time is not active review labor." | "Non-random adoption limits causal interpretation: in the paper's merge-time event study, every pre-adoption coefficient is negative and they drift upward toward adoption (two of seven intervals exclude zero), so part of the increase may continue an existing trend; the text reports a pre-trend test only for added lines. Elapsed time is not active review labor." |
| F-02 | `README.md` evidence table, Chen–Stratton row | "Observational design, with a pre-trend result stated only for added lines and the review event-study plots not yet inspected, constrains causality;" | "Observational design constrains causality: the merge-time event study drifts upward before adoption, while backlog size is flat, and a pre-trend test is reported only for added lines;" |
| F-03 | `report/01_the_illusion.md` l.42 | "Adoption was not randomized; the text states a pre-trend test result only for added lines, and the review event studies' pre-period coefficients are plotted but could not be inspected from the text extract, so causal conclusions about review are limited." | "Adoption was not randomized, and in the paper's merge-time event study every pre-adoption coefficient is negative and they drift upward toward adoption (two of seven 95% intervals exclude zero), so part of the measured increase may continue an existing trend; the text reports a pre-trend test only for added lines. Causal conclusions about review are therefore limited." |
| F-04 | `report/01_the_illusion.md` l.408 | "… the merge-time and backlog event studies (Figure 7A–B) plot pre-period coefficients from month −8, but these could not be inspected from the text extract, and only the Figure 7C–D decomposition … has no pre-period (the 4 August 2026 edition showed visible pre-period movements)." | "… In the plotted event studies, merge time's pre-adoption coefficients are all negative—about −0.4 to −0.5 days at months −8 to −5, −0.15 at month −2—and drift upward toward adoption, with two of seven 95% intervals excluding zero; continuing that drift linearly would account for roughly a quarter to two-fifths of the month-12 estimate (the brief's illustration, not a test). Backlog size, added lines and PRs opened have flat pre-periods; commits, resolved issues and bug reports drift upward from below zero, with every interval including zero; the Figure 7C–D decomposition … has no pre-period ([locator and readings → brief]). The 4 August 2026 edition showed similar pre-period movements." |
| F-05 | Register E-CHEN-STRATTON | "… plot pre-period coefficients from month −8 that could not be inspected from the text extract, and only the Figure 7C–D decomposition has no pre-period." | "In the merge-time event study (Figure 7A, inspected in the PDF on 2026-11-30) every pre-adoption coefficient is negative, from about −0.4 to −0.5 days at months −8 to −5 to −0.15 at month −2, an upward drift with two of seven 95% intervals excluding zero; part of the increase may therefore continue an existing trend. The backlog event study (Figure 7B) is flat before adoption, and the Figure 7C–D decomposition has no pre-period." |
| F-06 | Register Code card, "Assessment after #158 (part 2)" | "(the completion event study's pre-period coefficients are plotted but could not be inspected from the extract)" | "(in the plots, inspected in the PDF on 2026-11-30, PRs opened are flat before adoption, while resolved issues drift upward from about −0.15 to near zero with every interval including zero, so a continued drift would account for much of the month-12 issue estimate)"; plus a dated "Update after the #158 Chen–Stratton final verification, 2026-11-30" paragraph (COD-1 and row retained) |
| F-07 | Register Review card, "Assessment after #158 (part 2)" | "the merge-time event study's pre-period coefficients (Figure 7A, from month −8) could not be inspected from the text extract, the decomposition has no pre-period at all" | "in the merge-time event study (Figure 7A, inspected in the PDF on 2026-11-30) every pre-adoption coefficient is negative and they drift upward toward adoption, with two of seven 95% intervals excluding zero, so part of the increase may continue an existing trend (the backlog event study is flat before adoption); the decomposition has no pre-period at all"; plus a dated update paragraph (plotted 7C–D intervals; rows retained; REV-1 proposal not supported on present evidence) |
| F-08 | Register C2, ALT-5 row | "Nonrandom adoption (larger firms earlier); a pre-trend check is reported only for added lines, and the review decomposition shows no pre-period at all. The 4 August edition's plots showed pre-period movement." | "Nonrandom adoption (larger firms earlier); a pre-trend check is reported only for added lines. In the plots (inspected in the PDF, 2026-11-30), merge time drifts upward before adoption, with every pre-period coefficient negative and two of seven intervals excluding zero, so part of the merge-time increase may continue an existing trend; backlog size and PRs opened are flat before adoption, and resolved issues drift upward within their intervals. The review decomposition shows no pre-period at all. The 4 August edition's plots showed similar pre-period movement." |
| F-09 | `evidence/SOURCES.md` P-2026-04 scope cell (not the citation cell) | "observational adoption, pre-trend result stated only for added lines, review event-study plots not yet inspected;" | "observational adoption, pre-trend test stated only for added lines, upward pre-adoption drift in the merge-time event study (Figure 7A) and a flat backlog pre-period;" |
| F-10 | Brief | provenance "text extract … not the PDF"; "What a text extract cannot show"; pre-period paragraph "which the extract cannot show … cannot be checked from the extract"; 7C/7D "SEs … not printed … plot elements only", comments per PR "significance not stated"; *Limitations* "not inspectable from the text extract"; COD-1, REV-1 and ALT-5 bearings | PDF as byte-level copy with SHA256 and provenance, extract comparison; *Plots* method and validation; pre-period table and "What this means for the uses"; plotted 7C–D intervals; *Limitations* and bearings describe the drift; Current state and front matter (below) |
| F-11 | `REFERENCES.md` P-2026-04 status line | "read from a maintainer-supplied text extract" | "read from a maintainer-supplied text extract and checked against the maintainer-supplied PDF, including its event-study plots" |
| F-12 | `evidence/primary/README.md` | "(maintainer-supplied text extract)" | "(maintainer-supplied PDF and text extract)" |

**Unchanged after re-check against the PDF:** every other P-2026-04 use in the
part 2 trace (CS-01 to CS-29). This covers chapter 1 l.404 and l.406, chapter 2
l.16, l.91, l.127 and l.154, the register's other Chen–Stratton sentences, C2's
other rows and source paragraph, and the Faros brief comparison. Their figures
are printed values that the PDF confirms. The dated part 2 paragraphs keep "the
source's state stays `Needs re-review` in this change"; the new dated update
paragraphs follow them. `Current use` is unchanged and matches the actual
locations.

**Claim strength.** Each use that names the causal limit of the merge-time
increase now says that the merge-time event study drifts upward before adoption,
so part of the increase may continue an existing trend. No use calls the
merge-time increase causal or says the pre-period is flat. Backlog size is
described as flat, which the plot shows.

## Reassessment of the conditional REV-1 proposal

The proposal recorded in the part 2 record was: move REV-1's review-process
component from `Provisional support` to `Plausible — triangulated`, scoped to
longer review elapsed time associated with AI or agent adoption. It had two
conditions: (a) Figure 7A and the review event studies are inspected for
pre-period movement; and (b) P-2026-04 and P-2026-12 are Reviewed brief /
Verified.

- **Condition (a): the inspection is done, and its result counts against the
  proposal.** The condition was meant to remove a doubt about pre-period
  movement. The plot confirms the doubt for the headline review outcome. In
  Figure 7A, merge time drifts upward before adoption, every pre-period
  coefficient is negative, and two of seven 95% intervals exclude zero. Backlog
  size (7B) is flat, and the plotted 7C–D intervals exclude zero for the wait,
  the post-comment time and comments per PR. But the decomposition has no
  pre-period, so its month-12 estimates cannot be checked for the same drift.
  The drift does not explain the whole merge-time increase: a linear
  continuation accounts for roughly a quarter to two-fifths. The adequacy
  question the verdict table asks of a triangulated verdict is therefore open
  for this family. **Condition (a) is not satisfied in the sense the proposal
  needed.**
- **Condition (b): would be met if this change is confirmed and merged.**
  P-2026-12 (He et al.) is already Reviewed brief / Verified / 2026-11-30 on
  `main` after PR #164. P-2026-04 is proposed Verified in this change, pending
  review. Meeting (b) does not rescue the proposal, because (a) fails.
- **Other reasons from the part 2 record.** The merge-time baseline halved
  between editions without explanation (unchanged). The decomposition's missing
  SEs are now partly offset: its plotted month-12 intervals can be read.
- **Conclusion.** The proposal is **not advanced**. REV-1's review-process
  component keeps `Provisional support`. Revisit only with a trend-robust
  merge-time estimate, for example the authors' alternative estimators or a
  balanced-panel pre-trend test applied to merge time, or a sensitivity bound
  allowing a linear pre-trend; or with a third independent family on review
  elapsed time. Recommended to the maintainer: no change. This is a
  recommendation, not a new decision request: no verdict changes.

**Matrix rows.** The plots do not clearly require weakening any row:

- REV-1 process `Supports` / `Moderate`. The row's scope is an association, and
  `Moderate` already reflects the observational design. The association survives
  a linear continuation of the drift, and the backlog and decomposition evidence
  points the same way. The drift is recorded in the row's supporting text (Review
  card, C2 ALT-5, E-CHEN-STRATTON), and ALT-5 now has positive support for merge
  time rather than only an absent test.
- COD-1 `Supports` / `Moderate`. PRs opened are flat before adoption; resolved
  issues drift upward. A trend-adjusted reading would shrink the completion
  estimate more than the PR estimate, so the plots do not weaken the row's
  direction.
- REV-1 mechanism `Cannot distinguish` / `Moderate` and REV-2 `Cannot
  distinguish` / `Weak`: unaffected.

Retained with justification.

## State

- Registry and brief: **Reviewed brief / Verified / 2026-11-30** (proposed,
  same-PR final verification). The brief front matter has `independent_review =
  "Confirmed"` on the head under review, per the #153/#146 pattern and
  `status-model.md` ("The brief's front matter must already say `Confirmed` on
  that head").
- The registry citation cell is byte-identical to `main`, so the transition
  gate sees no identity change. It still describes the source as "re-reviewed
  under #158 from a maintainer-supplied text extract, SHA256 dbd7eea4…e0fb32e".
  That stays true; the PDF's hash is recorded in the brief.
- The work record keeps `independent_review = "Corrections required"`, so the
  Repository Gate is expected to fail on this head by design until a record-only
  commit follows a `Confirmed` review. The PR must merge by merge commit, up to
  date with `main`.

## Checks

Recorded in the handoff report (all with `PYTHONDONTWRITEBYTECODE=1`).

## Completion checklist (P-2026-04, author's check before review)

- [x] Current `AGENTS.md` and mandatory playbooks were read before work.
- [x] Correct source version and source-ground-truth fields were checked (PDF SHA256 above; extract shown to be its text rendering).
- [x] Reviewed, indexed evidence brief exists.
- [x] Every repository mention, attributed number, uncited paraphrase, diagram, caption, summary and implicit protocol dependency was searched and inspected (part 2 trace CS-01 to CS-29 re-checked; F-01 to F-12).
- [x] Inspectable claim-to-source trace exists for every material use.
- [x] Numerators, denominators, units, populations, periods, uncertainty and derived calculations checked (pre-period readings validated against printed coefficients).
- [x] Claim strength and nearby argument fit match source design and scope (merge-time pre-trend now stated in every use).
- [x] Applicable source hypothesis comparisons (C2) and their diagnostic limits match the original results and every material use.
- [x] Report, README claims/tables/diagrams/maps and neighboring conclusions assessed.
- [x] Protocol implications: **No protocol change**.
- [x] Substantive changes are within #158 AC-1/AC-2 as approved; no verdict change.
- [x] `Current use` records actual locations.
- [x] Brief, registry, relevant index, `REFERENCES.md`, links, versions and removed claims synchronized.
- [ ] Independent review is `Confirmed` — pending.
- [x] Brief and registry have matching status and date.
- [ ] No unresolved correction or human decision remains — pending review; the REV-1 proposal is reassessed as not advanced (no decision required for this change).

## Issue acceptance mapping

- AC-1 (P-2026-04 re-review): met (pending review), now including the plots.
- AC-2 (every use re-audited): met (pending review).
- AC-3 (reassessment): met; verdicts and rows retained; REV-1 proposal not advanced.
- AC-4 (final verification): proposed in this change under the same-PR rule (pending review and merge commit).

## Follow-ups

- Independent review of this head; then the record-only commit.
- Maintainer: note that the conditional REV-1 proposal is not advanced.

## Inventory addition (2026-11-30)

Scope: the maintainer asked that every chart in the paper be analysed, not only
the event studies the uses rely on. Same branch and PDF (SHA256
`56cdeb6d…c6bb9`); the PDF stayed untrusted data (`pdftocairo -svg`, parsed by
scripts kept outside the upload directory and run with `python3 -I`; nothing
in the upload was executed). This is still the author's record before
independent review.

**What was added.** The brief has a new section,
[*Figure and table inventory (19 November 2026 edition, PDF read 2026-11-30)*](../../evidence/primary/2026-chen-stratton-firm-production.md#figure-and-table-inventory-19-november-2026-edition-pdf-read-2026-11-30),
with one row for each of main Figures 1–10, Tables 1–6, App. Figures A1–A28 and
Tables A1–A2 (46 rows): page, what it shows, the key reading, and repository
relevance. Descriptive figures (2, 6, 8, A4–A6) and model or simulation output
(Figures 9–10, Table 5; Table 6 is external input) are labelled as such.
Readings were validated against printed values (for example A28A reproduces the
text's 69.7% / 25.4% merge-time and 30.0% / 64.3% PR figures to ±0.1 point;
A15A and A16C reproduce β ± 1.96 SE). The rows for Figures 3, 4, 5 and 7 and
App. Figures A12, A13, A14A and A16A–B agree with the existing pre-period and
estimates tables; nothing in them changed.

**Most important new readings.**

1. **App. Figure A6 (p.74), raw descriptives:** agent adopters' average of firm
   means for days from PR open to merge is 2.49 in the eight pre-adoption months
   and 2.36 in months 1–12 (median 2.21 → 2.15; p90 4.29 → 3.83); comments per
   PR rise 1.48 → 2.16. The +1.99-day estimate is therefore a contrast with
   not-yet-adopting firms, of which few remain by mid-2026 (Figure 2B: about 98%
   of sample firms have adopted agents). The A6 pre-period mean (2.49) also
   differs from Figure 7A's baseline (3.56), unexplained.
2. **App. Figure A14D (p.82):** with assistants, the share of PRs with a
   non-author comment falls 5.7 pp (−15.6%), interval about −9.1 to −2.3,
   excluding zero; comments per PR −9.4% and both waiting components are
   imprecise.
3. **Figure 8B (p.56):** the bars plot about 24.7% of review comments as AI and
   13.2% of PRs with an AI comment, against the text's 23.3% and 10.8%.
4. **App. Figures A21–A28 (heterogeneity):** in A28 the bottom and top
   repository terciles' intervals overlap for both merge time and PRs; the
   equality tests the text mentions are not reported. With agents, merge time
   rises about equally across take-up terciles (+54%, +71%, +60%; A24), firm
   sizes and industries (A26), junior and senior ICs (+42%, +57%; A22B) and
   software areas (A22C), while PRs rise with take-up (+21%, +42%, +67%). In the
   baseline-activity split (A22A) no tercile's merge-time interval excludes
   zero.
5. **App. Figure A19D:** the marginally significant rise in agent-firm senior
   separations (β12 +0.13, SE 0.07) follows pre-period coefficients that are all
   negative, three of seven intervals excluding zero.
6. **App. Figure A10:** the task-size label moves from about 4.4 to 6.2 (axis:
   hours) across 0–30 completion days, so the A11 task-size null is weak.
7. **App. Figure A7:** the alternative estimators (BJS, dCDH, CS, SA), the
   never-adopter comparison, the balanced panel and firm totals all re-estimate
   **lines of code only**; their month-12 points are larger than the main TWFE
   estimate and their pre-periods flat. The TWFE series plotted in A7A (about
   +3,800 at month 12) is not the main +2,114, unexplained. No robustness check
   exists for merge time.
8. **App. Figure A20:** calendar code-review events +6.0% (interval about −11.6%
   to +23.6%) with agents; overall and management meetings flat; non-work
   events +4.3% (interval excludes zero).

### (a) Readings that qualify a current use: corrections (old → new)

| ID | Location | Old | New |
| --- | --- | --- | --- |
| I-01 | `README.md` l.19 | "…so part of the increase may continue an existing trend; the text reports a pre-trend test only for added lines." | "…so part of the increase may continue an existing trend; the increase is also relative to not-yet-adopting firms, since adopters' own average merge time does not rise in the paper's raw before-and-after descriptives; the text reports a pre-trend test only for added lines." |
| I-02 | `README.md` evidence table, Chen–Stratton row | "the merge-time event study drifts upward before adoption, while backlog size is flat, and a pre-trend test is reported only for added lines;" | "the merge-time event study drifts upward before adoption, while backlog size is flat, adopters' raw average merge time does not rise after adoption (the increase is relative to not-yet-adopters), and a pre-trend test is reported only for added lines;" |
| I-03 | `report/01_the_illusion.md` l.42 | "…so part of the measured increase may continue an existing trend; the text reports a pre-trend test only for added lines." | "…so part of the measured increase may continue an existing trend. The increase is also relative to not-yet-adopting firms: in the paper's raw descriptives, adopters' own average merge time is slightly lower after adoption than before (2.36 against 2.49 days). The text reports a pre-trend test only for added lines." |
| I-04 | `report/01_the_illusion.md` l.408 | (no statement on raw descriptives) | Added after "The 4 August 2026 edition showed similar pre-period movements.": "The month-12 estimate is a contrast with not-yet-adopting firms, few of which remain by mid-2026: in the raw firm-level descriptives, adopters' average merge time in months 1–12 after agent adoption is slightly below the eight months before (2.36 against 2.49 days; median 2.15 against 2.21), while comments per PR rise (1.48 to 2.16) ([App. Figures A6 and 2B …; figure inventory])." |
| I-05 | Register E-CHEN-STRATTON | "Assistant estimates do not show significant changes on these review margins." | "Assistant estimates do not show significant increases on these review margins; the share of their PRs with a comment falls (−5.7 pp, interval excluding zero; App. Figure A14D)." |
| I-06 | Register E-CHEN-STRATTON | (after "…part of the increase may therefore continue an existing trend.") | Added: "The increase is also relative to not-yet-adopting firms, few of which remain by mid-2026 (Figure 2B): in the raw descriptives, adopters' own average merge time is slightly lower after adoption than before (2.36 against 2.49 days; App. Figure A6)." |
| I-07 | Register Review card, "Assessment after #158 (part 2)" | "Assistants show no significant change on these margins." | "Assistants show no significant increase on these margins (their share of PRs with a comment falls, App. Figure A14D, read 2026-11-30)." |
| I-08 | Register Review card, REV-2 | "…and 23.3% of comments and 10.8% of PRs involve AI;" | "…and the text reports 23.3% of comments and 10.8% of PRs involving AI (Figure 8B plots about 24.7% and 13.2%; the source does not reconcile them);" |
| I-09 | Register C2, ALT-5 row | (no statement on raw descriptives) | Added: "Adopters' own average merge time does not rise in the raw descriptives (App. Figure A6: 2.49 to 2.36 days), so the merge-time estimate is a contrast with not-yet-adopters, few of whom remain by mid-2026 (Figure 2B)." |
| I-10 | Register Review card, update after the final verification | — | Added a dated *Inventory addition, 2026-11-30* note (three corrections; A24 noted as bearing on the mechanism and not used; verdicts and rows retained; REV-1 process row strength a follow-up for #146) |
| I-11 | `evidence/SOURCES.md` P-2026-04 scope cell (not the citation cell) | "…upward pre-adoption drift in the merge-time event study (Figure 7A) and a flat backlog pre-period;" | "…upward pre-adoption drift in the merge-time event study (Figure 7A), a merge-time increase relative to not-yet-adopters (adopters' raw average does not rise, App. Figure A6) and a flat backlog pre-period;" |
| I-12 | Brief | Plots bullet "A21–A28 and A7 were not read point by point"; heterogeneity bullet "figures were not read point by point"; AI-in-review, calendar, task-size and employment bullets; ambiguities 1–8; *Limitations*; REV-1 and ALT-5 bearings ("assistants show no significant change") | Inventory section; heterogeneity intervals overlap (A28); Figure 8B values; A20 interval; A10 compression; A19D pre-period; ambiguity 6 extended and 9–12 added (merge-time baseline against raw means; Figure 8B against text; take-up 35.30% against 0.326; A7A TWFE); *Limitations* and bearings name the raw descriptives, the thin late comparison group and the lines-only robustness; current-state and uses paragraphs point to this addition |

**Claim strength.** No use now implies that adopters' merge times rose in
absolute terms; each merge-time use that states the design limit says the
increase is relative to not-yet-adopting firms. The raw descriptives are not
presented as refuting the estimate (raw means do not remove calendar-time
changes). The statement "Assistant estimates do not show significant increases
in merge latency, waiting, change requests or comments" in chapter 1 l.408 was
already accurate and is unchanged. The dated #146 paragraph that describes the
4 August edition ("only reviewer participation rises") is history and is
unchanged.

**Unchanged after re-check:** README's "about 56% longer elapsed time" and
chapter 1's "+1.99 days from a 3.56-day baseline" (printed estimates, now
qualified beside them), chapter 2 l.16, l.91, l.127 and l.154, `REFERENCES.md`,
`evidence/primary/README.md`, the Faros brief's comparison, the REV-1 mechanism
sentence (+43.4% and −7.0%, consistent with Table 5 and the text), and every
other sentence in the part 2 trace (CS-01 to CS-29). `Current use` is unchanged.

### (b) Readings that bear on cards not using them: follow-ups (not applied)

No row, use or verdict is added for these; each new use needs its own review.

| Figure | Card | What it would add | Owner |
| --- | --- | --- | --- |
| A6, A24, Figure 2B (with 7A) | REV-1 process (row `Supports` / `Moderate`) | Whether the raw non-rise, the equal merge-time rise across take-up terciles and the thin late comparison group, together with the 7A drift, call for `Weak` or a narrower row | C1 #146 |
| A21–A28 | REV-1 demand/capacity mechanism; ALT-5 | Merge time rises about equally across take-up, firm size, industry, seniority and area, while PRs rise with take-up and, in A28, fall with codebase complexity; intervals overlap and the equality tests are not reported | C1 #146 |
| Figure 8 (both panels), A14C–D | REV-2 | AI-review take-up series; assistant effects on review intensity | C1 #146 |
| A15 | COD-2 (batch/PR size) | Lines added per PR: no significant change with either tool; agents drift negative after adoption | C1 #146 |
| A10, A11, Table A2 | COD-1 / COD-2 (task size) | Compressed task-size label; agents' LLM-label pre-period drift | C1 #146 |
| A20 | REV-1 mechanism; HUM | No measured rise in review-titled meetings or overall meetings (192 firms) | C1 #146 / C4 #149 |
| Figure 6B–C, A17–A19, A22B | HUM (seniority, ownership, attrition) | Who reviews whom; junior and senior employment trends; senior separations after agents with a negative pre-period; merge time rising for junior and senior ICs alike | C4 #149 |
| A7 | REV-1 revisit condition | Trend-robust estimators exist only for lines of code; any revisit needs a merge-time equivalent | C1 #146 |

### State after the inventory addition

Unchanged: P-2026-04 stays proposed **Reviewed brief / Verified / 2026-11-30**
in the registry and brief; the registry citation cell is byte-identical to
`main` (only the scope cell changed); this record keeps
`independent_review = "Corrections required"`. No verdict, matrix row or
protocol changed. Checks are recorded in the handoff report.

## Correction round 1 (2026-11-30)

The independent review of 5a36cf1 (`issue-158-2026-11-30-chen-stratton-final-review.md`) returned Corrections required with three narrow findings:

1. In `report/01_the_illusion.md` l.408 the link text now reads "App. Figure A6 and Figure 2B, pp74 and 50". Figure 2B is a main-text figure.
2. The brief's inventory row for Table 5 now cites p.42 instead of p.37 for the share-change passage.
3. In the register Code card ("Assessment after #158 (part 2)"), the issue-drift sentence is now labelled as the brief's linear-extension illustration, not a test or an authors' result.

No number, state or verdict changed. Next: independent review of this delta; then a record-only commit.
