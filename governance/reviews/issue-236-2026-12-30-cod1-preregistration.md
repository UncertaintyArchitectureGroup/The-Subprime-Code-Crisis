# Issue #236, step 6: retrospective pre-registration for the two parts of COD-1 (2026-12-30)

**State: a draft and not an approval. No row of COD-1 is labelled under it before the maintainer approves the elements of the exposure and the readings below.**

Owning issue: [#236](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236), step 6. Rules: `governance/hypothesis-evaluation.md`, *Consistent and Not informative* and *Derived verdicts* (E5). Author: `claude-opus-5-6` (session of #236, `hypothesis-steward` role), which labels no row of COD-1.

**This record is retrospective.** The matrices of COD-1 carry `record: retrospective` since 2026-12-15 and have no record file. The author knew the results, the labels and the verdicts of all sources below. The fields restate the statement of the card (`research/hypotheses/COD-1/statement.md`) and the text of the Code node (`research/hypotheses/nodes/COD.md`: the method fields of 2026-11-30 and the narrowed part of 2026-12-12). What goes beyond those texts is listed under *What this record adds*.

## COD-1, part "correct accepted useful change"

- Written before assessing: retrospective: results already seen.
- Population and setting: teams adopting AI coding assistants or agents, in settings like the observed public-GitHub cohorts and firms.
- Exposure or intervention (defined independently of the outcome): the use or adoption of an AI coding assistant or agent.
- Comparator: the same or comparable developers, teams or repositories without that use or adoption, or with less of it.
- Outcome, unit and horizon; direct measure or neighbouring proxy: direct, growth in correct, accepted useful change relative to growth in candidate coding activity, per assigned task or per active worker-month. Neighbours: growth in a later-stage proxy (releases, resolved issues, merged PRs) relative to growth in candidate coding activity.
- Prediction: direction and meaningful size: the gain in candidate coding activity exceeds the gain in correct, accepted useful change. The card states no size.
- Falsifier: proportional or larger end-to-end gains at comparable quality.
- Competing explanations and what each predicts: ALT-3 (broader scope, useful exploration, finer counting or release batching explains some or all of the gap); ALT-5 (who adopts, what work they choose or another change at the same time explains the gap); ALT-1 and ALT-2 (merged or released counts keep pace with activity).
- Expected strongest test type: straw in the wind. A comparison of candidate activity with an independently assessed measure of correct and accepted change in two independent settings would test the claim directly.
- Registered sources already known (IDs): P-2023-01, P-2023-03, P-2025-01, P-2025-03, P-2025-10, P-2025-11, P-2025-12, P-2025-13, P-2025-14, P-2026-01, P-2026-02, P-2026-03, P-2026-04, P-2026-05, P-2026-10, P-2026-12, P-2026-14, P-2026-15.

## COD-1, part "activity versus delivery output"

The maintainer narrowed COD-1 to this part on 2026-12-12, after the results were known.

- Written before assessing: retrospective: results already seen.
- Population and setting: the observed settings, after the adoption of an AI coding assistant or agent.
- Exposure or intervention (defined independently of the outcome): the adoption of an AI coding assistant or agent.
- Comparator: as in the first part.
- Outcome, unit and horizon; direct measure or neighbouring proxy: direct, growth in measured later-stage delivery output (repository releases, resolved tracked issues) relative to growth in measured coding activity (commits, PRs opened). No neighbour is named.
- Prediction: direction and meaningful size: coding activity grows more than later-stage delivery output. The card states no size.
- Falsifier: release or completion output that grows in step with activity in comparable settings, or a pre-trend or selection test that removes the gap.
- Competing explanations and what each predicts: ALT-3 and ALT-5, as in the first part. The card makes no claim about the cause of the gap and calls ALT-3 an open explanation of it.
- Expected strongest test type: hoop.
- Registered sources already known (IDs): P-2025-10, P-2025-11, P-2026-01, P-2026-04, P-2026-12.

## The elements of the exposure

For both parts there is one element:

1. the use or adoption of an AI coding assistant or agent.

*How it is read.* Use that an experiment assigns or allows counts, because it is the treatment that the source compares; how much of it took place is a matter of strength. No word of the exposure field is left out.

## How the outcome is read

1. **Two sides in one source.** The outcome and its neighbours are a difference between two growths, over the same change of condition and in the same source. A source that reports one side only does not measure them, whatever that side shows (`no-measure`).
2. **Which side a count is on.** Lines, commits and PRs opened are candidate coding activity. Merged PRs are on the later side in the first part, as its field says, and on neither side in the second.
3. **What a detection is.** A test or an interval for the difference between the two growths decides. Intervals for each growth alone are no test of the difference. Where the source gives neither, the point estimates give the direction, for either sign, as the rules say.
4. **What "proportional" means.** The later growth is proportional where it is at least nine tenths of the growth in activity, on the scale on which the source reports both. Such a result is against the hypothesis, also where the source calls the difference negligible. This value is named with the results known; it can only make a reading less favourable.

## What this record adds

Everything here is written with the results known, so each item is `post hoc`.

1. The comparator, which the card leaves to "tasks with similar capability/risk under specified tool versions".
2. The four readings of the outcome. The card has the second one for the narrowed part only.
3. The falsifier and the expected test type of the narrowed part, from the summary of findings in `research/hypotheses/register.md`.
4. The predictions of ALT-3 and ALT-5, shortened from their cards.
