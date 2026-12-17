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
  the mechanism: its brief records no measure of checking time against
  volume. P-2025-10 (DORA 2025), P-2026-24 and P-2026-25 for the premise: none
  has a measure per receiver. The screen was made by reading, not by an
  exhaustive script, so a bearing can have been missed; the bounded search of
  AC-4 and the Flow A intake of AC-6 come later and can add rows.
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
  low` and the test type is a straw in the wind. P-2025-11, P-2026-04 and
  P-2026-16 are `Cannot distinguish`: they report volume per author or
  self-reported volume, with no count of receivers.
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
of 18 pairs agree, all on `Weak`. Two pairs differ and are unresolved:
P-2026-12 for the premise (`Moderate` and `Weak`) and P-2026-13 for the remedy
(`Weak` and `Moderate`). Both rows carry the more cautious value, so all 18
rows are `Weak`. Neither difference changes a verdict: under E1 a `Supports`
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
  `Supports` row is a quasi-experimental panel; downgrades `indirectness` (the
  per-reviewer ratio is a descriptive firm-level series of counts, content per
  reviewer is not computed as one measure, and it is one handoff in one firm)
  and `risk of bias` (the pre-registration is retrospective, adoption was not
  randomised, and the series is not attributed to AI use); certainty `Very
  low`; `triangulated: no`. No disconfirmation line is needed at `Provisional
  support` (E4).
- **Mechanism and remedy:** `Open`, `Not assessed`.
- **Pre-registration:** `retrospective`, dated 2026-12-17, `post hoc: none`.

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

1. **Two unresolved rating differences** (above). The independent reviewer or
   the maintainer chooses; the cautious value applies until then.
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
