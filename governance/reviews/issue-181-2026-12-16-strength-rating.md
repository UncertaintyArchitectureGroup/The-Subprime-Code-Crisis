# Issue #181: E3 cap for Chen–Stratton and REV-2 re-grading (2026-12-16)

Owning issue: #181, under the maintainer's answers of 2026-12-16 to the questions left open by the C1 pilot (`issue-181-2026-12-15-c1-rederivation.md`). The maintainer said: (1) re-check the REV-2 (specified combination) grading; (2) yes, the E3 cap applies to Chen–Stratton; (3) yes, schedule the system-model graph check and update #143. Item 3 is handled separately. Author of the changes: claude-opus-5-5.

## 1. E3 cap for Chen–Stratton (P-2026-04)

`governance/hypothesis-evaluation.md` *Caps (#181, E3)* now names P-2026-04: the authors analyse Jellyfish customer telemetry under a data partnership with a vendor that sells engineering analytics. The rule names only this decided case and creates no general class. Any other source with vendor-supplied data needs its own decision. For example, P-2026-01 (NBER, GitHub cohorts with Microsoft-recorded usage signals) and P-2026-12 (He et al., enterprise panel) keep their rows; they were not assessed against the cap here.

### E6 blind double rating

Three rows change strength, so each was rated twice, blind, under E6. A first rating was discarded: the brief's section *Repository interpretation and hypothesis bearings* states the earlier row values, both raters could see them, and one reported rating against them (Codex review of PR #199). The ratings below are a second round in fresh sessions.

Materials: a copy of the P-2026-04 brief outside the repository with the bearings section and the dated history sections removed; the edition-comparison section *What changed from the 4 August edition* is kept, as it carries no strength values (sections kept: the 19 November 2026 review up to *Limitations* and *Model and source-author interpretation*, then *What this source does not establish*, the NBER comparison, the figure and table inventory and *Uses and protocol outcome*). Neither rater opened the repository copy of the brief, `report/`, `research/hypotheses/`, `governance/reviews/`, `governance/work-records/`, `governance/memory.md`, `CHANGELOG.md`, git history or PR text. The retrospective pre-registrations were given as hypothesis scopes in the prompt. Both raters reported seeing no prior strength value for these pairs. The copy still names hypothesis IDs in the inventory's relevance column and in *Uses*, without strength values or verdicts; a future sanitized copy should strip those too.

Rater A (`strength-rater`, claude-sonnet-5-5):

| Source ID | Hypothesis | Strength | Reason |
| --- | --- | --- | --- |
| P-2026-04 | COD-1 (correct accepted useful change) | Weak | Staggered DiD with printed SEs; direct fit (PRs merged, issues resolved, bug reports, merge share of added PRs). One major concern (transparency: data and code not obtained), so `Moderate` uncapped; the E3 cap gives `Weak`. |
| P-2026-04 | REV-1 (review-process component) | Weak | Staggered DiD, direct fit (merge time, wait to first comment, post-comment time). Two major concerns: confounding (Figure 7A pre-period drifts upward, no pre-period for Figure 7C–D, no robustness check, adopters' raw merge time does not rise) and transparency. `Weak` by rule 3 without the cap. |
| P-2026-04 | REV-1 (demand/capacity mechanism) | Weak | Indirect fit: demand and competent capacity not measured apart, capacity and labour model-derived (Table 5), quality proxy null, ownership unmeasured. `Weak` by rule 3 without the cap. |

Rater B (`strength-rater`, claude-fable-5-2):

| Source ID | Hypothesis | Strength | Reason |
| --- | --- | --- | --- |
| P-2026-04 | COD-1 (correct accepted useful change) | Weak | Staggered DiD; major concerns confounding (no pre-trend test for completion outcomes, resolved-issues drift) and transparency; direct fit. Two majors give `Weak` by derivation (borderline: `Moderate` if transparency were minor); the E3 cap also applies. |
| P-2026-04 | REV-1 (review-process component) | Weak | Staggered DiD; major concerns confounding (merge-time pre-period drift, no pre-period for the decomposition), selection (means over merged PRs, thin not-yet-adopter comparison) and transparency; direct fit. `Weak` by derivation; the cap also applies. |
| P-2026-04 | REV-1 (demand/capacity mechanism) | Weak | Same concerns plus measurement (capacity and labour model-derived, quality proxy null, ownership unmeasured); indirect fit. `Weak` by derivation; the cap also applies. |

`python3 tools/rating_compare.py`: 3 rated by both, 3 agreed (100%). Cohen's kappa is undefined, because both raters used one level throughout. Agreement rate for cluster C1 in this record: 3 of 3.

Without the cap, the raters differ on one row: COD-1 (correct accepted useful change) is `Moderate` for rater A and borderline `Weak` for rater B, depending on whether transparency is a major concern. For that row the E3 cap decides the value. For both REV-1 rows both raters derive `Weak` without the cap.

Limits of this rating:

- **No checklist.** The brief has no source strength checklist in the template's form, so both raters took the concern marks from its prose.
- **Partial reading.** Rater A read the rubric, E3 and E6 in `governance/hypothesis-evaluation.md` but not the rest of the role reading minimum (`AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`). Rater B read the full minimum.

### Result

The three rows are now `Weak`. The derived verdicts are unchanged: COD-1 (correct accepted useful change) and REV-1 (review-process component) stay `Provisional support` at `Very low`, and REV-1 (demand/capacity mechanism) stays `Open`. The certainty start follows study design and is not changed by the cap. The summary-of-findings rows do not change, because their supporting-family counts do not depend on strength.

The brief's bearings section records the 2026-11-30 values. The brief is not edited here: the register is a non-resetting `Current use` path (`AGENTS.md`, M2), and the change of row strength is recorded in the register and in this record. Updating the brief's bearings is left to its next Flow C; `governance/memory.md` records this.

## 2. REV-2 (specified combination): blind re-grading of certainty

Two graders on different models (claude-sonnet-5-5 and claude-fable-5-2), neither of them the author's model, graded the matrix from its rows, the hypothesis statement and the briefs of its three `Weakens` rows. Neither opened the register, the cards or the pilot record.

| | Grader A (sonnet) | Grader B (fable) | Current assessment |
| --- | --- | --- | --- |
| Start | `Low` (P-2026-08, observational with controls) | `Moderate` (P-2026-13, controlled experiment; not shown to be randomised) | `Moderate` (Kaufman et al.) |
| Downgrades | indirectness 1, risk of bias 1 (listed at the floor) | indirectness 2 (very serious), imprecision 1 (listed at the floor) | indirectness 2 (very serious) |
| Certainty | `Very low` | `Very low` | `Very low` |
| Derived verdict | `Open` | `Open` | `Open` |

Both graders confirm `Very low` and `Open`. For the current assessment, `Low` (and so `Weakened / rejected within scope`) would need either random assignment in Kaufman et al. confirmed from the original (start `High`) or indirectness judged not very serious. For grader A, it would need both of A's one-level concerns judged not serious. Under grader B's downgrades, even a `High` start would still give `Very low`. Review 2 opened the original and found no random assignment stated. Both graders find a lighter indirectness judgement hard to defend, because no row tests the combination or measures ownership or total review-path cost.

The start stays `Moderate`: the rule takes the best design among the rows that carry the direction, and Kaufman et al. carries `Weakens`. Grader B adds imprecision and grader A adds risk of bias, each below the floor. Neither changes the certainty, so the assessment line is not edited. Both are recorded here for the owning cluster.

The grading is confirmed: REV-2 (specified combination) stays `Open`, graded `Very low`.

## Independent review

Review 1 (clean session, claude-sonnet-5-5): `Corrections required`. One material finding: the E3 sentence created a general class wider than the maintainer's answer, with a rationale the brief does not support. Corrected: the rule now names only P-2026-04, with the brief's own conflict mark. Three non-material findings were also corrected: the superseded 2026-11-30 strength note in the COD node, a `governance/memory.md` line on the stale brief bearings, and that surface in the work record.

Review 2 (clean session, claude-fable-5-2): `Confirmed`. This model was also rater B and grader B above. It did not author the changes, but it is not the model `research/models.yaml` assigns to the reviewer role. The reviewer re-derived all three strengths and the REV-2 certainty from the rubric and the two originals (Chen–Stratton, Kaufman et al.). Its non-material findings are corrected: earlier dated `Moderate` mentions in the COD and REV nodes are marked as history, and two sentences of this record and the work record's changelog reason are made exact. It also asked that the maintainer's answer be recorded on #181, which is done there.

After review 2, the Codex review of PR #199 found two gaps: the first E6 ratings were not blind, and the confirming review did not run on the reviewer role's assigned model. The ratings were redone (section 1 above).

Review 3 (clean session, claude-sonnet-5-5, the role's assigned model; it did not rate or grade): `Corrections required`. It re-derived all three strengths (`Weak`; for COD-1 the E3 cap decides) and the derived verdicts, confirmed that the sanitized copy holds no prior strength value or verdict for these pairs, and found the REV-2 grading arithmetic correct. It could not open the Kaufman original, so the absence of stated random assignment rests on the brief and on review 2. Findings: (1, material) the repository-intelligence context was stale after the record changed; rebuilt. (2, material for the record) this section and the work record did not yet record review 3; done. (3) the materials sentence said every history section was removed, although *What changed from the 4 August edition* is kept; corrected. (4) the REV-2 sentence on what `Low` would need was loose for grader A, who starts at `Low`; split. (5, optional) rater A shares a model with this reviewer; allowed, since the reviewer did not rate. This is the second `Corrections required` on this PR, so the maintainer decides whether to accept it as corrected or order another review.

Maintainer decision (2026-12-16): accept as corrected, without another review.
