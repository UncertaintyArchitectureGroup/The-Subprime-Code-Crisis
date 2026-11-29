# Issue #158 (part 2) — independent review: METR appendices and proposed final verification; Chen–Stratton 19 November 2026 edition

Date: 2026-11-29. Owning issue: [#158](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/158).
Candidate: branch `issue-158-flow-c-part-2`, head `8aff2a6`, base `main` at
`c56bd54` (`origin/main` and the merge base are both `c56bd54`, so the head is
up to date with `main`). Reviewed object: exactly `git diff c56bd54 8aff2a6`
(14 files). Author's record:
[part 2 implementation record](issue-158-2026-11-29-part-2-implementation.md).
Earlier #158 rounds (part 1) are not repeated here.

This is a pre-merge candidate review. It does not state that anything is merged,
verified or ready for merge. Adding this record makes Repository Intelligence
stale until it is rebuilt.

## Independent review

- **Primary agent or reviewer:** the author of commits `e303acd` and `8aff2a6`.
- **Independent reviewer:** Claude Fable 5.2 (claude-fable-5-2), separate clean-context session; did not write the change.
- **Reviewer model ID and session:** `claude-fable-5-2`. Separately launched agent context with no earlier conversation. Disclosure: this reviewer's attribution names the umbrella session `session_01K7YjAy8yhFUUMo9CiazAm9`.
- **Access to the author's notes or session:** none. Inputs: the committed tree, the author's implementation record and work record, the issue body, and the launching brief (scope, focus points, checks to run).
- **Flow reviewed:** Flow C for P-2025-02 (completion and proposed same-PR final verification) and P-2026-04 (re-review against the 19 November 2026 edition, re-audit of every use); the AC-3 verdict reassessment; a Flow D question for P-2026-01.
- **Originals opened by the reviewer:** the maintainer-supplied copies listed under *Source access*; one WebFetch spot-check of `https://fion.ac/jellyfish.pdf`.
- **Numbers recomputed:** every derived percentage and normal interval in the brief's agent table; the model percentages from Table 5 log changes; the author count of the METR PDF.
- **Outcome:** `Corrections required`
- **Corrections completed:** none by the reviewer. The reviewer edited no file other than this record.
- **Human decision required:** the maintainer's decision on the conditional REV-1 proposal remains open (finding 9). Nothing else new.
- **Review date:** 2026-11-29.

## Scope

All 14 files in the diff were read. In full: both briefs' new sections,
`README.md`, `report/01_the_illusion.md`, `report/02_broken_mechanics.md`,
`report/appendices/mechanism-hypotheses.md`, `REFERENCES.md`,
`evidence/SOURCES.md`, `evidence/primary/README.md`, `CHANGELOG.md`,
`governance/memory.md`, the implementation record and the work record.
`governance/repository-intelligence/agent-context.json` was checked only through
`verify`. The retained (history) sections of the Chen–Stratton brief and the
dated register assessments were read where a changed use points at them.

## Source access

| Object | Check | Result |
| --- | --- | --- |
| `/tmp/src/metr-v4.pdf` | SHA256 | `29216eb3af4daa417666757a462ab7c7b5f8c18c188ee5a56e258b04116211f7`, matches. 6,195,770 bytes, 45 pages, metadata title *Measuring AI Ability to Complete Long Software Tasks* (`pdfinfo`) |
| `/tmp/src/metr-v4.txt` | SHA256; fresh `pdftotext -layout` of the PDF | `1340ee69…492b63b`; the fresh extraction has the same hash. 2,117 lines |
| `/tmp/src/jellyfish.txt` | SHA256 | `dbd7eea48b51c6f2b89612e0459b3c7013ad024110c2a06d4f43318b7e0fb32e`, matches. 5,646 lines, printed pages 2–122 |
| `https://fion.ac/jellyfish.pdf` | WebFetch spot-check (helper-model text conversion, not byte-level) | Title-page dates, "720,542 workers at 655 firms", the agent PR and commit sentences of §4.3, the "For comparability…" sentence and "73.8%, with no evidence of pre-trends (𝑝 = 0.624)" all match the extract |

The source copies were treated as data. They were read with `grep`, `sed` and
short read-only scripts; `pdftotext` and `pdfinfo` were run with the PDF as
input. Nothing in that directory was executed. The Chen–Stratton PDF itself was
not available, so no plot was inspected; this limit is the same as the author's.

## Findings

### P-2025-02 (METR) — no correction required

1. **The account of everything after H.6 is accurate.** Checked against
   `metr-v4.txt` lines 1855–2117 (printed pp.38–45): Tables 10–11; H.7 (one
   HCAST task, *Local Research TeX*; "about a hundred runs"; o1 34% and 50%;
   baseliner time 24 and 53 minutes; the "AR report"/"ARA report" explanation;
   both quotations exact); H.8 (0.71 and 0.38; Figures 22–23); Figures 20–26
   captions; Appendix I (partial code); Appendix J under a second
   "Acknowledgments and Disclosure of Funding" heading on pp.42 and 45, with both
   quoted contributions exact. No funding source is named anywhere in the text.
   The printed author list has 26 names including Chris Painter. "149" and
   "133" do not occur; §2.2 has "148 of the 169 tasks have human baselines".
   The three line-break and footnote notes ("ev-ery", "main-tainers",
   "8 runs4 per") are correct. "Preprint. Under review." is printed on page 1
   (line 59), so the correction to the earlier "prints no venue statement" is
   right, and publication status correctly rests on the arXiv journal reference
   and the proceedings page. The cross-note on Chen–Stratton's Appendix G.3.2
   (129-day doubling, "Time Horizon 1.1", frontier models from January 2023)
   matches the extract (pp.111–112).

2. **Nothing after H.6 affects a use.** The uses rely on the horizon
   definition, "approximately every seven months" (207 days, 95% CI 166–240,
   §3.2) and the Appendix C.2 "Time to score" result (p.23; 8 and 3.5 minutes).
   All three were found unchanged. H.7 is one task and is not quoted by any use.

3. **Same-PR rule and completion checklist.** On head `8aff2a6` the registry
   row and the brief front matter both carry Reviewed brief / Verified /
   2026-11-29; the brief has `independent_review = "Confirmed"`; a cell-by-cell
   comparison of the registry row with `main` shows that only the three state
   cells changed (citation, scope and `Current use` cells are identical); the
   head is up to date with `main`. The transition gate and the evidence-state
   check pass; the Repository Gate fails only on the work-record placeholder, as
   designed. For P-2025-02 alone this reviewer found no unmet checklist item
   other than the review outcome itself. **However, the outcome of this review
   is `Corrections required` (findings 4–8), so the condition "independent
   review is `Confirmed` for that exact head commit" is not met.** The
   corrections create a new head, and the review must be repeated on it. If the
   proposed state and date stay in the corrected head, the repeat review must
   confirm them on that head; the front-matter `Confirmed` does not describe
   this review.

### P-2026-04 (Chen–Stratton) — figures confirmed; five corrections

Confirmed against `jellyfish.txt`, with statistic type, without correction:
PRs opened +1.73 (0.58) on 4.83, 35.7% (month 12; pooled +0.79 (0.28));
commits +9.51 (3.50) on 26.43, 36.0%; lines +2,113.65 (1,401.59) on 4,806.06,
44.0%, "marginally insignificant"; issues +0.35 (0.22) on 2.55, 13.7%, "rule
out increases larger than 30.7%" (p.34); merge time +1.99 (0.64) on 3.56,
56.1%, pooled +1.09 (0.35) (Figure 7A, p.55; §5.2, p.37); wait +1.67 on 2.78
(59.9%) and post-comment time +2.33 on 3.98 (58.5%), computed over PRs with a
comment (footnote 5), SEs not printed; comments per PR +0.629 on 1.63 (38.6%),
significance not stated; change requests +1.07 pp on 2.77% (38.5%), "marginally
insignificant"; share of PRs with a comment +4.61 pp on 35.17%; PRs merged
+1.08 (0.50) on 4.16, 26.0%, and "62.7%" against "86.1%" (p.31); bug reports
−0.06 (0.15) on 1.09, no significant change (p.34; Fig. A12B); engineering
employment β12 −0.03 (0.07), pooled −0.02 (0.03), and the −15.6% to 10.5%
bound; the balanced-panel 73.8% with p = 0.624 for added lines only; Table 5
(0.552 → +73.7%; 0.361 → +43.4% as the text prints it; −0.073 → −7.0%; 0.159 →
+17.3%; J = 2.914, p = 0.233) and "assume the covariances between the moments
are zero"; "Share of requests drawing a comment 0.352 → 0.398" (p.109); 79.1%,
23.3%, 10.8% (p.39); Table 1 counts; 76.6% (Table 3); Table 4 balance; the May
NBER citation "Retrieved 2026-06-19" (p.116). All 40 quoted strings checked
were found exactly once or more. "Active review" is the authors' label, and its
definition (Figure 7 notes) is elapsed days from the first non-author human
comment to merge; every use that names it says it is elapsed time. No use
presents a model output as observed.

Recomputed from printed values: all percentages and intervals in the brief's
agent table agree to the printed precision. Two are text values that differ
slightly from the ratio of rounded figures (PRs 1.73/4.83 = 35.8%; merge time
1.99/3.56 = 55.9%); the brief labels both as the text's.

**Baseline halving (7.03 → 3.56 days).** The 3.56-day baseline is printed in
Figure 7A and §5.2; the 7.03-day figure is the 4 August value in the earlier
reviewed brief. The extract gives no explanation. The observation is correct.
The change-request baseline also falls, from 13.00% to 2.77%, which the
comparison table shows but the "Reporting ambiguities" list does not name
(observation, not required).

4. **Pre-period wording presents an access limit as a property of the paper.**
   - *Location:* `report/01_the_illusion.md` l.408 ("the paper reports a
     pre-trend check only for added lines, and the review measures have none");
     l.42 ("the paper reports a pre-trend check only for added lines");
     `README.md` l.19 and evidence-table row; register E-CHEN-STRATTON ("reports
     a pre-trend check only for added lines, and none for review outcomes");
     Review card, "Assessment after #158 (part 2)" ("the edition reports no
     pre-trend check for any review outcome"); `evidence/SOURCES.md` scope cell;
     the brief's *Limitations* ("no reported pre-trend evidence for review,
     completion or employment outcomes"); the implementation record.
   - *Problem:* the authors write "We assess the parallel trends assumption
     empirically by examining pre-period coefficients, displayed in the results
     of the sections below" (p.30). Figure 7A (merge time) and 7B (backlog size)
     are event studies whose axis runs from month −8 (p.55), as are Figures 3–5.
     So the paper does display pre-period coefficients for merge time,
     completion and employment; the text extract cannot show them. What is
     true is narrower: a pre-trend result is *stated in the text* only for added
     lines, and only Figure 7C–D (the wait/post-comment split, change requests,
     comments) has no pre-period. The brief's identification section says this
     correctly; the uses above turn "not readable from the extract" into "the
     paper has none". Missing access is unresolved, not a finding about the
     source.
   - *Required correction:* at each location, say that the text states a
     pre-trend result only for added lines, that the pre-period coefficients of
     the merge-time event study (Figure 7A) are plotted but could not be
     inspected from the text extract, and that the wait/post-comment
     decomposition, change requests and comments have no pre-period. Short
     forms (README, registry) may say "a pre-trend result stated only for added
     lines; review plots not yet inspected". C2's ALT-5 row ("the review
     decomposition shows no pre-period at all") is accurate and can stay.

5. **"Much smaller" is carried over from the old edition.**
   - *Location:* `report/01_the_illusion.md` l.42.
   - *Problem:* "Its estimated increase in tracked Jira issue completion (13.7%)
     is much smaller and statistically uncertain". The wording was written for
     +3% against +23%. At month 12 the estimates are 13.7% against 35.7%, the
     issue upper bound (30.7%) lies inside the PR interval, and no test of the
     difference exists. README l.19 and chapter 1 l.404 already say "smaller".
   - *Required correction:* "smaller and statistically uncertain".

6. **"Averaged over the post-adoption months" describes a statistic the edition
   does not define.**
   - *Location:* `README.md` l.19; `report/01_the_illusion.md` l.42, l.404,
     l.406; register E-CHEN-STRATTON and the Code assessment ("pooled over the
     post-adoption months"); the brief (l.132, "the pooled post-period
     coefficient").
   - *Problem:* the extract prints "Pooled β = …" under each event study and
     never defines it; the only other uses of the word are "the pooled
     specification" (p.33, IV test) and "the pooled estimates" (Fig. A9 notes).
     Reading it as a post-period pooled coefficient is reasonable, but it is
     this review's reading, and whether it is a simple average over months 0–12
     or includes the binned tail is not stated.
   - *Required correction:* add this to the brief's "Reporting ambiguities" and
     say at l.132 that the definition is not printed. In the uses, name the
     statistic as the paper does ("pooled post-adoption coefficient, about 31%")
     instead of "averaged over the post-adoption months".

7. **Chapter 1 locator for bug reports.**
   - *Location:* `report/01_the_illusion.md` l.406.
   - *Problem:* the sentence ends "Jira bug reports do not rise significantly
     ([Figure 7, p55; source measures]…)". Bug reports are in §4.5 (p.34) and
     Appendix Figure A12 (p.80), not Figure 7.
   - *Required correction:* add "App. Figure A12, p80" to that locator.

8. **Two statements in the brief do not match the extract.**
   - *Location:* brief, *Review-bottleneck results*, heterogeneity bullet; and
     *Model*, "estimated by minimum distance from six month-12 moments".
   - *Problem (a):* "whether the tercile difference is statistically tested is
     not given in the text". §5.4 says of the heterogeneity figures that the
     authors "test whether it is equal across groups" (pp.39–40). The test
     results are not in the extract.
   - *Problem (b):* Appendix G.2 (p.108) says percent changes come from the last
     post-period, rates from the slope between the first and last post-periods,
     and the bug-rate change from levels. Not all six moments are month-12
     coefficients.
   - *Required correction:* (a) say the authors report testing equality across
     groups and that the results are not readable from the extract; (b) describe
     the moments as G.2 does. No use depends on either.

Minor locators, not required: "code content is not observed (p.10)" straddles
pp.10–11; the "0–3 scale" statement is on p.13 (§2.3) as well as in App. F.2;
the reference list starts on p.114, so the appendices run to p.113.

### Uses, history and neighbours

- **Every changed use** (README l.19 and table; chapter 1 l.42, l.404–408,
  l.475; chapter 2 l.16, l.91, l.154; register H0-B note, E-CHEN-STRATTON,
  versions row, C2, Code and Review "Assessment after #158 (part 2)";
  `REFERENCES.md`; `evidence/primary/README.md`; `evidence/SOURCES.md`) was
  compared with the extract. Apart from findings 4–7, figures, statistic type
  (month 12 or pooled is stated wherever a number appears), units and claim
  strength fit the source. Elapsed time is not presented as labour anywhere;
  the model's labour shift and quality channel are labelled model-derived.
- **Remaining 4 August figures.** A search for 49%, 49.1, 3.45, 7.03, 22.8%,
  718, 725,938, "23% more", "30% more", 11.84 and "reviewer participation"
  outside the brief finds them only in dated assessments (#87, #146, #158
  part 1), in the E-CHEN-STRATTON edition note and in C2's closing sentence,
  each labelled as the 4 August edition. No current-tense use remains.
  Observation: H0-A's "Assessment after #87" (register l.173, "small positive
  completion estimate") has no edition note of its own; the E-CHEN-STRATTON note
  covers it in general terms.
- **Chapter 1 l.58** ("allows stricter review standards") still fits: p.19
  ("the firm may employ stricter review standards") and the p.5 interview. Its
  anchor resolves to the current section.

### Verdicts

9. **No verdict or matrix row changed, and "no change now" is correct.** The
   diff adds dated assessments and leaves every matrix untouched. COD-1 stays
   Provisional support for stated reasons that the new edition does not remove.
   For REV-1's review-process component, raising the verdict now would fail on
   three counts: a verdict change is substantive and needs the maintainer's
   approval; P-2026-04 is not `Verified`; and "methodological adequacy" is not
   addressed while the Figure 7A pre-period is uninspected, the baseline change
   is unexplained and the decomposition has no SEs or pre-period. The proposal
   is recorded for the maintainer and not implemented, which is the right
   handling. **Required addition to the proposal text** (implementation
   record): the other moderate family, P-2026-12 (He et al.), is itself
   `Needs re-verification` / — in the registry today, so condition (b) must
   cover both sources if the #146 practice of using only `Verified` sources is
   kept. Advisory: the inspection in (a) can cut either way, and the narrowed
   scope should say "elapsed" for the post-comment period too.

### P-2026-01 (Flow D)

10. **No P-2026-01 use changes.** Chapter 1 l.408 keeps the NBER sentence
    word for word; C2 names no NBER figure; the register's NBER entries and C1
    are untouched. In the Chen–Stratton brief (listed in P-2026-01's
    `Current use` as the bounded comparison) the comparison table and its NBER
    column are unchanged; the new "Comparison with NBER" subsection only records
    that the Chen–Stratton column was written for the 4 August edition and that
    the new edition still cites the May NBER paper (p.116, confirmed). No NBER
    claim, figure, scope or wording changed, so no Flow D reset is needed.
    Observation: when P-2026-04 is finally verified, a refresh of that table's
    Chen–Stratton column would be a changed comparison and should be assessed
    for P-2026-01 then.

## Checks run

All on head `8aff2a6`, with `PYTHONDONTWRITEBYTECODE=1`, before this record was
added. The working tree was clean before and after.

| Check | Result |
| --- | --- |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 190 tests, OK |
| `python3 -m tools.repository_validator` | Repository contract passed |
| `python3 -m tools.evidence_state_check` | Evidence-state integrity passed |
| `PYTHONPATH=. python3 tools/evidence_transition_gate.py --policy-root . --candidate-root . --repo . --base origin/main` | Evidence-state transitions passed |
| `python3 tools/repository_intelligence.py --config governance/repository-intelligence-config.json verify` | Repository Intelligence context is fresh |
| `python3 -m tools.repository_gate --policy-root . --candidate-root . --repo . --base origin/main --head HEAD` | Failed with one issue, as expected: "Verified transition introduced for P-2025-02 requires work record independent_review = "Confirmed"" |

## What the outcome covers

`Corrections required` applies to head `8aff2a6` as a whole. The P-2025-02
content (findings 1–3) needs no correction. The P-2026-04 figures, statistic
types, SEs, quotes and locators are confirmed except as listed; findings 4–8
are wording and locator corrections, and finding 9 asks for one addition to the
proposal text. None changes a verdict, a state or a number. Because the
corrections produce a new head, the proposed P-2025-02 `Verified` / 2026-11-29
state is not confirmed by this review; the repeat review of the corrected head
decides it. This record does not set any state and does not say the branch is
ready for merge.
