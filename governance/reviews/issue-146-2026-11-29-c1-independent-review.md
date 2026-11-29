# Issue #146 (C1) — independent review of the Code, Review and Test matrices, verdicts and Flow D state

Date: 2026-11-29. Owning issue: [#146](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/146)
(sub-issues #92, #93, #94). Owner plan: [#143](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143).
Candidate: branch `issue-146-c1-matrices`, head `7b45e1e1884fbc1ef183d96e9129ed7ecebdfccb`,
base `origin/main` `abd9428b9b80c52cb8077c7ac8f01e394a493ee2` (fetched at review
time; the head is 0 commits behind). Reviewed object: exactly
`git diff abd9428 7b45e1e` (33 files).

This is a pre-merge candidate review. It does not state that anything is merged,
canonical, verified or ready for merge. The review was made before this record
existed in the tree. Adding this record makes Repository Intelligence stale until
it is rebuilt.

## Independent review

- **Primary agent or reviewer:** Claude Opus 5.5, named as co-author of commits `671a70f` and `7b45e1e`.
- **Independent reviewer:** Claude Fable 5.2 (claude-fable-5-2), separate clean-context session; did not write the change.
- **Reviewer model ID and session:** `claude-fable-5-2`. The review ran as a separately launched agent context with no earlier conversation. Disclosure: this reviewer's attribution names the umbrella session `session_01K7YjAy8yhFUUMo9CiazAm9`, the same one named in the author's commit trailers. The model differs from the author's.
- **Access to the author's notes or session:** No access to the author's conversation, notes or reasoning. Inputs disclosed: (1) the committed implementation record and work record; (2) the launching brief, which listed the scope, the focus points and the checks to run; (3) the #153 Batch B review record part 1, read for the record shape.
- **Flow reviewed:** Flow D — changed repository use, per-cluster rule under #146, with a same-PR final verification proposal for nine sources and a reset for seventeen; hypothesis evaluation method for the verdicts.
- **Materials independently checked:** `AGENTS.md`; the hypothesis-evaluation, status-model, integration-audit and independent-review playbooks; issue bodies #146, #92, #93, #94 and the comments on #146 (none) and #143; the full register diff and the unchanged Code, Review and Test card text around it; all 60 matrix rows; the 26 briefs (card tables, findings, dependence notes and the changed state sections); the registry diff; the implementation record, work record, changelog and handoff line; other REV-1 and "triangulated" mentions in the register, `README.md` and `report/`.
- **Originals opened by the reviewer:** see [Originals opened](#originals-opened). The reviewed 4 August 2026 edition of P-2026-04 could **not** be opened; the canonical URL now serves a later edition (finding 1).
- **Numbers recomputed:** see [Numbers recomputed](#numbers-recomputed).
- **Applicable rival selection, predictions/results and diagnostic conclusions checked:** Yes, per card; see [Verdicts](#verdicts).
- **Outcome:** `Corrections required`
- **Discrepancies found:** eight numbered findings below. The two that decide the outcome: the Chen–Stratton source has a newer edition with different figures than the reviewed one (finding 1), and the REV-1 upgrade is scoped beyond what the two families measure and rests on an open maintainer decision (findings 2 to 4).
- **Corrections completed:** None by the reviewer. The reviewer edited no file other than this record.
- **Human decision required:** Yes. (a) How to treat the changed Chen–Stratton source (Flow C; escalation is mandatory for a superseded source). (b) The REV-1 review-process verdict, which the implementation record itself leaves to the maintainer. (c) The REV-2 non-split, likewise.
- **Review date:** 2026-11-29.

## What the outcome covers

`Corrections required` applies to the whole diff at head `7b45e1e`. Under the
[same-PR rule](../status-model.md#same-pr-final-verification), condition 2, the
proposed `Verified` / 2026-11-29 state of the nine register sources does not
stand on this head: the corrections need a commit that is not record-only, and
the review is repeated on the new head. This is not a partial confirmation; no
source is `Confirmed` by this record.

| Item | Result on this head |
| --- | --- |
| REV-1 (review-process component) → `Plausible — triangulated` | Not warranted as written (findings 1 to 4) |
| COD-1 retained `Provisional support` | Agreed; one supporting sentence rests on a superseded edition (finding 1) |
| COD-2, REV-1 (mechanism and consequences), REV-2, TST-1, TST-2 retained `Open` | Agreed; REV-2 non-split is permissible (maintainer's call) |
| Matrix rows (60) | 58 agreed; P-2026-13 in REV-2 (finding 5); every P-2026-04 row pending finding 1 |
| P-2026-04 proposed `Verified` | Cannot stand (finding 1) |
| Other eight proposed `Verified` (P-2023-01, P-2025-01, P-2025-02, P-2025-03, P-2026-01, P-2026-02, P-2026-03, P-2026-05) | No discrepancy found in their rows, sentences or state; confirmable on a corrected head, subject to finding 4 |
| Seventeen resets to `Needs re-verification` / — | Correct |
| Favourable, null and contrary evidence visible (#146 AC-3) | Yes |

## Originals opened

Direct `curl` through the proxy to `fion.ac` and `arxiv.org` returned `CONNECT
tunnel failed, response 403`. Originals were read through WebFetch (page or PDF
converted to text and answered by a helper model that quotes only short
strings). "Confirmed" means an exact-string question against that conversion.

| Source | Opened | Result |
| --- | --- | --- |
| P-2026-04 Chen–Stratton | `https://fion.ac/jellyfish.pdf`, three passes on the first ~100,000 characters (title page to p. 32, §4.4) and one pass from offset 90,000; `https://fion.ac/` | **The reviewed edition was not served.** Title page: "Current: November 19, 2026", "First: January 7, 2026", "Job Market Paper". Introduction: "445 million work events of 720,542 workers across 655 firms, from January 2021 to August 2026"; agents: "35.7% for pull requests opened" (§4.3: 1.73 per worker-month on a baseline mean of 4.83); "13.7% on issues and 18.0% on epics", the issue effect called "borderline significant"; "the average time from the code's review submission to its merge increases by 56.1%". The strings 3.45, 7.03, 1.22, 5.34, 3.67, 11.84 and 4.14 do not occur in the text reached. The review-process section (after p. 32) was not reached, so its coefficients, standard errors, baselines and pre-period plots in the new edition are unread. The 4 August edition (SHA256 in the brief) could not be obtained, so +3.45 days on 7.03 is **not confirmed by this reviewer against any original**. |
| P-2026-12 He et al. (enterprise) | arXiv abstract page v3 (submitted 3 July 2026; v3 11 November 2026) and v3 HTML, §IV-C, Tables I and IV, App. C-D | Confirmed: PR volume about 3.1× over the January–April 2025 baseline; reviewer pool 1.5×; "so load per reviewer roughly doubled (2.0×)"; human review 89% → 68%; automated review about 19% → 84%; substantive human review about 39% → 21%; Table IV pooled / post-mandate: comments +0.073 / +0.083, review lead +0.140 / +0.181, total cycle +0.154 / +0.202, rounds −0.014 / −0.007 (n.s.), human coverage −0.016 / −0.002 (n.s.), P(merged) +0.006 / +0.011, P(revert) −0.059 / −0.067; Table I log(1+Avg Review Time): adoption +0.111\*, post-mandate −0.029 (n.s.); P90 cycle time peaked near 66 hours and receded; substantive-review queue about 73 hours in 2026 against about 63 before. **Design of the load figures:** "Trends in review supply across the organization form a single time series, so we report them descriptively rather than model them" (finding 3). The paper attributes the P90 recovery to routing around review, and says the substantive-review queue "never returns to its earlier speed". |
| P-2025-11 Faros | report page | Confirmed: "merge 98% more pull requests"; "PR review time increases 91%"; "154% increase in average PR size"; "9% increase in bugs per developer"; no significant company-level correlation; lowest-two versus highest-two adoption quarters per team. |
| P-2026-16 Linux Foundation | report PDF, two passes | Confirmed: 64% / 55% / 46% increased-review shares (large / medium / small); Figure 1 note "Q39 x Q28 x Q29. Number of respondents = 174."; the solo-maintainer sentence. New: "of the 234 contributors and/or maintainers surveyed, 206 identify as contributors and 134 as maintainers (Figure 23)" (finding 7). |
| P-2026-08 Crupi et al. | arXiv abstract page v1 | Confirmed: 10% of human-reported issues; "~40%" of additional comments meaningful; "nor as a mean to save code review time". Body figures (447, 23%, 56%) not reopened; they were confirmed in the #153 review today. |
| P-2024-03 Cihan et al. | arXiv abstract page v2 | Confirmed: 73.8% resolved; 5h52m → 8h20m. |
| P-2026-01 NBER | official page | Issue May 2026, revised September 2026 (no newer revision); abstract: cumulative 30%, 180%, 240% commits; 240% "falls to 30% for actual releases". |
| P-2025-03, P-2026-02, P-2026-05 | arXiv abstract pages without version suffix | Latest versions are v3 (28 January 2026), v2 (27 January 2026) and v2 (1 February 2026): the reviewed versions. |

Not opened in this review: the originals of P-2023-01, P-2025-01, P-2025-02,
P-2026-03 (unchanged versions, last reviewed in October; their register sentences
are generic and were checked against the briefs only) and of the other Batch B
sources (opened by the #153 reviewers today). Those stay "checked against the
brief", not validated against the original by this reviewer.

## Numbers recomputed

By script (Python, inline), from the brief or original values:

- Chen–Stratton, 4 August edition as recorded in the brief: 1.22 / 5.34 = 22.8%; 0.12 / 3.67 = 3.3%, interval (0.12 ± 1.96 × 0.17) / 3.67 = −5.8% to +12.3%; 3.45 / 7.03 = 49.1%, interval 3.45 ± 1.96 × 1.60 = **+0.31 to +6.59 days** (z = 2.16); assistants: −0.38 / 0.97, 0.94 / 0.55 = 1.71, 0.05 / 0.07, 1.76 / 0.61 = 2.89 (only reviewer participation excludes zero). These match the register and correction R-2.
- Chen–Stratton, 19 November edition: 1.73 / 4.83 = 35.8% (printed 35.7%).
- He et al.: 3.1 / 1.5 = 2.07; exp(0.181) − 1 = 19.8%; exp(0.202) − 1 = 22.4%; exp(0.111) − 1 = 11.7%.
- Crupi: 45 / 447 = 10.1%; 103 / 447 = 23.0%; 115 / 269 = 42.8%. Cihan: (500 − 352) / 352 = +42.0%. Armesto and Kolb: 505, 478, 245, 122 issues over 58.50 hundred tasks = 8.63, 8.17, 4.19, 2.09; 257 / 32.00 = 8.03.
- Matrices parsed by script: 7 labels, 60 rows, 26 distinct Source IDs, no repeated ID within a matrix; row counts 18 / 4 / 6 / 15 / 11 / 3 / 3.

## Verdicts

**REV-1, review-process component: `Provisional support` → `Plausible — triangulated`.**
Judged against the verdict table and "Judge evidence by fit and independence".
The two families are independent in data and authorship, and both are
observational; the verdict vocabulary does not require causal identification, so
design alone does not rule the verdict out. It is still not warranted on this
head, for four reasons (findings 1 to 4):

1. One of the two moderate families is cited from an edition that the source's
   own URL no longer serves; the current edition has a different sample and
   different headline estimates, and its review section is unread.
2. The stated scope has two outcomes, "review elapsed time and per-reviewer
   review load". Only elapsed time is measured by both families. Per-reviewer
   load is measured by He et al. alone, as a descriptive single time series that
   the authors decline to model. Chen–Stratton does not measure load per
   reviewer; its participation result (more workers reviewing) is, if anything,
   capacity widening. Self-reported review time in the Linux Foundation survey is
   weak. One moderate family is not triangulation.
3. "Methodological adequacy" has to be addressed at the claim. The brief records
   pre-period movement on the very plots the verdict uses (merge latency 11A,
   change requests 12A, reviewer participation 13C) with no pretrend test
   reported; the register mentions "pre-period movements" in a subordinate
   clause about assistants and gives no interval for +3.45 days, whose
   approximate 95% interval is +0.31 to +6.59.
4. The author's record leaves the decision to the maintainer. No decision is
   recorded on #146 or #143.

A narrower proposition — review elapsed time is longer with agent adoption
(firm level) and for AI-labelled PRs (one enterprise) in the observed settings —
is the part on which the two families do converge, and the limiting evidence
(receding P90, assistant nulls) is stated. Whether that narrower part merits
`Plausible — triangulated` can be judged only after the Chen–Stratton edition is
re-reviewed; until then the supportable verdict is the earlier
`Provisional support`.

**COD-1 retained `Provisional support`.** Agreed. Neither moderate family
measures correct, accepted useful change, and He et al.'s merged-PR re-estimate
is correctly entered against the claim at the merge boundary. The rules do not
require more. The Chen–Stratton sentence needs re-basing (finding 1): the
current edition reports +13.7% on issues ("borderline significant") against
+35.7% PRs, a different contrast from "+23% against an uncertain +3%".

**COD-2, REV-1 (mechanism and consequences), TST-1 retained `Open`.** Agreed; no
source tests the stated proposition. Descriptive adoption is correctly not
counted.

**REV-2 retained `Open`; not split.** Permissible. The hypothesis is a specified
combination evaluated against actual practice; no source tests it, and the three
component studies are visible as `Weakens` rows with the considered alternative
recorded. The rules do not clearly require a split or a `Weakened` verdict for a
component. One caution for the maintainer: the same symmetry rule that forbids
narrowing a remedy in order to reject it also forbids later calling the tested
aids "not appropriate" in order to protect it; the prose should keep saying that
the tested aids did not deliver.

**TST-2 retained `Open`.** Agreed. One narrow `Supports` row with a detection
loss that partly meets the card's own weakening condition does not clearly
require `Provisional support`.

## Findings

Each finding gives location, problem and required correction.

1. **Chen–Stratton (P-2026-04) has a newer edition; the reviewed edition's figures are presented as current.**
   *Location:* `evidence/SOURCES.md` row P-2026-04; `evidence/primary/2026-chen-stratton-firm-production.md` front matter and "Cluster-end Flow D proposal" ("Source, version and findings are unchanged"); register COD-1 and REV-1 assessments, all four P-2026-04 matrix rows and the E-CHEN-STRATTON pointer; implementation record trace row P-2026-04 and checklist ("source versions unchanged from the reviewed briefs").
   *Problem:* the canonical URL now serves an edition dated 19 November 2026 (655 firms, 720,542 workers, data to August 2026; agents: PRs +35.7%, issues +13.7% "borderline significant", epics +18.0%, submission-to-merge time +56.1%). The brief reviews the 4 August 2026 edition (718 firms, 725,938 workers, data to March 2026; +22.8%, +3.3% with an interval spanning zero, +3.45 days on 7.03). This is a Flow C trigger and an `AGENTS.md` escalation case (superseded source). The integration-audit checklist item "Correct source version and source-ground-truth fields were checked" is not met. Limits of this observation: helper-model text conversion, pages 1–32 only; the new edition's review-section coefficients were not reached; the direction of the review result appears unchanged.
   *Required correction:* withdraw the `Verified` / 2026-11-29 proposal for P-2026-04; record the new edition and reset the source as Flow C requires (`Needs re-review`, `Needs re-verification`, `Last verified` —), or record a dated maintainer decision on the treatment; escalate. Until the new edition is reviewed, the register must either mark every Chen–Stratton figure as "4 August 2026 edition, superseded on 19 November" or not rest a new or raised verdict on it. Other repository uses (`README.md`, `report/01`, `report/02`) fall under the same Flow C and are outside this diff.

2. **The REV-1 upgrade's scope reaches beyond what two families measure.**
   *Location:* register, "REV-1, review-process component" ("review elapsed time and per-reviewer review load rise with it … Two independent families with direct process measures converge"); matrix label; *Assessment history* paragraph; `CHANGELOG.md` second bullet; implementation record verdict table.
   *Problem:* per-reviewer load is measured in one family only (He et al., descriptive); Chen–Stratton measures elapsed time, change requests, comments and the share of workers reviewing, not load per reviewer. "Rise with it" also reads as a volume-linked relation; neither study links elapsed time to volume (He et al.'s lead-time estimate compares AI-labelled with other PRs). The pre-period movement on the outcome plots used and the interval of the +3.45-day estimate are not stated at the claim.
   *Required correction:* restore `Provisional support` for the part on the corrected head (label, prose, history paragraph, changelog, records). If the upgrade is proposed again after finding 1 is resolved, limit the triangulated scope to review elapsed time (and, if wanted, review comments per PR, which both report), state per-reviewer load as a single-family descriptive observation, state the interval and the outcome-specific pre-period movement, and write the relation as an association in the observed settings.

3. **He et al.'s load and coverage figures are attributed to the wrong design.**
   *Location:* register, same paragraph: "He et al. (one enterprise, separate proprietary data, staggered difference-in-differences) report PR volume 3.1× against a reviewer pool 1.5× …"; `evidence/primary/2026-he-enterprise-2x-mandate.md`, "Review load (RQ3, §IV-C)" and the strength note "moderate for the review-load and coverage observations (large panel, within-firm)".
   *Problem:* the 3.1× / 1.5× / 2.0× figures and the review-share changes (89% → 68%, 19% → 84%, 39% → 21%) are organization-wide before/after series against a January–April 2025 baseline, which the paper says it reports "descriptively rather than model[s]". The difference-in-differences design applies to authored PRs per developer; Table IV is a per-PR regression on a non-randomized label. PR volume is total volume, not volume attributed to AI.
   *Required correction:* in the register, label the load and coverage figures as descriptive organization-level series and Table IV as per-PR label estimates. Add the same statement, with the baseline period, to the brief before P-2026-12's final verification, and reconsider whether "moderate" fits the load observation.

4. **An open maintainer decision blocks the proposed final state.**
   *Location:* implementation record, "Follow-ups" and checklist ("Open: … the maintainer decision on the REV-1 upgrade and the REV-2 non-split"); work record `human_decision`.
   *Problem:* the integration-audit completion checklist requires "No unresolved correction or human decision remains" before `Verified`. The sources whose changed use carries the undecided verdicts are proposed `Verified` regardless. A raised hypothesis verdict is also a change of stated confidence that the work record does not show as approved; it cites only the selection of #146.
   *Required correction:* record the maintainer's dated decision on both points (human decision record) before the repeat review, and cite it in the work record; or keep both verdicts as retained and say so.

5. **P-2026-13 (Kaufman et al.) is `Moderate` in the REV-2 matrix against the brief's own strength note.**
   *Location:* register, REV-2 matrix, row P-2026-13.
   *Problem:* the brief says "moderate within the task …, weak for production review". REV-2 is a production review remedy; the task is judging postconditions for single functions. Strength is to be judged "for this hypothesis".
   *Required correction:* set the row to `Weak`, or state in the REV-2 prose why the within-task strength carries to the remedy claim.

6. **"GitHub's unquantified claim" is inexact.**
   *Location:* register, REV-2 assessment, last sentences.
   *Problem:* the post gives a figure ("roughly a third" less back-and-forth) with no count, measure or comparison (brief: "unquantified basis").
   *Required correction:* write, for example, "GitHub's 'roughly a third' claim, which has no stated basis".

7. **Correction R-3 states a denominator the source does not support.**
   *Location:* implementation record, "Register corrections" R-3 ("the review-time item is the maintainer subset (n = 174)") and the P-2026-16 trace row; `evidence/primary/2026-linux-foundation-oss-genai-survey.md`, review-time bullet and REV-1 row ("text, n = 174").
   *Problem:* the report counts 134 maintainers and 206 contributors (overlapping) among 234 respondents; Figure 1's note gives 174 respondents for a cross-tabulation (Q39 × Q28 × Q29). 174 is therefore not a count of maintainers, and the report does not explain it. The register sentence itself follows the source's wording ("64% of maintainers on these projects") and can stay.
   *Required correction:* correct R-3 and the trace row to say that the source words the result as maintainers' reports and that the Figure 1 denominator (174) exceeds the 134 respondents who identify as maintainers, unexplained. Record the 134 / 206 counts and this ambiguity in the brief before P-2026-16's final verification.

8. **The implementation record contradicts the head it describes.**
   *Location:* implementation record, "What changed" ("No source brief, registry state, chapter 1–17 text, protocol or other cluster's card changed"; file list without `evidence/SOURCES.md`, the 26 briefs, `governance/memory.md` and the regenerated Repository Intelligence context) and the opening line that still points to "what this commit does not yet do".
   *Problem:* the later audit section supersedes only the *Flow D state* section; the "What changed" list remains false for head `7b45e1e`, which changes the registry and 26 briefs.
   *Required correction:* update "What changed" and the opening lines to the actual head, or mark them as describing commit `671a70f` only.

## Matrix rows and assessment sentences

Every row was compared with the brief's card table, findings, strength note and
dependence note; every sentence naming a source was compared with the brief
figures. Apart from findings 1, 3, 5 and 6:

- **Numbers:** every register figure matches its brief (NBER +240% / +30% is the September revision's Figure 1 headline; Faros +98%, +91%, +154%; He et al. +0.347 / +0.354, 91% → 85%, 35 → 61 lines, +0.181 / +0.202, 39% → 21%, 19% → 84%, p = 0.78; Linux Foundation 64 / 55 / 46%; Cihan 73.8%, 5h52m → 8h20m; Xu p = .086; Crupi 10% / 23% of 447, about 43%, 56%; Balepur n = 7 versus 6; Du 94–98%, recall 0.75–0.88, 90% threshold; Armesto and Kolb 5,850 versus 3,200 tasks).
- **Directions that differ from a brief's card table** (P-2025-12, P-2026-12, P-2024-03, P-2026-08, P-2025-02, and "Context" entered as `Cannot distinguish`) are each explained in the implementation record and are reasonable. P-2026-12 as `Weakens` / `Weak` for COD-1 is fair: the merged-PR coefficient keeps pace, with correctness unmeasured and the gate changed, both stated.
- **Rows without a card-table entry in the brief** (P-2026-14 and P-2026-15 for REV-1 mechanism; P-2026-13 for TST-2; P-2026-09 for COD-2, REV-1, TST-1, TST-2; P-2025-10 for COD-1, COD-2) are all `Cannot distinguish` / `Weak` and the prose states the judgment. Acceptable.
- **Independence families:** the three Vasilescu-group studies share one label, the two METR productivity studies share one, DORA has one; the two `Supports` / `Moderate` families of the REV-1 process matrix are distinct in data and authors. No dependent rows are counted as independent.
- **AC-3:** favourable (Peng, Chen et al., Kazemitabaar, He et al. reverts and null fix difference, METR scoring), null (Stray, assistant estimates, He et al. rounds and coverage) and contrary rows (He et al. for COD-1, METR horizon for the REV-1 mechanism, three REV-2 `Weakens` rows) are visible in matrices and prose.

## Flow D and state

- Registry and brief front matter agree for all 26 (checked by script): nine `Verified` / 2026-11-29 with `independent_review = "Confirmed"` and an unchanged `Current use`; seventeen `Needs re-verification` / — with the register path added in both places. No other registry column changed.
- `Current use` reflects actual locations for all 26; the seventeen briefs' "Repository locations" lists were updated.
- The seventeen resets follow the status model. The deviation (no same-day `Verified` because the earlier date is also 2026-11-29) is correctly reasoned and consistent with the transition gate.
- The nine `Verified` proposals follow the same-PR mechanics (proposed state and date in the head, brief `Confirmed`, work record not `Confirmed`). They do not stand on this head because of the outcome; P-2026-04 additionally because of finding 1, and the set because of finding 4.
- Audit trace: accurate against the briefs for all rows except the P-2026-04 version statement (finding 1), R-3 and the P-2026-16 row (finding 7) and the "What changed" section (finding 8).
- Surfaces: `report/02_broken_mechanics.md` ("the supported process component") stays accurate under either verdict. The register's "No full-chain `Plausible — triangulated` verdict is assigned" stays true.

## Checks run

With `PYTHONDONTWRITEBYTECODE=1`, on head `7b45e1e`, clean working tree:

| Check | Result |
| --- | --- |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 190 tests, OK |
| `python3 -m tools.repository_validator` | Repository contract passed |
| `python3 -m tools.evidence_state_check` | Evidence-state integrity passed |
| `PYTHONPATH=. python3 tools/evidence_transition_gate.py --policy-root . --candidate-root . --repo . --base origin/main` | Evidence-state transitions passed |
| `python3 tools/repository_intelligence.py --config governance/repository-intelligence-config.json verify` | Context is fresh |
| Repository Gate | Not run; expected to fail until a record-only commit sets the work record |

Passing checks do not establish review, verification or completion.

## Corrections required

1. P-2026-04: withdraw the `Verified` proposal, record the 19 November 2026 edition, reset or obtain a dated maintainer decision under Flow C, and stop presenting the August figures as current (finding 1).
2. REV-1 review-process component: restore `Provisional support` on the corrected head in the label, prose, *Assessment history*, changelog, handoff line and records; any later upgrade to be narrowed as described (finding 2).
3. Label He et al.'s load and coverage figures as descriptive and Table IV as per-PR label estimates (finding 3).
4. Record the maintainer decisions on the REV-1 verdict and the REV-2 non-split before the repeat review (finding 4).
5. P-2026-13 strength in REV-2 (finding 5).
6. GitHub claim wording (finding 6).
7. R-3 and the Linux Foundation denominator (finding 7).
8. Implementation record "What changed" (finding 8).

The repeat review can be limited to the delta if the delta is limited to these
corrections.

## Observations

No correction required.

- The register lists the receding P90 cycle time as limiting evidence. The source also says the recovery came from routing around review and that the substantive-review queue stayed slower (about 73 against about 63 hours; in the brief). Adding it would complete the picture in the other direction.
- Crupi et al. add that higher review cost may be offset by later quality gains (in the brief); the register's "leave a complementary role open" covers it loosely.
- The audit is called "cluster-end" while #146 work continues (#92–#94 AC-1 inventories, the seventeen final verifications). Any later C1 change to these cards resets the nine again; that is allowed, but the label may mislead.
- The thirteen Batch B briefs still carry #153 text that says the repeat review is pending and the state "proposed". That text is on `main` and outside this diff; the new sections say they supersede it.
- #143 still says the register has no triangulated verdict; with correction 2 it stays true for now.
