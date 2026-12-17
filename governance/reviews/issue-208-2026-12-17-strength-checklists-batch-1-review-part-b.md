# Issue #208 (strength checklists, batch 1): independent review, part B

- Reviewer model ID: claude-sonnet-5-5. The author's record names claude-fable-5-2 for the rule text and records, and claude-opus-5-5 for the checklists. I am neither.
- Date: 2026-12-17
- Reviewed head: 7f79422 (base 95895fb)
- Part B briefs: P-2025-02 (METR), P-2025-03 (Xu), P-2026-05 (Shen–Tamkin), P-2026-07 (Du), P-2026-08 (Crupi), P-2026-12 (He)

## What I read

Read in full, first line to last:
- `.claude/agents/independent-reviewer.md`
- `.claude/skills/independent-review/SKILL.md`
- `AGENTS.md`
- `governance/independent-review.md`
- `governance/status-model.md`
- the author's record `governance/reviews/issue-208-2026-12-17-strength-checklists-batch-1-implementation.md`
- the six Part B briefs:
  - `evidence/primary/2025-metr-task-horizon.md`
  - `evidence/primary/2025-xu-copilot-oss-activity.md`
  - `evidence/primary/2026-ai-impacts-skill-formation.md`
  - `evidence/primary/2026-crupi-manual-vs-automated-review.md`
  - `evidence/primary/2026-du-llm-static-false-positives.md`
  - `evidence/primary/2026-he-enterprise-2x-mandate.md`

Read in part, as the task allows:
- `governance/hypothesis-evaluation.md`: *Source strength rubric*, lines 454–557, to the next heading.
- `governance/templates.md`: *Source strength checklist*, lines 88–112.

Not read: the rest of those two files and the other 10 briefs of the batch (other parts). Read-only; no edits.

## Originals and commands used

All six originals opened; each was fetched from arxiv.org as both HTML and PDF.
- P-2025-02: arXiv 2503.14499v4. The PDF has the same SHA-256 as the brief (`29216eb3…11f7`). The `pdftotext -layout` extraction has the brief's extraction SHA (`1340ee69…b63b`).
- P-2025-03: arXiv 2510.10165v3. The PDF has the same SHA-256 as the brief (`446bd915…594e`).
- P-2026-05: arXiv 2601.20245v2.
- P-2026-08: arXiv 2602.11925v1.
- P-2026-07: arXiv 2601.18844v1.
- P-2026-12: arXiv 2607.01904v3.

Commands:
- `git diff --numstat 95895fb 7f79422` on the six briefs.
- `python3 -m tools.repository_validator` returned "Repository contract passed."
- `python3 -m tools.evidence_state_check` returned "Evidence-state integrity passed."
- `python3 tools/claim_check.py <brief> --source <text>` for each brief. Scratch scripts were in `/tmp/rv208_scripts` and original copies in `/tmp/rv208_orig`, outside the worktree.
- grep over the original text for each "read in the original on 2026-12-17" fact.
- Not run: the unit tests, RI build or verify, and the Repository Gate. These were outside the part checks.

### E7 results

Text sources: HTML converted to flat text, SHA-256 prefix shown; the whole-brief counts are mostly large pre-existing sections.

| Brief | Source text SHA-256 (prefix) | Whole brief: quotes found / not found; numbers found / not found | `Source strength` section only |
| --- | --- | --- | --- |
| P-2025-02 | `4736998d…` | 2/0; 40/7 | 2/0; 11/1 |
| P-2025-03 | `2a9ab8d6…` | 0/0; 53/13 | 0/0; 18/4 |
| P-2026-05 | `b0abbd21…` | 0/0; 46/2 | 0/0; 13/1 |
| P-2026-08 | `9fbb3e96…` | 8/1; 61/3 | 2/0; 15/1 |
| P-2026-07 | `2fcf3dcd…` | 7/0; 74/0 | 0/0; 15/0 |
| P-2026-12 | `72fb7c3e…` | 19/13; 120/0 | 1/1; 13/0 |

- The section-only misses are not defects:
  - "158" is an issue number.
  - "17" is the date "2026-12-17".
  - "403" is an HTTP status.
  - "−0.9", "14.4%" and "42.8%" are derived numbers.
- The He quote "the 564 developers … (451 adopters …)" is flagged only because the original prints "( 451". I confirmed it by hand.
- The He whole-brief quote misses come from `$…$` markup and tildes in the converted text. I did not check each one by hand.
- The PDF-layout text gave more misses because of two-column interleaving.

## Per-brief checks (items 1–3)

- **Diff.** All six briefs show exactly one inserted `## Source strength` section and 0 deleted lines.
- **Labels and marks.** All six have the ten template labels in order. Every item from Selection to Transparency has one allowed mark, a reason and a location, except where a location is missing, as noted in findings N-1 to N-4. P-2026-12 gives two marks in Precision under the per-result sub-rule, which is allowed.
- **Major counts.** All counts equal the Major marks: P-2025-02 2, P-2025-03 2, P-2026-05 1, P-2026-07 3, P-2026-08 1, P-2026-12 "0 or 1".
- **Facts against the brief.** Every checklist fact is in the brief with the same scope, except the mismatch in finding 4 (P-2026-05).
- **"Read in the original" items.**
  - P-2025-02, App. C.2 "Time to score": confirmed. It gives only means, 8 minutes for contractors and 3.5 for maintainers, with no SD, range or interval.
  - P-2025-02, "Disclosure of Funding" and App. J: confirmed. No funding source is named.
  - P-2025-03, §3.2 p11: confirmed. "We use GitHub's API service to collect all the data".
  - P-2025-03: no data, code or funding statement in the v3 PDF. Confirmed.
  - P-2026-08, §3.1 and §3.2.2: the "99% ± 5%" and "95% ± 5%" figures are sampling-design statements only. Confirmed.
  - P-2026-08, §3 and §6: "All code and data … publicly available", citing ref [44]. Confirmed.
  - P-2026-08, repository `github.com/crupig/human-vs-dl-CR_RP`: my GitHub fetch returned 403, so I could not open it. This stays unresolved; the checklist itself says "repository not opened".
  - P-2026-07, §3.1: no excluded-alarm count. Confirmed.
  - P-2026-07, Tables 2–4: point values only, with three runs and a majority vote. Confirmed.
  - P-2026-07, §1: "the dataset cannot be released due to confidentiality", with a replication package. Confirmed.
  - P-2026-12, Table I and Table IV captions: "standard errors clustered by developer/author". Confirmed.
  - P-2026-12: the load per reviewer and the review-share series carry no interval. Confirmed.
  - P-2026-12, footnote 1 and "Hao He is now at Microsoft; work done while at Carnegie Mellon": confirmed.
  - P-2026-12: no funding statement. Confirmed.

## Findings

Four findings are material (1–4). The rest are non-material (N-1 to N-8).

### 1. MATERIAL: P-2026-08, design class inconsistent with P-2026-07

**File:** `evidence/primary/2026-crupi-manual-vs-automated-review.md`, lines 174–176 and 199–201.

**Problem:**
- The class is "observational with controls", but the paper has no statistical or design control beyond giving both reviewers the same changes. It names "controlled experiments" only as future work (§6).
- P-2026-07 runs all methods on the same alarms and is classed "descriptive". That is the same kind of design, so the two checklists are inconsistent. By the task's definition a design-class change is material.
- My inference, not the author's: rule 2 ("any comparison … at most one major concern and direct fit") still reaches `Moderate` for a descriptive comparison. Derived strength should therefore not change.
- If the maintainer prefers "observational with controls", then P-2026-07 must be re-marked the same way.

**Fix (design bullet):** "Design (studies): descriptive, survey or case study. A retrospective paired comparison: human and ChatGPT-4 Turbo reviews of the same merged PRs; no intervention assigned, and the paper reports no control for confounders beyond using the same changes for both reviewers (§3; §6 names controlled experiments as future work)."

**Fix (last bullet):** "…beside each matrix row): descriptive (retrospective paired comparison); one major concern."

### 2. MATERIAL: P-2026-12, Confounding and design class not split by result

**File:** `evidence/primary/2026-he-enterprise-2x-mandate.md`, lines 287–291, 297–301 and 323–327.

**Problem:**
- Precision is split by result, but Confounding is a single `Minor concern`. The review-load and review-share series are one company-wide before/after series, "reported descriptively, not modelled" (§III-C). For them the source does not say how the mandate, model releases or other changes over the same months were handled. Under the rubric's "other items" rule that is `Major concern`.
- That raises the count for the review series to 2 (confounding and precision), against 0 for Table I and Table IV.
- The Table IV estimates, which the brief's own design note says the register's REV-1 `Moderate` row rests on, have no design class in the checklist. They are regressions with author and calendar-month fixed effects and controls for log size and files (§III-C, Eq. 4, read in the original on 2026-12-17), on a non-randomized label. That is "observational with controls", not quasi-experimental.

**Fix (design bullet):** replace the last sentence with: "The review-load and review-share series are one firm's descriptive time series (§III-C, §IV-C); the Table IV per-PR estimates are observational regressions with author and calendar-month fixed effects and size and file controls on the non-randomized `created-by-ai` label (§III-C, Eq. 4; read in the original on 2026-12-17; not recorded elsewhere in this brief)."

**Fix (Confounding):** "Confounding: Minor concern for the Table I and Table IV estimates; Major concern for the review-load and review-share series. The mandate coincides with adoption; the Table I estimates handle it by calendar-month fixed effects (the preferred model), several estimators and a flat pre-trend; Callaway–Sant'Anna +0.162 is not significant (Table VII). Model releases are not separable from calendar trends. The review series are one organization-wide time series, reported descriptively and not modelled (§III-C); the source does not say how the mandate, model releases or other changes over the same months were handled for them."

**Fix (last bullet):** "…beside each matrix row): quasi-experimental for the throughput result (Table I), observational with controls for the Table IV per-PR estimates, descriptive for the review-load and review-share series; no major concern for the Table I and Table IV estimates; two major concerns (confounding, precision) for the review-load and review-share series."

### 3. MATERIAL: P-2025-02, Precision gives one mark for two results with different uncertainty reporting

**File:** `evidence/primary/2025-metr-task-horizon.md`, lines 260–266 and 276–278.

**Problem:**
- The rubric's new sub-rule requires a mark per named result. The doubling time has a 95% interval, 166–240 days, which I mark `Minor concern`. The internal-PR scoring means (3.5 and 8 minutes), the result the REV rows rely on, have none, which is `Major concern`.
- The single `Major concern` mark hides this. The count for the doubling-time result is 1, not 2. The count for the relied-on result stays 2.

**Fix (Precision):** "Precision and reported uncertainty: Minor concern for the doubling time; Major concern for the internal-PR scoring times. The doubling time has a 95% bootstrapped interval, 207 days, 95% CI 166–240 days, from 10,000 hierarchical bootstrap samples (§3.2). The internal-PR scoring means that the register rows use (3.5 and 8 minutes per run) are reported without a standard deviation, range or interval (read in the original on 2026-12-17, App. C.2; not recorded elsewhere in this brief). The authors' forecast bands omit trend-change and external-validity uncertainty (§5)."

**Fix (last bullet):** "…beside each matrix row): descriptive; two major concerns for the internal-PR result that the register rows use (selection, precision), one for the doubling-time result (selection)."

### 4. MATERIAL: P-2026-05, "no raw outcome replication is possible" is not supported by the brief

**File:** `evidence/primary/2026-ai-impacts-skill-formation.md`, lines 320–324.

**Problem:**
- The brief says "No raw outcome replication is claimed" (line 215) and that the gaps "constrain independent reconstruction" (lines 340–342). "Is possible" is a stronger claim with a different scope.
- The original's Data Availability statement (App. B.2) offers only the annotated transcripts. That statement belongs in the item.

**Fix:** "Transparency of data, method or code: Minor concern. The author repository (commit `bae6eab7b80ab652d612ff9a9ee2d72dddd754aa`) holds 52 transcript files, but no participant quiz-score or analysis-exclusion fields; the paper's Data Availability statement (App. B.2) offers the annotated transcripts only (read in the original on 2026-12-17; not recorded elsewhere in this brief); the preregistration could not be opened; the brief claims no raw outcome replication."

### Non-material findings

**N-1. P-2026-12 COI and Transparency** (lines 315–321).
- The rule requires "not stated" and where the author looked. The Transparency item has no locator.
- Fix (COI): "…Conflict of interest: Minor concern. Funding is not stated: no funding or acknowledgements statement appears in the arXiv v3 text (read 2026-12-17). Footnote 1: …"
- Fix (Transparency): "Transparency of data, method or code: Minor concern. The data are proprietary and cannot be shared; the statistical analysis code is public (Data Availability statement, read in the original on 2026-12-17)."

**N-2. P-2025-02 wording and locators.**
- The text "carry no standard deviation…" asserts an absence. Finding 3's fix already words it as "reported without".
- The Confounding item cites "v1 §§6–8, App. B–D" inside a v4 appraisal. It is labelled v1 and is faithful to the brief.
- The original says the internal-PR runs were scored by both contractors and maintainers, with inter-scorer correlations of 50–60% (contractors) against 88–91% (maintainers), App. C.2. The brief and checklist say "scored by maintainers". This is a brief gap for the author's Flow D list, not a checklist error.

**N-3. P-2025-03 COI.**
- The mark `Minor` is right. The paper also says "our interviews with Microsoft employees" (§3.1, footnote 13).
- Suggested addition: "The authors report interviews with Microsoft employees (§3.1, footnote 13; read in the original on 2026-12-17); no funding or supplied data from the vendor is visible."
- The Selection item omits that the Table 5/6 observation counts cannot be reconciled with the stated samples, which the brief records. Marking Minor is still defensible.

**N-4. P-2026-05 additions.**
- Selection lacks the recruitment route: "we sent our study to 58 crowd workers", via a third-party platform with self-reported eligibility (§5.2.1, §3).
- Precision does not say that the Figure 6 error bars are 95% CIs (caption). That fits `Minor`, since the endpoints are not tabulated.
- The completion result (26/26 against 22/26, no test) is a second named result with no measure of uncertainty. The per-result sub-rule would mark it `Major` if a row relied on it. The register's `Weak` row does not obviously do so.

**N-5. P-2026-08 locators.**
- The COI quote has no section locator. The paper has it in "Acknowledgment" after §6.
- `No concern` for Transparency rests on a statement; I could not open the repository.
- Precision `Major` follows the rule. The paper's "95% ± 5%" is a sampling design, not a result interval, as the checklist says.

**N-6. Measurement marks.** P-2025-03 is `Major` for activity counts against a "productivity through technical debt" claim. P-2026-12 is `Minor` for authored PRs against a throughput claim. I accept the difference because the claims differ. It is a judgment pair worth keeping consistent in later batches.

**N-7. Post-work affiliation.** For P-2025-02 (Anthropic and Ohm Chip footnotes, "work done at METR") and P-2026-12 ("now at Microsoft", work done at CMU), the rule does not say whether a link visible only through a current affiliation counts. The author reads it as no. I accept `Minor` for both, since both footnotes state where the work was done and the same reading is applied. I recommend the maintainer put this reading in the rule text. Under the literal reading both would move up.

**N-8. Absence wording.** In P-2026-07 and P-2026-08 the Precision items say "point values only" and "no interval or test". I verified both statements in the original. Better wording is "the paper reports no …".

## The author's least-sure judgments in this part

- **P-2025-02, COI `Minor`:** agree (N-7). The Anthropic and Ohm Chip footnotes say the work was done at METR, and the free-token disclosure comes from the About page and is not backdated.
- **P-2026-05, COI `Major`:** agree. The first author works within the Anthropic Fellows Program, the second lists Anthropic, the Anthropic Safety Fellows Program is acknowledged, and Appendix A.1 describes internal Anthropic ethics review. The link is concurrent and visible. The rule says "could promote". The direction of the result is not used, per "same standard whatever the direction", so I accept `Major`.
- **P-2026-07, descriptive:** agree. There is no statistical control, and the paper's own comparison is across methods on one dataset. Finding 1 follows from this.
- **P-2026-08, observational with controls:** disagree (finding 1).
- **P-2026-12, Confounding `Minor`:** disagree for the review series (finding 2). It is `Minor` for Table I and Table IV.

## Other marks re-derived (agree)

| Brief | Marks (Sel / Conf / Meas / Prec / COI / Transp) |
| --- | --- |
| P-2025-03 | Minor / Minor / Major / Minor / Minor / Major. Agree; count 2. |
| P-2026-05 | Minor / No / Minor / Minor / Major / Minor. Agree; count 1. For Transparency, partial availability is `Minor`, as for P-2026-07 and P-2026-12. |
| P-2026-07 | Major / Minor / Minor / Major / Major / Minor. Agree; count 3. |
| P-2026-08 | Minor / Minor / Minor / Major / No / No. Agree; count 1. |
| P-2025-02 | Selection `Major`, Confounding `Minor`, Measurement `Minor`, Transparency `Minor`. Agree. |
| P-2026-12 | Selection, Measurement, COI and Transparency agree. |

Source kind (study) and the E3 cap are not an issue. No cap is cited or needed in these six briefs. The Tencent and Microsoft links are not vendor-on-own-customers' data.

## Outcome

**Corrections required.**

Findings 1–4 are material and have exact fixes above. All mandatory reading was completed. The P-2026-08 replication repository could not be opened and stays unresolved. The model-diversity check is not provided and is outside this part.
