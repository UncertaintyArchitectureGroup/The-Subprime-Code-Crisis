# Issue #177 (HUM-3): evidence matrices for the three parts — implementation record

Date: 2026-12-17. Owning issue: [#177](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/177)
(AC-3 and AC-5). Live plan:
[#143](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143).
Branch: `issue-177-hum3-matrices`, from `main` at `95895fb`.
Primary flow: hypothesis assessment under `governance/hypothesis-evaluation.md`
(*Evidence matrix*, *Direction and certainty*, *Derived verdicts* E1 to E8,
*Mechanism, test type and system links*), in the pipeline order of
`research/workflow.yaml` (preregister, rate, assess, review). No source changes
state, and no new source is searched for or registered.

This is the author's record (Claude Fable 5.2, `claude-fable-5-2`, in the
hypothesis-steward role). The role's assigned model is `opus`; the session that
wrote the HUM-3 card continued as steward, so the roles that check this work
ran on other models (raters: sonnet and opus; reviewer: sonnet). It is not an
independent review.

## What changed

1. **Three matrices**, all `derived: yes`:
   `research/hypotheses/HUM-3/matrix-{premise,mechanism,remedy}.md`, 18 rows
   from 13 `Verified` sources.
2. **Verdicts.** The premise (volume per receiver) moves from `Open` to
   `Provisional support` at `Very low` certainty, from one `Supports` row
   (P-2026-12), for one handoff (code to review) in one firm. The mechanism
   with its consequences and the remedy stay `Open` with their rows visible.
3. **Card** `research/hypotheses/HUM-3/card.md`: the status paragraph, a dated
   assessment for each part, the three matrices and the method fields
   (context, mechanism, outcome, test type, system links) for each part. The
   card's statement, predictions, falsifiers and rivals are unchanged.
4. **Register skeleton** `research/hypotheses/register.md`: a HUM-3 summary of
   findings (three rows) and a HUM-3 evidence gap map (AC-5), and half a
   sentence in the cross-cutting introduction saying that the parts were
   assessed. `report/appendices/mechanism-hypotheses.md` is rebuilt from these
   files.
5. **Records:** the retrospective
   [pre-registration](issue-177-2026-12-17-hum3-preregistration.md) and the
   [strength-rating record](issue-177-2026-12-17-hum3-strength-rating.md).
6. **Uses.** All 13 row sources already list the register as a use. After
   the second review the card also names P-2026-11 (Singh et al.), which did
   not: its `current_use`, registry row and brief location list gain the
   register path. The register is a non-resetting `Current use` path
   (`governance/status-model.md`), so no state, date or `verification_id`
   changes. No report chapter changes.

## How rows were chosen

- **Sources considered.** Registered sources that were `Verified` on
  2026-12-17. No brief has a HUM-3 line in its *Hypothesis cards this source
  bears on* section, because the card is newer than the briefs (one brief,
  P-2024-07, says it does not bear on it). The rows are therefore this
  record's judgement from the briefs, checked by review. The starting list was
  the sources that the card's "adjacent observations" paragraph named when the
  card was written on 2026-12-12, plus the registered sources whose briefs
  report review load, review time, comprehension of one's own AI-assisted
  work, or a tool placed on the receiving side.
- **Considered and not entered.** P-2025-01 (METR, experienced developers) for
  the mechanism: its brief records no measure of checking time. The reviewer
  of part B reports, from a reading it calls unverified, that the original may
  give a time breakdown that includes time reviewing AI output, not scaled to
  volume per receiver; this is to be checked against the original in AC-4 or
  AC-6 and entered as `Cannot distinguish` after E6 if it fits. P-2025-10
  (DORA 2025), P-2026-24 and P-2026-25 for the premise: none has a measure per
  receiver. P-2025-03 (Xu et al.) is the exception that the first screen
  missed: it has receiving-side counts (reviews per core contributor, +6.5%
  with an interval that includes zero; repositories reviewed per core
  contributor, up). They count reviews, not content. The card now reports
  them beside the He et al. row; the row itself is left to AC-6. The screen was made by reading, not by an exhaustive script, so a
  bearing can have been missed; the bounded search of AC-4 and the Flow A
  intake of AC-6 come later and can add rows.
- **Named by the first review and not entered** (each would be `Cannot
  distinguish`, so no verdict depends on it; a new row needs a blind double
  rating, which is left to the matrix update of AC-6):
  - P-2023-03 (Kazemitabaar et al.) and P-2026-10 (Gardella et al.), for the
    mechanism, and P-2026-11 (Singh et al.), named by the second review:
    later unaided tests after learning with AI assistance, with no
    significant or an imprecise difference. They fit the same neighbouring
    measure as the three self-check rows that are entered (understanding
    after AI-assisted work, without a volume measure), so there is no reason
    of substance to keep them out; they were missed by the first screen. The
    card reports them beside the three adverse rows, and they are to be
    entered at the AC-6 matrix update after a blind double rating. Until
    then the matrix shows the adverse self-check studies and the prose shows
    the null and mixed ones, which is an asymmetry the reader should know.
  - P-2026-14, §5.3 and Figure 8 of the original (reported by the second
    reviewer of part B from an unverified reading): an exploratory regression
    of comprehension on final-code size among agent users. The brief does
    not record it. To do: read the original, record it in the brief at its
    next change, and if it stands decide direction and strength through E6.
    It could bear on the mechanism verdict.
  - P-2026-13 (Kaufman et al.), for the mechanism: it is a row for the remedy
    (AI-written explanation); for the mechanism it measures judging single
    assertions, with no volume.
  - P-2026-26 (Xia and Miller), for the mechanism: an exploratory association
    between a no-review rate and later burden; the authors say they do not
    measure the generation and review argument.
  - P-2025-03, P-2025-12, P-2026-09, P-2025-10 and P-2026-01, which are rows
    of the REV-1 mechanism matrix: none scales a review outcome to content per
    receiver.
  - P-2026-18 and P-2026-09, for the remedy: the nearest to "automated tests
    or checks before handoff" and to a changed review and validation
    workflow; neither measures a receiver's intake with a remedy against the
    unchanged workflow. Neither P-2026-19 (two specification templates against unchanged
    AI-assisted practice, outcome hidden-test failures, no receiver) nor
    P-2026-29 (an agent with and without a contract, no person reviewing)
    measures a receiver's intake.
  - D-2025-11 (GitHub), for the remedy: a vendor commentary on AI
    pre-review, entered as `Cannot distinguish` / `Weak` in the REV-1 and
    REV-2 matrices; it would be the same here.
  - The family label `bergh-novice-rct` (P-2026-15) says "rct" for a
    pseudo-randomised study. The label is shared with other matrices and is
    left unchanged here.
- **One source outside C1.** AC-3 says "already registered C1 sources". Twelve
  of the 13 were registered for C1; P-2026-17 (Broccia et al.) was registered
  in the C2 intake and is `Verified`. It is entered because it tests a tool on
  the receiving side.
- **No search for new sources.** AC-4 is a later step of #177.

## Directions

- **Premise.** P-2026-12 is `Supports`: it reports both components of volume
  per receiver at one handoff (pull requests per reviewer about 2.0 times, and
  median pull-request size from 35 to 61 lines). The pre-registration lists
  these as neighbours of the direct outcome, which is why certainty is `Very
  low` and the test type is a straw in the wind. P-2025-11 and P-2026-04 are
  `Cannot distinguish`: they report volume per author, with no count of
  receivers. P-2026-16 is `Cannot distinguish`: the receivers themselves
  report more volume, as a share of respondents and not as a measured amount.
  The rule used: a row is `Supports` only where the source gives a count on
  the receiving side. The reviewer of part A notes that the difference is
  thin, because how the reviewer pool was counted is not recorded; the card
  says so.
- **Mechanism.** All eight rows are `Cannot distinguish`. The code-review
  sources observe elapsed time and coverage, not scaled to content and without
  later understanding. The three randomised studies of understanding after
  AI-assisted work do not vary or measure volume, so HUM-1 predicts the same
  results. P-2025-02 (scoring faster than implementing) is the nearest
  contrary observation and measures something else; it is named in the card
  text so that it stays visible.
- **Remedy.** All six rows are `Cannot distinguish`. P-2026-08 and P-2026-17
  point against "AI tools for the receiving role" but are not entered as
  `Weakens`: Crupi et al. measure a tool's agreement with human comments on
  ordinary merged pull requests, with no receiver and no time, and Broccia et
  al. compare receivers with and without the tool on documents not produced
  by AI, with overlapping intervals and no later outcome. The list of
  neighbouring outcomes in the pre-registration record was written after the
  results were known. P-2026-08 is `Weakens` in REV-2, where agreement with
  human review is nearer to that card's outcome.

## Independence families

Labels already used in the register are kept: `cmu-vasilescu-group`
(P-2026-12), `faros-vendor-telemetry` (P-2025-11), `jellyfish-firm-telemetry`
(P-2026-04), `linux-foundation-survey` (P-2026-16), `metr-horizon` (P-2025-02),
`shen-tamkin-rct` (P-2026-05), `balepur-comprehension-rct` (P-2026-14),
`bergh-novice-rct` (P-2026-15), `kaufman-assertion-study` (P-2026-13),
`beko-case-study` (P-2024-03), `usi-review-comparison` (P-2026-08),
`broccia-inspection-experiment` (P-2026-17) and `tencent-alarm-triage`
(P-2026-07). The one matrix with a `Supports` row has one supporting family.

## Strength (E6) and caps (E3)

Every row was rated twice, blind, by `strength-rater` on claude-sonnet-5-5 and
claude-opus-5-5 ([record](issue-177-2026-12-17-hum3-strength-rating.md)). The
rating of record is the third run, made on 2026-12-17 after #208 gave every
brief a source strength checklist and the rubric its rules for unstated items:
17 of 18 pairs agree, all on `Weak`. One pair differs: P-2026-14 for the
mechanism (`Moderate` and `Weak`), on a reading of the second clause of
derivation rule 2, not on a concern mark. It is **not resolved**; the more
cautious value, `Weak`, is in the matrix until the independent review or the
maintainer chooses (E6). All 18 rows are `Weak`, as before. The difference
changes no verdict: a `Cannot distinguish` row does not enter the derivation.

Earlier runs (history). The first run's reports were lost before they were
filed; the second run, from the same briefs without checklists, had 16 of 18
pairs agreeing and two differences (P-2026-12 for the premise, P-2026-13 for
the remedy), which the first independent review resolved at `Weak`. Both of
those pairs are `Weak` from both raters in the third run. The record compares
the three runs.

The E3 cap applies to P-2026-04 (decided case) and, as a vendor study of its
own customers' data, to P-2025-11; both rows are `Weak` by derivation as well.

## Assessment lines

- **Premise:** direction `Supports`; start `Moderate`, because the one
  `Supports` row comes from a quasi-experimental panel (the supporting
  series itself is descriptive, which `indirectness` carries, and a `Very low`
  start would give the same level); downgrades `indirectness` (the
  per-reviewer ratio is a descriptive firm-level series of counts, content per
  reviewer is not computed as one measure, and it is one handoff in one firm)
  and `risk of bias` (the pre-registration is retrospective, adoption was not
  randomised, and the series is not attributed to AI use); certainty `Very
  low`; `triangulated: no`. No disconfirmation line is needed at `Provisional
  support` (E4).
- **Mechanism and remedy:** `Open`, `Not assessed`.
- **Pre-registration:** `retrospective`, dated 2026-12-17. `post hoc` names the lists of neighbouring measures and the expected test type, which were written after the results were known (first review, part C; second review, part A); `risk of bias` is already among the downgrades.

## AC-5: routing

The gap map routes each part. For all three the public evidence found so far
cannot separate the hypothesis from its rivals, and the route is primary data
or a new study; the map names the measure each would need. This is a routing
statement, not a decision to collect data: the maintainer's decision of
2026-11-30 (no pilot or data collection) stands.

## Checks

- `python3 tools/hypothesis_register.py build` and `check`: the register
  matches the cards.
- Repository validator, evidence-state check, repository intelligence, the
  Repository Gate and the test suite: results are in the PR body.
- E7: no brief quote or number changed, so `claim_check.py` was not re-run;
  the figures in the card text were copied from the briefs and checked against
  them by the author.

## Open items for the maintainer

1. **The two rating differences** are resolved at `Weak` by the independent
   reviewers; the maintainer can decide otherwise.
2. **Unstated conflict-of-interest items.** The P-2026-12 difference comes
   from the rubric's rule that an unstated item is a major concern, applied to
   a brief written before the strength checklist existed. Twelve of the 13
   briefs have no checklist. The briefs are not edited here.
3. **Rating stability.** Two runs of the same two rater models on the same
   materials gave different values for three of 18 pairs.
4. **Model diversity.** Author, raters and reviewer are Claude-family models.
   The check by a human or a model outside that family is not provided.
5. **Remaining #177 criteria:** AC-4 (bounded Flow E search), AC-6 (Flow A
   intake and matrix update), AC-7 (per-node lines in #147, #148, #149) and
   AC-8.

## First independent review, 2026-12-17

Three part reviews on claude-sonnet-5-5 in a clean worktree at `540cd22`, each
with the briefs of its part read in full:
[part A, code-review sources](issue-177-2026-12-17-hum3-matrices-review-part-a.md)
(`Confirmed`, seven non-material findings),
[part B, self-check sources](issue-177-2026-12-17-hum3-matrices-review-part-b.md)
(`Corrections required`) and
[part C, remedy sources](issue-177-2026-12-17-hum3-matrices-review-part-c.md)
(`Corrections required`). This is review round one for the change. No row,
strength or verdict changed.

Material findings and what was done:

- **Part B, F1.** Null and mixed results on later understanding (P-2023-03,
  P-2026-10) were not shown beside the three adverse self-check rows. The
  reviewer's fix (b) was taken: the card reports both, and this record lists
  them with the reason they are not rows. The sentence on Gardella et al.
  gives both the marginal relative result and the imprecise absolute one,
  from the brief.
- **Part C, F1.** The lists of neighbouring measures in the retrospective
  pre-registration were written with the results known, and the card used
  one as the reason for not entering two rows as `Weakens`. The record now
  says so under *Post hoc changes*, the premise matrix names it under
  `post hoc`, and the card gives the reviewer's substantive reason for
  `Cannot distinguish` instead.

Non-material findings: all applied (part A, 1 to 7; part B, F2 to F6; part C,
F2 to F4), with these differences from the proposed wording. Part A, 2: the
card says that the brief records no definition of the reviewer pool; the
reviewer's own ratio (3.1 / 2.09) is not put in the card, because it is the
reviewer's derivation. Part A, 4 and part C, F4: the sources are listed above
and not entered as rows. Part C, F5 (three paraphrased "verbatim" quotes in
the P-2024-03 brief) is outside this change and is left for that brief's next
change.

Both E6 differences were resolved by the reviewers at `Weak`: P-2026-12 for
the premise (part A) and P-2026-13 for the remedy (part C).

## Second independent review, 2026-12-17

Three part reviews on claude-sonnet-5-5, in sessions other than round one, in
a clean worktree at `ab8ba54`:
[part A](issue-177-2026-12-17-hum3-matrices-second-review-part-a.md)
(`Corrections required`),
[part B](issue-177-2026-12-17-hum3-matrices-second-review-part-b.md)
(`Corrections required`) and
[part C](issue-177-2026-12-17-hum3-matrices-second-review-part-c.md)
(`Confirmed`, four non-material findings). This is review round two. Two
rounds have returned `Corrections required`, so under the round limit of
`governance/independent-review.md` the maintainer decides how to proceed. No
row, strength or verdict is questioned by either round; both material
findings of round two concern text added by the round-one corrections.

Material findings and what was done (applied after the reviewed head
`ab8ba54`, so **not yet reviewed**):

- **Part A, F1.** P-2025-03 has receiving-side counts and was not considered
  for the premise, and the card said He et al. was "the one source". The
  reviewer's fix (a) was applied from the brief's figures; the source is
  listed above.
- **Part B, F1.** The sentence on P-2023-03 said the point estimates favoured
  the generator "immediately and after one week"; the immediate ones are
  mixed, and an adverse detail was left out. The bullet was replaced with the
  reviewer's text after each figure was checked against the three briefs.

Non-material findings: applied (part A, F2 to F5; part B, F2 option (b), F3,
F4, F5, F6; part C, 1 to 4), with these differences. Part C, 2: the words
"even exact ones" were not added, because the author did not check them.
Part A, F6 and part B, F7 are recorded above or left for the briefs' next
change: facts in the original of P-2026-12 that its brief does not record
(the share of AI-authored pull requests, lines changed per developer-month,
and commented reviews per reviewer) are for that brief's next Flow C.

Both reviewers of the E6 pairs in round two again chose `Weak`. The part A
reviewer does not rely on the missing funding statement; the card now words
that reason as a literal reading.

## Third independent review (delta), 2026-12-17

Ordered by the maintainer under the round limit (decision card in the project
thread, 2026-12-17: "Third review of the fixes"). Three delta reviews on
claude-sonnet-5-5, in sessions other than the earlier rounds, in a clean
worktree at `1d106bf`, each covering only the changes since `ab8ba54`:
[part A](issue-177-2026-12-17-hum3-matrices-third-review-part-a.md)
(`Confirmed`),
[part B](issue-177-2026-12-17-hum3-matrices-third-review-part-b.md)
(`Confirmed`) and
[part C](issue-177-2026-12-17-hum3-matrices-third-review-part-c.md)
(`Corrections required`, one material finding).

- **Part C, 1 (material).** The sentence "None of the five studies reviews
  output known to be produced with AI assistance" was the author's shortened
  version of the second reviewer's text; without the words "by a receiver
  using the tool" it is contradicted by He et al., who observe AI-labelled
  pull requests under review. The card now carries the third reviewer's exact
  replacement. Part C, 3: the P-2026-19 and P-2026-29 entry above was
  replaced with the reviewer's text. These two edits were made after
  `1d106bf` and are **not reviewed**.
- **Non-material findings of parts A and B, not applied**, so that no further
  unreviewed text is added; they are for the next change to the card:
  - Part A, F1: the Xu et al. counts are log counts per contributor-month with
    the contributor's own pull-request count controlled; the P-2025-03 brief
    does not record this.
  - Part A, F2: "The difference is small" should read "The difference between
    He et al. and the other three is small".
  - Part A, F3: the separator in the registry cell of P-2026-11.
  - Part A, carry-over: Faros's pull-request size is per pull request, not
    per author.
  - Part B, N1: "no difference" for two nonsignificant results of P-2026-14
    should read "no detected difference", with the figures.
  - Part B, N2: the unverified Figure 8 lead for P-2026-14 is in this record
    and not on the card.
  - Part B, N3: "22 novices" should read "22 novice or intermediate
    participants"; "later difference" is not established for P-2026-11's
    post-test; one favourable detail of P-2023-03 (fewer skipped tasks) is
    not mentioned.

## Re-rating after #208 (AC-4 of #208), 2026-12-17

After PR #209 (rule for unstated items; checklists for 16 briefs) and PR #210
(three product pages registered) merged, `main` (`51b85a7`) was merged into
this branch and the blind double rating was repeated from the new inputs; see
*Strength (E6) and caps (E3)* above and the
[rating record](issue-177-2026-12-17-hum3-strength-rating.md). No matrix row,
direction, strength or verdict changes.

Card text changed in the same commit:

- The two paragraphs that reported the earlier raters' differences (He et al.
  for the premise, Kaufman et al. for the remedy) now report the rating of
  record. The sentence that a missing funding statement counts, read
  literally, as an unstated item is removed: the rubric no longer says so.
- A new paragraph before the mechanism matrix reports the one open difference
  (Balepur et al.).
- Four non-material findings of the third review are applied with the
  reviewers' texts: part A, F2 ("The difference between He et al. and the
  other three is small"); part B, N1 ("no detected difference", with the
  figures 0.741 against 0.750 and 0.038, p = .712, checked against the
  P-2026-14 brief); part B, N3 ("22 novice or intermediate participants",
  checked against the P-2026-10 brief; "no clear difference on a later or
  post-test measure, or an imprecise one").
- Still not applied: part A, F1 and F3 and the carry-over on Faros's
  pull-request size; part B, N2 and the P-2023-03 detail of N3.

These changes are not reviewed. The earlier unreviewed sentence (third review,
part C, finding 1) is also still unreviewed.
