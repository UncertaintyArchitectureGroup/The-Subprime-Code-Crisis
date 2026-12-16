# Issue #181: E3 cap for Chen–Stratton and REV-2 re-grading (2026-12-16)

Owning issue: #181, under the maintainer's answers of 2026-12-16 to the questions left open by the C1 pilot (`issue-181-2026-12-15-c1-rederivation.md`). The maintainer said: (1) re-check the REV-2 (specified combination) grading; (2) yes, the E3 cap applies to Chen–Stratton; (3) yes, schedule the system-model graph check and update #143. Item 3 is handled separately. Author of the changes: claude-opus-5-5.

## 1. E3 cap for Chen–Stratton (P-2026-04)

`governance/hypothesis-evaluation.md` *Caps (#181, E3)* now names P-2026-04: the authors analyse Jellyfish customer telemetry under a data partnership with a vendor that sells engineering analytics. The rule names only this decided case and creates no general class. Any other source with vendor-supplied data needs its own decision. For example, P-2026-01 (NBER, GitHub cohorts with Microsoft-recorded usage signals) and P-2026-12 (He et al., enterprise panel) keep their rows; they were not assessed against the cap here.

### E6 blind double rating

Three rows change strength, so each was rated twice, blind, under E6. Neither rater opened the register, `research/hypotheses/` or an earlier rating record. The retrospective pre-registrations were given as hypothesis scopes in the prompt.

Rater A (`strength-rater`, claude-sonnet-5-5):

| Source ID | Hypothesis | Strength | Reason |
| --- | --- | --- | --- |
| P-2026-04 | COD-1 (correct accepted useful change) | Weak | Staggered DiD. Major concerns: confounding (non-random adoption, pre-period drift in commits and resolved issues), measurement (resolved issues are a completion proxy), precision, transparency. Fit is a neighbour. Capped by E3 in any case. |
| P-2026-04 | REV-1 (review-process component) | Weak | Staggered DiD with direct fit (merge time, wait to first comment). Upward pre-trend in Figure 7A, no pre-period for the decomposition. Moderate without the cap; the E3 cap gives Weak. |
| P-2026-04 | REV-1 (demand/capacity mechanism) | Weak | Indirect fit: demand and competent capacity are not measured apart from the queue, the labour shift is model-derived, there is no ownership measure. Capped by E3 in any case. |

Rater B (`strength-rater`, claude-fable-5-2):

| Source ID | Hypothesis | Strength | Reason |
| --- | --- | --- | --- |
| P-2026-04 | COD-1 (correct accepted useful change) | Weak | Quasi-experimental. Major concerns: selection, confounding, measurement, transparency. Neighbouring fit gives Weak by rule 3, and the E3 cap holds it there. |
| P-2026-04 | REV-1 (review-process component) | Weak | Direct fit. Major concerns: selection, confounding (merge-time pre-period drift, thin not-yet-adopter comparison), transparency. Two or more major concerns give Weak by rule 3; the cap holds it there too. |
| P-2026-04 | REV-1 (demand/capacity mechanism) | Weak | Indirect fit and four major concerns give Weak by rule 3; the cap also applies. |

`python3 tools/rating_compare.py`: 3 rated by both, 3 agreed (100%). Cohen's kappa is undefined, because both raters used one level throughout. Agreement rate for cluster C1 in this record: 3 of 3.

Limits of this rating:

- **Not fully blind.** The brief's section *Repository interpretation and hypothesis bearings* states the previous row values (`Moderate`). Rater B reported seeing them and rating against them; rater A read the same part of the brief.
- **No checklist.** The brief has no source strength checklist in the template's form, so both raters took the concern marks from its prose.
- **Partial reading.** Rater B did not read the full role reading minimum (`DOCTRINE.md`, `GLOSSARY.md`, all of `AGENTS.md`).

Both raters derived `Weak` with and without the cap for two of the three pairs. For REV-1 (review-process component), rater A's uncapped value was `Moderate`, so in rater A's rating the cap decides that row; rater B derived `Weak` without it.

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

Both graders confirm `Very low` and `Open`. For grader A and the current assessment, `Low` (and so `Weakened / rejected within scope`) would need either random assignment in Kaufman et al. confirmed from the original (start `High`) or indirectness judged not very serious. Under grader B's downgrades, even a `High` start would still give `Very low`. Review 2 opened the original and found no random assignment stated. Both graders find a lighter indirectness judgement hard to defend, because no row tests the combination or measures ownership or total review-path cost.

The start stays `Moderate`: the rule takes the best design among the rows that carry the direction, and Kaufman et al. carries `Weakens`. Grader B adds imprecision and grader A adds risk of bias, each below the floor. Neither changes the certainty, so the assessment line is not edited. Both are recorded here for the owning cluster.

The grading is confirmed: REV-2 (specified combination) stays `Open`, graded `Very low`.

## Independent review

Review 1 (clean session, claude-sonnet-5-5): `Corrections required`. One material finding: the E3 sentence created a general class wider than the maintainer's answer, with a rationale the brief does not support. Corrected: the rule now names only P-2026-04, with the brief's own conflict mark. Three non-material findings were also corrected: the superseded 2026-11-30 strength note in the COD node, a `governance/memory.md` line on the stale brief bearings, and that surface in the work record.

Review 2 (clean session, claude-fable-5-2): `Confirmed`. This model was also rater B and grader B above. It did not author the changes, but it is not the model `research/models.yaml` assigns to the reviewer role. The reviewer re-derived all three strengths and the REV-2 certainty from the rubric and the two originals (Chen–Stratton, Kaufman et al.). Its non-material findings are corrected: earlier dated `Moderate` mentions in the COD and REV nodes are marked as history, and two sentences of this record and the work record's changelog reason are made exact. It also asked that the maintainer's answer be recorded on #181, which is done there.
