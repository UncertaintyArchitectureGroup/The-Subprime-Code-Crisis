# Issue #236, step 6: retrospective pre-registration for the two parts of COD-1 (2026-12-30)

**Approval.** The maintainer approved this text on 2026-12-31 (08:33 UTC) with the answer "А" to a request in the project thread that offered three ways to judge the narrowed part and said that each answer also approves the rest of the record. Option A is the text as it stands here: draft 4 of the [proposal](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236#issuecomment-8237415790), whose section 3 names the rows that another reading would treat differently. After the approval only this paragraph was changed, and the dated entry at the end was added; before the approval this paragraph said that the text was a draft. No row of COD-1 had been labelled under it by then.

Owning issue: [#236](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236), step 6. Rules: `governance/hypothesis-evaluation.md`, *Consistent and Not informative* and *Derived verdicts* (E5). Author: `claude-opus-5-6` (session of #236, `hypothesis-steward` role), which labels no row of COD-1.

**This record is retrospective.** The matrices of COD-1 carry `record: retrospective` since 2026-12-15 and have no record file. The author knew the results, the labels and the verdicts of all sources below. The fields restate the statement of the card (`research/hypotheses/COD-1/statement.md`) and the text of the Code node (`research/hypotheses/nodes/COD.md`: the method fields of 2026-11-30 and the narrowed part of 2026-12-12). What goes beyond those texts is listed under *What this record adds*.

## COD-1, part "correct accepted useful change"

- Written before assessing: retrospective: results already seen.
- Population and setting: teams adopting AI coding assistants or agents, in settings like the observed public-GitHub cohorts and firms.
- Exposure or intervention (defined independently of the outcome): the use or adoption of an AI coding assistant or agent.
- Comparator: the same or comparable developers, teams or repositories without that use or adoption, or with less of it.
- Outcome, unit and horizon; direct measure or neighbouring proxy: direct, growth in correct, accepted useful change relative to growth in candidate coding activity, per assigned task or per active worker-month. Neighbours: growth in a later-stage proxy (releases, resolved issues, merged PRs) relative to growth in candidate coding activity.
- Prediction: direction and meaningful size: the gain in candidate coding activity exceeds the gain in correct, accepted useful change, "in some task/tool contexts". The card states no size.
- Falsifier: "Proportional or larger end-to-end gains at comparable quality weaken attenuation in that setting." A proportional result counts against the claim in the setting in which it was observed.
- Competing explanations and what each predicts: ALT-3 (broader scope, useful exploration, finer counting or release batching explains some or all of the gap); ALT-5 (who adopts, what work they choose or another change at the same time explains the gap); ALT-1 (useful delivery keeps pace with activity). ALT-2 is no rival of a gap: its card accepts an early mismatch as real and predicts that it shrinks, and COD-1 does not claim that the gap lasts. The node names ALT-2 beside ALT-1 where it says in which settings no gap is expected.
- Expected strongest test type: straw in the wind. A comparison of candidate activity with an independently assessed measure of correct and accepted change in two independent settings would test the claim directly.
- Registered sources already known (IDs): P-2023-01, P-2023-03, P-2025-01, P-2025-03, P-2025-10, P-2025-11, P-2025-12, P-2025-13, P-2025-14, P-2026-01, P-2026-02, P-2026-03, P-2026-04, P-2026-05, P-2026-10, P-2026-12, P-2026-14, P-2026-15; and P-2024-07, which has a judgment for COD-1 in its brief and no row in the matrix.

## COD-1, part "activity versus delivery output"

The maintainer narrowed COD-1 to this part on 2026-12-12, after the results were known.

- Written before assessing: retrospective: results already seen.
- Population and setting: the observed settings, after the adoption of an AI coding assistant or agent.
- Exposure or intervention (defined independently of the outcome): the adoption of an AI coding assistant or agent.
- Comparator: as in the first part.
- Outcome, unit and horizon; direct measure or neighbouring proxy: direct, growth in measured later-stage delivery output (repository releases, resolved tracked issues) relative to growth in measured coding activity (commits, PRs opened). No neighbour is named.
- Prediction: direction and meaningful size: coding activity grows more than later-stage delivery output. The card states no size.
- Falsifier: release or completion output that grows in step with activity in comparable settings, or a pre-trend or selection test that removes the gap.
- Competing explanations and what each predicts: ALT-3 and ALT-5, as in the first part. The card makes no claim about the cause of the gap. It calls ALT-3 an open explanation of it, and says that selection into adoption and calendar effects (ALT-5) remain.
- Expected strongest test type: hoop.
- Registered sources already known (IDs): P-2025-10, P-2025-11, P-2026-01, P-2026-04, P-2026-12.

## The elements of the exposure

Entry of 2026-12-30, `post hoc`: the results and the labels of all sources were known.

For both parts there is one element:

1. the use or adoption of an AI coding assistant or agent.

*How it is read.* Use that an experiment assigns or allows counts, because it is the treatment that the source compares; how much of it took place is a matter of strength. No word of the exposure field is left out.

## How the outcome is read

1. **Two sides in one source.** The outcome and its neighbours are a difference between two growths, over the same change of condition and in the same source. A source that reports one side only does not measure them, whatever that side shows (`no-measure`).
2. **Which side a count is on.** Lines, commits and PRs opened, submitted or authored are candidate coding activity. Merged PRs are on the later side in the first part, as its field says, and on neither side in the second. A count of pull requests produced that the brief does not call merged is read as PRs opened. A count of pull requests touched, reviewed or waiting, and a size per pull request, are on neither side.
3. **What a detection is.** A test or an interval for the difference between the two growths decides. Intervals for each growth alone are no test of the difference. Where the source gives neither, the point estimates give the direction, for either sign, as the rules say. Where the source tests the growth in activity and does not detect a rise, there is no gain to compare with, and the pair gives no direction.
4. **Which growths are compared, and what "proportional" means.** A growth is taken relative to the source's own baseline (per cent or log points), never as a raw count, and as the source or its brief reports it; it is not formed from another growth and a share. Each later measure is compared with PRs opened, submitted or authored where the source reports them, otherwise with commits, otherwise with lines; the comparison is made for each tool, time point and sample that the source reports. The later growth is proportional where its point estimate is at least nine tenths of that growth in activity. Such a result is against the hypothesis, whether or not the source tests the difference and also where it calls the difference negligible. Where the source gives no baseline for one of the two measures, no baseline is borrowed from another sample, and the pair gives no direction.
5. **Comparable quality.** A proportional result on a named later measure is against the hypothesis also where the source does not show that quality stayed comparable, or that the measure is the end of the process. What the source records on quality, on a changed standard of review and on the size of changes is reported in the text beside the row.

All five are named with the results known. The value in 4 and the fifth reading can only make the reading of a result less favourable to the hypothesis. Three sentences can also set aside a result against it: the last ones of 1, 3 and 4. The last one of 4 does so today for one pair, merged PRs against PRs opened after the adoption of AI assistants in P-2026-04, whose brief gives no baseline of merged PRs. If PRs were merged at the same share as in the sample of AI agents (86%), the merged PRs would have grown nearly in step (about 0.94); the agents' baseline count itself would give about 0.68. Reading 2 also sets one aside: in the narrowed part merged PRs are on neither side, as the card has it, so the proportional result of P-2026-12 does not count there.

## What this record adds

Everything here is written with the results known, so each item is `post hoc`.

1. The comparator, which the card leaves to "tasks with similar capability/risk under specified tool versions".
2. The five readings of the outcome. The card has the second one for the narrowed part only. The fifth goes beyond the card, whose falsifier asks for "comparable quality" and "end-to-end".
3. The falsifier and the expected test type of the narrowed part, from the summary of findings in `research/hypotheses/register.md`.
4. The predictions of ALT-1, ALT-3 and ALT-5, shortened from their cards, and the sentence that ALT-2 is no rival of a gap.

## Entry of 2026-12-31, `post hoc`: a fact about P-2026-04

Written by the calling session after the approval and after the rows had been labelled. It changes no field, no element of the exposure and no reading.

The last paragraph of *How the outcome is read* says that the brief of P-2026-04 gives no baseline of merged pull requests after the adoption of AI assistants, so that the last sentence of reading 4 sets that pair aside. This was true of the brief and not of the paper. App. Figure A13A (p. 81) prints the baseline, 3.00, and §4.3 (p. 31) makes the comparison: merged pull requests +19.4% against opened ones +20.9% at month 12. The brief has both since 2026-12-31, with the values for month 16 (+24.0% against +25.3%) and the pooled ones (+14.0% against +14.5%).

So reading 4 sets nothing aside for this pair. Each of these ratios is above nine tenths (0.93, 0.95 and 0.97), and by reading 4 the result is against the hypothesis in the first part. The two estimates in that paragraph, about 0.94 and about 0.68, were formed without the printed baseline and are replaced by these values. A labeller had asked for the baseline; the [labelling record](issue-236-2026-12-31-cod1-labelling.md) says what was done.
