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
6. **Uses.** All 13 sources already list the register as a use, so no
   `current_use`, registry row or brief changes. No report chapter changes.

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
  receiver. The screen was made by reading, not by an exhaustive script, so a
  bearing can have been missed; the bounded search of AC-4 and the Flow A
  intake of AC-6 come later and can add rows.
- **Named by the first review and not entered** (each would be `Cannot
  distinguish`, so no verdict depends on it; a new row needs a blind double
  rating, which is left to the matrix update of AC-6):
  - P-2023-03 (Kazemitabaar et al.) and P-2026-10 (Gardella et al.), for the
    mechanism: later unaided tests after learning with AI assistance, with no
    significant or an imprecise difference. They do not vary or measure
    volume per receiver. Because they are the null and mixed counterpart of
    the three adverse self-check rows, the card text now reports them beside
    those rows.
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
    unchanged workflow.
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
  point against "AI tools for the receiving role" on outcomes that the
  pre-registration lists as neighbours (agreement with human comments,
  detection of seeded smells), so they are not entered as `Weakens`; the card
  says so. P-2026-08 is `Weakens` in REV-2, where agreement with human review
  is nearer to that card's outcome.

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
claude-opus-5-5 ([record](issue-177-2026-12-17-hum3-strength-rating.md)): 16
of 18 pairs agree, all on `Weak`. Two pairs differed: P-2026-12 for the
premise (`Moderate` and `Weak`) and P-2026-13 for the remedy (`Weak` and
`Moderate`). The independent reviewers of parts A and C resolved both at
`Weak` on 2026-12-17, so all 18 rows are `Weak`. Neither difference changes a verdict: under E1 a `Supports`
row gives `Provisional support` at any strength, and a `Cannot distinguish`
row does not enter the derivation.

The rating was run twice because the first run's reports were lost before
they were filed; the record explains this and gives the first run's values as
the author noted them. The two runs differ on three pairs. The matrices use
the second run, whose reports are filed, with the cautious value.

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
- **Pre-registration:** `retrospective`, dated 2026-12-17. `post hoc` names the lists of neighbouring measures, which were written after the results were known (first review, part C); `risk of bias` is already among the downgrades.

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
