# Issue #147 (C2): evidence matrices for Intent, Requirements and Design — implementation record

Date: 2026-12-16. Owning issue: [#147](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/147)
(sub-issues #89 INT, #90 REQ, #91 DES). Live plan:
[#143](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143).
Branch: `issue-147-c2-matrices`, from `main` at `7bceea9`.
Primary flow: hypothesis assessment under `governance/hypothesis-evaluation.md`
(*Evidence matrix*, *Direction and certainty*, *Derived verdicts* E1 to E8,
*Mechanism, test type and system links*, *Node output for the playbook*), in the
pipeline order of `research/workflow.yaml` (preregister, rate, assess, review).
No source changes state.

This is the author's record (Claude Fable 5.2, `claude-fable-5-2`, in the
hypothesis-steward role). The role's assigned model is `opus`; the session that
ran the C2 intake continued as steward, so the roles that check this work ran on
other models (raters: sonnet and opus; reviewer: sonnet). It is not an
independent review.

## What changed

1. **Six matrices**, all `derived: yes`: `research/hypotheses/{INT-1,INT-2,REQ-1,REQ-2,DES-1,DES-2}/matrix-main.md`, 42 rows (40 before the first review).
2. **Verdicts.** REQ-1 moves from `Open` to `Provisional support` at
   `Very low` certainty, from one `Supports` row (P-2026-19). INT-1, INT-2,
   REQ-2, DES-1 and DES-2 stay `Open` with their rows visible. (The first
   proposal also gave REQ-2 `Provisional support`; see *First independent
   review* below.)
3. **Node text** in `research/hypotheses/nodes/{INT,REQ,DES}.md`: dated
   assessment, method fields (context, mechanism, outcome, test type, system
   links), measures lacking, verdicts by function, detection metrics and
   intervention candidates.
4. **Register skeleton** `research/hypotheses/register.md`: three nodes and four
   links added to the system model, a C2 summary of findings and a C2 evidence
   gap map. `report/appendices/mechanism-hypotheses.md` is rebuilt from these
   files.
5. **Records:** the retrospective
   [pre-registration](issue-147-2026-12-16-c2-preregistration.md) and the
   [strength-rating record](issue-147-2026-12-16-strength-rating.md).
6. **E3 cap.** `governance/hypothesis-evaluation.md` names P-2024-07 (Hoffmann et
   al.) beside P-2026-04, by maintainer decision of 2026-12-16 in the project
   thread ("згоден з послабленням доказів", in answer to the question whether the
   cap should apply as for Chen–Stratton). The rule names this one further
   decided case and creates no general class.
7. **Uses.** The 26 C2 sources and P-2025-04 gain the register path in
   `current_use`, in their registry row and in their brief's list of
   repository locations. The register
   is a non-resetting `Current use` path (`governance/status-model.md`), so no
   state, date or `verification_id` changes. P-2026-01, P-2026-02 and
   P-2025-12 already list the register; their briefs gain a dated note of the
   new row.
8. **Report.** One sentence in `report/01_the_illusion.md` (Requirements,
   *Evidence boundary*) said that REQ-1 and REQ-2 remain `Open`; it now states
   REQ-1's verdict with its certainty and scope and that REQ-2 remains `Open`. It names no source. (Superseded
   on the same day: the sentence now points to the card and restates no verdict;
   see the last section.) The
   Intent and Design boundary sentences already say `Open` and are unchanged.

## How rows were chosen

- **Sources considered:** the 26 sources of the C2 intake, all `Verified` on
  2026-12-16 (PR #202), and every earlier registered source whose brief names an
  INT, REQ or DES hypothesis (none does). Two earlier `Verified` sources were
  added to DES-1 because they measure structure after adoption and the Design
  card already points to one of them: P-2026-02 (Agarwal et al.) and P-2025-12
  (He et al.). After the first review, every other registered brief was
  screened by script for Intent terms (marketplace, new application, venture,
  startup, initiative, portfolio, prioritisation), Requirements terms
  (requirement, specification, acceptance criteria, ambiguity) and Design terms
  (architecture, coupling, dependency, complexity, maintainability, clone,
  duplication, refactoring), and the hits were read. Two sources were added:
  P-2026-01 (Demirer et al., marketplace entry and usage series) to INT-1 and
  P-2025-04 (GitClear, moved-line and clone series) to DES-1. The other hits
  are review-history text, enterprise spending surveys, or uses of these words
  for something else (for example "specification" as a regression
  specification). The screen is by keyword, so a bearing phrased otherwise can
  be missed.
- **Bearing to row.** Each brief's section *Hypothesis cards this source bears
  on* gives a direction for each card. A `Supports` or `Cannot distinguish`
  bearing is entered as written. A `Context` bearing is entered as
  `Cannot distinguish`: the matrix has four directions and no `Context` value,
  and the C1 matrices did the same (for example P-2026-13 in TST-1). 20 of the
  42 rows come from `Context` bearings: Li et al. in INT-1; both INT-2 rows;
  all ten `Cannot distinguish` rows of REQ-1 (the briefs give `Context` for
  every REQ-1 row other than P-2026-19); P-2024-04,
  P-2025-17, P-2026-18 and P-2026-22 in REQ-2; P-2026-29 in DES-1; P-2026-30
  and P-2026-26 in DES-2. P-2026-02, P-2025-12, P-2025-04 and P-2026-01 have no C2
  bearing in their briefs; their rows are this record's judgement, checked by
  review. One row departs from its brief: P-2026-19 against REQ-2 is entered
  as `Cannot distinguish`, where the brief says `Supports (partial; indirect;
  weak)`; the brief's bearing is left for its next Flow C.
- **No row from a register hint.** Several Candidate Register notes said "may
  support" or "may weaken". The briefs did not adopt them as directions, and
  the matrices follow the briefs.
- **Nearest contrary and favourable results that are not entered as such.** For
  INT-1, Ye (P-2025-21) points against the prediction on proxies, and the two
  Product Hunt studies point with it on proxies. For REQ-2, Hill (P-2026-21)
  finds no reduction and a higher within-author rework rate, for a treatment
  that is a ticket reference, not the card's remedy. For DES-1, Borg et al.
  (P-2025-19) find no significant later-effort difference on a small system,
  and Xia and Miller (P-2026-26) and the two structure studies point with the
  card on proxies. Each is stated in the node text, so favourable, null and
  contrary evidence stays visible (#147 AC-3).

## Independence families

Shared labels: `product-hunt-launches` (P-2025-20, P-2026-23: one platform, as
both briefs note); `aidev-agent-prs` (P-2026-24 and P-2026-25, same authors and
cohort, and P-2026-27, a different team on the same AIDev dataset, which its
brief says is not an independent sample of projects); `cmu-vasilescu-group`
(P-2026-02, P-2025-12 and P-2026-20, the label the C1 matrices use; P-2026-02
also draws on AIDev, and keeps the author-family label it already has). Xia and
Miller (P-2026-26) use a different dataset; Courtney Miller is also a co-author
of P-2025-12, a link by name that the brief records; the row keeps its own
label, and no verdict depends on it because DES-1 and DES-2 have no `Supports`
row. P-2026-01 keeps its C1 label `nber-github-cohorts`; P-2025-04 is
`gitclear-vendor-telemetry`. The one matrix with a `Supports` row (REQ-1) has
one supporting family.

## Strength (E6) and caps (E3)

Every row was rated twice, blind, by `strength-rater` on claude-sonnet-5-5 and
claude-opus-5-5: 41 of 42 agree
([record](issue-147-2026-12-16-strength-rating.md)). The one disagreement,
P-2026-19 against REQ-1 (`Moderate` and `Weak`), was resolved as `Weak` by the
independent reviewer of part B. P-2025-12 against DES-1 is `Moderate` by both
raters and `Weak` by the independent reviewer of part C; the row carries
`Weak`, as the rating record explains. All 42 rows are `Weak`. The E3 cap for P-2024-07 does not change its value:
both raters derive `Weak` without it.

## Assessment lines

- **REQ-1:** direction `Supports`; start `High`, because the one
  `Supports` row is a randomised experiment; downgrades `indirectness` (two
  levels: a designed task with the LLM always present, hidden tests that encode
  the authors' intended rules, no delivery setting, no rework or effort measure) and `imprecision` (one level: 24 participants per condition, the
  adjusted contrast not significant after the paper's correction); certainty
  `Very low`; `triangulated: no`. Three levels for two reasons lies within the
  validator's bounds. No disconfirmation line is needed at `Provisional
  support` (E4); the C2 Flow E search of 2026-12-01 looked for contrary and
  null items, and those accepted are among the rows.
- **INT-1, INT-2, REQ-2, DES-1, DES-2:** `Open`, `Not assessed`, with no
  pre-registration line, as the workflow says for an `Open` matrix.
- **Pre-registration:** `retrospective`, dated 2026-12-16, `post hoc: none`.

One departure from the pre-registration's expectation, which is not a criterion:
it expected a controlled hand-off experiment to be a hoop for DES-1. The node
text records the DES-1 test type as a straw in the wind, because Borg et al. had
power for large effects only on a system too small for architectural effects,
and the card states no effect size.

## Checks

- `python3 tools/hypothesis_register.py build` and `check`: the register matches
  the cards.
- Repository validator, evidence-state check, repository intelligence, the
  Repository Gate and the test suite: results are in the PR body.
- E7: no brief quote or number changed in this change, so `claim_check.py` was
  not re-run; the figures in the node text were copied from the briefs and
  spot-checked against them.

## Open items for the maintainer

1. **REQ-2.** The reviewer of part B offers an alternative that only the
   maintainer can choose: keep P-2026-19 as `Supports` for REQ-2 on an explicit
   decision that accepts a broader reading of the remedy. The author took the
   reviewer's preferred fix, so REQ-2 is `Open`.
2. **Unstated conflict-of-interest items.** Several C2 briefs mark the item
   `No concern` for university authors with no funding or conflict statement;
   the rubric's literal rule counts an unstated item as a major concern. No row
   value depends on it today. The briefs are not edited here.
3. **E3 beyond the decided cases:** P-2026-18 (Google authors, Google's model
   and code), P-2025-17 (Microsoft authors, Microsoft respondents) and
   P-2025-04 (GitClear, its customers' repositories). Their rows are `Weak` by
   derivation. The brief of P-2024-07 still presents its E3 question as open;
   it is decided and the brief is not edited here.
4. **Model diversity.** Author, raters and reviewer are Claude-family models.
   The once-per-cluster check by a human or a model outside that family is not
   provided.
5. **Carried from the final verification reviews** (non-material wording points
   in single briefs) and the stale bearings of P-2026-04: unchanged here.
6. **#147 AC-1** (node inventories with the actual baseline in #89, #90, #91)
   is not addressed by this change.

## First independent review, 2026-12-16

Three part reviews on claude-sonnet-5-5 in a clean worktree at `d834ff8`, each
with the briefs of its node read in full:
[part A, Intent](issue-147-2026-12-16-c2-matrices-review-part-a.md),
[part B, Requirements](issue-147-2026-12-16-c2-matrices-review-part-b.md),
[part C, Design](issue-147-2026-12-16-c2-matrices-review-part-c.md). Each
returned `Corrections required`. Part C found no material finding and withheld
`Confirmed` because long registry cells outside its part were cut in its
display. This is review round one for the change.

Material findings and what was done:

- **Part A, finding 1.** P-2026-01 was missing from INT-1. Added as
  `Cannot distinguish` / `Weak` (rated blind twice), with one sentence in the
  node text written from the brief's marketplace section. The sentence keeps
  the Android increase visible, which the reviewer's proposed wording ("early
  usage not up") would have dropped. The other briefs were screened, as
  described above.
- **Part B, finding F1.** P-2026-19 was `Supports` for REQ-2 although its
  treatment (self-written obligations) is not the independently grounded
  remedy, while Hill and Tufano were not given a direction for the same kind
  of mismatch. The row is now `Cannot distinguish`, REQ-2 is `Open`, and the
  summary, gap map, node text, function and intervention rows, changelog and
  report sentence follow.

Non-material findings:

- Part A: 2 (INT-1 test type: kept, with the reviewer's added clause), 3 (Kim
  wording), 4 (Cao: the pre-period coefficient is added; the venture-control
  figures the reviewer cites were not added, because the author did not
  re-verify them), 5 (Asam and Heller wording), 7 (system-link sentence):
  applied. 6 (stale E3 text in the P-2024-07 brief): not applied, listed above.
- Part B: F2 (resolution recorded), F3 (hedged wording for the REQ-1 link in
  the node text, function row, system-model row and changelog), F4 (Pasquale
  counts), F5 (ALT-1 sentence), F6 ("measures"), F7 (significance wording):
  applied. F8 (scope silent on hidden-test failures for REQ-1): recorded in
  the rating record; the scope is not edited.
- Part C: 1 (He et al.'s null and size-control results added), 2 (reviewer's
  `Weak` for P-2025-12 recorded and adopted), 3 (Eun wording), 4 ("about one
  rule in five"), 5 (DES-2 rows described), 6 (system links reworded to the
  model's one link), 7 (AIDev dependence of P-2026-02 stated), 8a (P-2025-04
  added as a row, rated blind twice), 8b (post hoc note in the
  pre-registration), 8c (dated notes in the P-2025-12 and P-2026-02 briefs):
  applied.

The corrected head goes to a second review. Under the round limit, a second
`Corrections required` on this change puts the decision with the maintainer.

## Second independent review, 2026-12-16

Three part reviews of the corrected head `8a4bacc`, by `claude-sonnet-5-5` in
sessions other than the first round's, each returned `Confirmed` with
non-material findings only. The reports are filed verbatim:
[part A](issue-147-2026-12-16-c2-matrices-second-review-part-a.md),
[part B](issue-147-2026-12-16-c2-matrices-second-review-part-b.md),
[part C](issue-147-2026-12-16-c2-matrices-second-review-part-c.md).
Each reviewer reports the whole of `evidence/SOURCES.md` and every brief of its
part read in full. Limits the reviewers state: the original of P-2026-01 could
not be opened (part A checked that row and sentence against the brief only);
part B did not read lines 1 to 218 of `governance/hypothesis-evaluation.md`
and did not run the Repository Gate (parts A and C ran it); published
versions and replication packages were not opened. None of the reviews is the
model-diversity check.

No content was changed after the reviewed head: this commit adds the three
reports, this section, the work-record outcome and the workflow fields of the
six state files. The non-material findings are therefore not applied here and
are carried, for the maintainer to accept or to send to a follow-up change:

- Part A. N1: give Cao and Bhatia's survival figures as 3.5 and 5.8 points for
  partial and full exposure, with the venture-control figures (3.1, not
  significant, and 5.1) and the 2021 yearly coefficient against 2023 and 2024.
  N2: dated notes in the P-2024-07 brief (E3 decided) and the P-2026-23 brief
  (solo share of the daily Top 10 fell). N3: "slightly on SourceForge" and
  "new non-incumbent cohorts" in the Demirer sentence. N4: INT-2 system link
  names Design, which the model reaches only through Requirements. N5: record
  that P-2026-12 was considered for INT-1 and not entered. N6: Ulloa et al.
  concern accountability for AI-assisted work, not for admission decisions.
- Part B. 1: dated notes in the P-2026-19 and P-2026-18 briefs for the REQ-2
  reading. 2: REQ-2 test type is `Straw in the wind` although no row bears on
  the remedy as specified (`None available`, or a qualifying clause). 3: the
  P-2023-04 brief also enters ALT-1 as very weak. 4: say that the REQ-1
  falsifier concerns AI-assisted drafting, which Onagh and Nayebi's
  participant-written templates do not test. 5: Pasquale et al. print rates;
  the story counts are derived. 6: "one or two stories" in the P-2025-16
  brief. 7: model diversity.
- Part C. 1: "report … an early signal" instead of "find" for Ghimire and
  Damian's odds ratio. 2: DES-1 is untested for its mechanism, not on its
  endpoint (Borg et al. measure the endpoint once). 3: the strengths of
  P-2025-12, P-2026-02 and P-2025-04 are derived from prose, because these
  briefs predate the strength checklist and carry no DES-1 line. 4: the
  GitClear shares are derived from appendix counts (the main table prints
  24.8% and 9.5%). 5: one of Agarwal et al.'s panels has a raised complexity
  coefficient two months before adoption. 6: record that P-2025-03 was
  screened for DES-1 and not entered.

None of these changes a row, a direction, a strength or a verdict.

## After the second review: the chapter sentence, 2026-12-16

An automated review comment on PR #203 pointed out that the changed "Evidence
boundary" sentence in `report/01_the_illusion.md` (Requirements) restated the
REQ-1 verdict and its basis, which rests on P-2026-19 alone, while that
source's `Current use` lists the register and not the chapter; the status
model says a material chapter change that relies on a source triggers Flow D.
The author checked `governance/status-model.md` (Flow D, *Hypothesis register
uses*) and `governance/integration-audit.md` (implicit dependencies) and
judged the point sound. The sentence now points to the requirements card for
the current verdicts and does not restate them, so the chapter does not rely
on the source and no source state changes. This is one content edit after the
head the second review confirmed; it was sent to a separate review of that
edit alone (`claude-sonnet-5-5`, head `3b38425`), which returned `Confirmed`
with non-material findings only:
[record](issue-147-2026-12-16-c2-matrices-chapter-sentence-review.md). Its
finding 1 (this pointer) is applied here; findings 2 and 3 (wording of the
sentence) are carried with the second review's non-material findings.
