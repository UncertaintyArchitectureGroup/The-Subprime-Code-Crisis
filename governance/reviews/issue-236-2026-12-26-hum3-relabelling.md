# Issue #236 (AC-5): re-labelling of the three HUM-3 matrices, with both labellings and the agreement rate (2026-12-26)

Owning issue: [#236](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236). Rule: `governance/hypothesis-evaluation.md`, *Consistent and Not informative* (re-labelling an existing matrix) and *Coherence line*. Calling session: `claude-fable-5-2` (hypothesis-steward role), the author of the rows. This is the pilot the maintainer approved on 2026-12-26 ("First three, pilot on HUM-3"). No data were collected and no source original was read again: the labellers worked from the briefs and the pre-registration record.

## Outcome

- All three parts stay `Open`. No matrix has a `Supports` row.
- The two labellers gave the same direction to **47 of 49 rows (95.9%)**: premise 11 of 13 (84.6%, Cohen's kappa 0.698), mechanism 23 of 23, remedy 13 of 13 (kappa 1.000; undefined for the mechanism, where both used one label throughout).
- Rows whose result both labellers read as favouring the hypothesis: 23 of 23 agreed. Other rows (not favouring, mixed, no result, or read differently by the two): 24 of 26 agreed. Both disagreements are on such rows.
- Final labels: premise 4 `Consistent`, 1 `Weakens`, 8 `Not informative`; mechanism 23 `Not informative`; remedy 1 `Consistent`, 1 `Weakens`, 11 `Not informative`.
- Two rows left `Cannot distinguish` for a contrary label, which is a reassessment under E1 to E6: P-2026-32 (premise) and P-2026-13 (remedy), both `Weakens`. Each was rated for strength twice (E6): `Weak` from both raters, the value the rows already had. A single `Weak` contrary row does not grade a part, so each assessment line stays `direction: Open · certainty: Not assessed`.

## How it was run

- Labellers: the `strength-rater` role with the direction-labelling task, once on `claude-sonnet-5-6` (labeller A) and once on `claude-opus-5-6` (labeller B), each in its own clean detached worktree of `main` at `2720f2b`. Each labelled every row of one part per run: six runs. Neither saw the other's table.
- Each was told not to open the card, the register, the matrices, other review records, the memory file, the changelog or GitHub, to ignore direction statements in the briefs, and to say what it already knew.
- Scope given: the part's section of the [retrospective pre-registration record](issue-177-2026-12-17-hum3-preregistration.md) and its *Post hoc changes* section, the rivals with their IDs, and the exposure named in the record, with the instruction to apply the exposure test alike to every pair.
- Comparison: `python3 tools/rating_compare.py <A> <B> --direction`.

## Limits

1. **The labellers were not blind to earlier labels.** Both reported that the briefs themselves state earlier directions for this card: `Supports` for P-2026-12 (premise) and `Cannot distinguish` for the rows of P-2026-31 to P-2026-42, among others. Both said they did not use them. Neither reported knowing anything from the session's background; the two that quoted it said it held one word.
2. **Model independence is partial.** The rows were written by `claude-fable-5-2`. Labeller B reported that its model (`claude-opus-5-6`) is named as the author of several of the briefs it read (P-2026-12 as rewritten, and P-2026-35 to P-2026-42). All three models are Claude-family; this is not a model-diversity check.
3. **Labeller A did not read every brief in full for the mechanism part.** It filtered out the briefs' hypothesis-card, interpretation, audit and review sections to avoid seeing earlier labels, and said so.
4. **The briefs are not changed.** The briefs of P-2026-32 and P-2026-13 still say `Cannot distinguish` for this card, and that of P-2026-12 still says `Supports` for the premise.
5. Labeller B's premise table carried one stray line ("P-2025-03 (see row above)") with no label, which B asked to be deleted before comparison; it is left out below.

## Open questions for the maintainer

1. **Does the exposure test also remove results against the prediction?** The rule says a result against the prediction "is `Weakens` or `Contradicts` ... not `Not informative` merely because a rival could explain it", and also that the exposure test "is applied the same way to every row of a matrix, whatever its result". Both labellers let the exposure test decide. The effect:
   - Mechanism: P-2025-02 and P-2026-37 report a named neighbour moving against the prediction, and are `Not informative` (`no-exposure`). Both labellers named `Weakens` as the alternative.
   - Remedy: labeller B listed six rows that change if the remedy only has to be given to a receiver, whatever the input: P-2026-08 and P-2026-42 to `Weakens`; P-2024-03 to `Weakens` or `mixed-results`; P-2026-17 to `Weakens` or `null-imprecise`; P-2026-31 to `mixed-results`; P-2026-41 to `null-imprecise`. Labeller A named the same alternative for P-2026-17, P-2026-41, P-2024-03 and P-2026-42. B's note: "the strict reading removes more contrary than favourable evidence".
   - The matrices here follow the strict reading, which is what both labellers applied. The card says so in the mechanism and remedy lines.
2. **Which `Not informative` code when two fit?** The rule gives no order. The labellers differ on four mechanism rows (below). The matrix carries labeller B's codes, whose stated order is: no measure first, then no exposure.
3. **P-2026-32 (premise) and P-2026-35 (premise)**: the two direction disagreements, resolved for now by the tie-break rule.

## Premise (13 rows)

`rating_compare.py --direction`: rated by both 13; agreed 11 (84.6%); Cohen's kappa 0.698.

| Row | A | B | Stands | Why |
| --- | --- | --- | --- | --- |
| P-2026-32 | Not informative (`null-imprecise`) | Weakens | **Weakens** | A contrary label prevails over both others. A weighed the comparison against controls (no difference detected); B weighed the within-reviewer fall in turnaround, a before/after comparison of the kind the record names as a comparator. |
| P-2026-35 | Not informative (`mixed-results`) | Consistent (`neighbour, ALT-3, ALT-5`) | **Not informative** (`mixed-results`) | `Not informative` prevails over `Consistent`. A set the rise in time to review against flat monthly median size; B counted the time to review and treated flat size as not against. |

No row differs in reason where the direction agrees.

Result read as favouring the premise by both labellers: P-2026-12, P-2025-11, P-2026-04, P-2026-16, P-2025-03, P-2026-33, P-2026-38, P-2026-42 (8 rows, 8 agreed). Others: P-2026-31 and P-2026-35 (A: does not favour; B: favours), P-2026-32 and P-2026-34 (both: does not favour), P-2026-41 (both: no result) (5 rows, 3 agreed).

### Labeller A (`claude-sonnet-5-6`)

| Source ID | Hypothesis | Direction | Reason | Why |
|---|---|---|---|---|
| P-2026-12 | HUM-3 premise | Consistent | neighbour, ALT-3, ALT-5 | PRs per available reviewer about 2.0x (number of changes without size) and median PR size 35 to 61 lines (size without receivers) both rise, with AI use measured from tool logs; content per receiver is not computed, and lines per PR show no difference at 5% with month effects. ALT-3 applies because the company goal counted merged PRs and code may be longer for the same work; ALT-5 because the mandate, review bots and a 2026 rise shared by all developers fall in the same window. |
| P-2025-11 | HUM-3 premise | Consistent | neighbour, ALT-3, ALT-5 | Merged PRs +98% (team output), PR size +154% and review time +91% (all neighbours) rise between low- and high-adoption quarters, with AI adoption measured in vendor telemetry. ALT-3 applies because splitting, mix or counting could move these; ALT-5 because the within-team comparison has no concurrent control. |
| P-2026-04 | HUM-3 premise | Consistent | neighbour, ALT-3, ALT-5 | After firm agent adoption (measured from activation and agent signals, with take-up reported), PRs opened per worker +35.7% (output per author) and submission-to-merge time +56% (elapsed time) rise; lines per PR falls without significance, and there is no content per reviewer. ALT-3 applies because changed counting, work or review standards stay open; ALT-5 because adoption is not randomised and merge time drifts before it. |
| P-2026-16 | HUM-3 premise | Not informative | no-exposure | Maintainers self-report higher contribution volume (59% up, 4% down) and longer review (neighbours), in the predicted direction. No AI use upstream of the handoff is measured; the "AI-generated or low-quality" share is a respondent estimate. |
| P-2025-03 | HUM-3 premise | Not informative | no-exposure | Project PRs +4.3% and lines +17.7% rise, while core contributors' commits fall 19.3% (output neighbours). The exposure is Copilot availability by language, and individual use is not observed. |
| P-2026-31 | HUM-3 premise | Not informative | no-exposure | PRs reviewed per maintainer rise 10% (count neighbour) and human PR additions fall 14% (size neighbour). The AI measured is a reviewer tool on the receiving side; contributors' AI use upstream is not observed. |
| P-2026-32 | HUM-3 premise | Not informative | null-imprecise | Exposure is measured coarsely (the repository's first agent-authored PR). Against controls, no difference is detected in developers' PR size (+10.5 lines, p = 0.053) or review turnaround (-1.54 h, p = 0.090), with no intervals and no registered size; turnaround does fall within reviewers. Changes or content per receiver are not reported. |
| P-2026-33 | HUM-3 premise | Consistent | neighbour, ALT-3, ALT-5 | Lines per human-landed diff +105.9% (size), diffs per developer +51% (output per author) and a lower share reviewed within 24 h (elapsed time) all go the predicted way; the firm attributes over 80% of the growth to agentic AI, by an unstated method. ALT-3 applies because "significant lines" and agent-diff counting are undefined; ALT-5 because the series is year over year with no control. |
| P-2026-34 | HUM-3 premise | Not informative | mixed-results | Exposure is the first logged AI chat. PR openings rise from 5.1 to 6.3 per repository, while commits fall from 19.2 to 7.7 per repository-month and merged PRs from 4.1 to 3.9 (output neighbours); merge time shows no significant rise, and reviewers are not counted. |
| P-2026-35 | HUM-3 premise | Not informative | mixed-results | The reviewed PRs are agent-authored, so upstream AI use is observed. Time to review rises from 3.9 to 13.5 h across reviewers' early and late reviews (elapsed time, toward), while monthly median PR size is flat (size neighbour, not rising); changes per reviewer per period are not reported. |
| P-2026-38 | HUM-3 premise | Not informative | no-exposure | Task completeness rises with AI allowed (at most an output-per-author neighbour). The exposure is permission to use AI, with use not logged, and there is no handoff to another person. |
| P-2026-41 | HUM-3 premise | Not informative | no-exposure | The code under review is fixed by design and not AI-produced; AI is a review aid given to the receiver. Longer review comments and a non-significant rise in review time are not effects of upstream AI use on volume. |
| P-2026-42 | HUM-3 premise | Not informative | no-exposure | TimeInReview rises 5.5% when AI patches are shown (elapsed-time neighbour). The patches answer reviewers' own comments at the receiving step; AI use upstream in writing the changes is not measured. |

Hard pairs A named, with the alternative: P-2026-33 (`no-exposure`, because the attribution to agentic AI has no stated method); P-2026-32 (`mixed-results`, or `Weakens` if the within-reviewer fall is taken against the before/after comparator); P-2026-35 (`Consistent` with `neighbour, ALT-5` on latency alone); P-2026-04 (`mixed-results`, for the non-significant fall in lines per pull request); P-2025-03 (`mixed-results`, or language availability as measured exposure); P-2026-38 (`no-measure`, or `Consistent` if assigned access counts as measured use); P-2026-16 (`Consistent` if the self-estimated share counted as exposure); P-2026-42 (`Consistent` if patches shown to the reviewer counted as upstream AI use).

### Labeller B (`claude-opus-5-6`)

B's stated exposure test: does the source record AI use, or AI authorship, on the producing side of the handoff it measures. Passes: tool logs, team or firm adoption signals, agent-authored pull requests, committed chat logs, a firm's own attribution to AI. Fails: availability or permission without observed use, AI given only to the receiver, items that mix AI with something else.

| Source ID | Hypothesis | Direction | Reason | Why |
| --- | --- | --- | --- | --- |
| P-2026-12 | HUM-3 premise | Consistent | neighbour, ALT-3, ALT-5 | PRs per available reviewer rose about 2.0×, a neighbour (changes per receiver without their size). Median PR size rose from 35 to 61 lines and authored PRs per developer also rose, both neighbours. AI use is measured from tool logs. With month effects no size difference is detected at 5%, which is a null and not a contrary result. ALT-3: the target counted merged PRs, and longer code for the same work is possible. ALT-5: the mandate, review bots and an early-2026 rise shared by all developers coincide. |
| P-2025-11 | HUM-3 premise | Consistent | neighbour, ALT-3, ALT-5 | Merged PRs +98% (output per author), PR size +154% (size without receivers) and review time +91% are all neighbours, and all go up. AI adoption is measured per team by telemetry (lowest against highest adoption quarters). ALT-3: changed work or counting predicts the same. ALT-5: there is no concurrent control for time, tool or team changes. |
| P-2026-04 | HUM-3 premise | Consistent | neighbour, ALT-3, ALT-5 | After agent adoption, PRs opened per active engineer rose 35.7% and submission-to-merge time rose 1.99 days relative to not-yet-adopters. Both are neighbours (output per author, elapsed time) and go in the predicted direction. Adoption and take-up are measured at firm level. ALT-3: lines per PR did not rise (−18%, not significant), so splitting or a changed mix could explain the count. ALT-5: adoption timing is not random, and merge time drifts upward before adoption. |
| P-2026-16 | HUM-3 premise | Not informative | no-exposure | 59% of maintainers report higher contribution volume and 4% lower, a neighbour (self-reported volume) in the predicted direction. Upstream AI use is not measured at those handoffs: the only item on incoming work combines "low-quality and/or AI-generated" PRs, and the volume item is not tied to AI use. |
| P-2025-03 | HUM-3 premise | Not informative | no-exposure | Project PRs +4.3% and lines added +17.7% (total output), and reviews by core contributors +6.5% with an interval that includes zero (changes per receiver), are neighbours that point up. The exposure is Copilot language availability; individual use is unobserved. |
| P-2026-31 | HUM-3 premise | Not informative | no-exposure | PRs reviewed per maintainer rose about 10% (neighbour: changes per receiver), while human PRs got smaller (additions −14.1%) and bot PRs slightly larger (+3.8%). The exposure is an AI reviewer adopted by the receiver. Contributors' AI use is explicitly not observed, and agent bots account for 1.7% of PRs. |
| P-2026-32 | HUM-3 premise | Weakens | — | Elapsed review turnaround, a named neighbour, fell within reviewers from 20.43 to 16.75 hours (adjusted p < 0.001) after the repository's first agent-authored PR. That is against the predicted direction. Upstream AI use is measured at repository level by agent-authored PRs. Against controls the fall is −1.54 hours (adjusted p 0.090). Developers' own PR size, the other neighbour, shows no detected change (+10.5 lines against controls, adjusted p 0.053), so no significant favourable result offsets it. |
| P-2026-33 | HUM-3 premise | Consistent | neighbour, ALT-3, ALT-5 | Lines per human-landed diff +105.9% (size without receivers), diffs per developer +51% (output per author) and a falling share of diffs reviewed within 24 hours (elapsed time) are neighbours in the predicted direction. The firm measures agentic AI's share of the growth (over 80%), with its method unstated. ALT-3: "significant" lines and the counting of agent diffs are undefined. ALT-5: these are year-over-year figures without a control. |
| P-2026-34 | HUM-3 premise | Not informative | mixed-results | Exposure is measured by committed AI chat logs, dated from the first logged chat. The neighbours diverge. PRs opened per repository rose from 5.1 to 6.3 (p < 0.001; not reliable in the time-series models), towards the prediction. Output went the other way: commits per repository-month fell from 19.2 to 7.7 and merged PRs from 4.1 to 3.9 (both p < 0.001). PR merge time shows no significant increase. |
| P-2026-35 | HUM-3 premise | Consistent | neighbour, ALT-3, ALT-5 | Median time from opening to review rose from 3.9 to 13.5 hours between each reviewer's early and late reviews, a neighbour (elapsed review time) in the predicted direction with no test printed. Monthly median PR size was flat. Upstream AI is recorded because every PR in the cohort is agent-authored, and agent reviews per month grew many times. ALT-3: task type and review round are not controlled. ALT-5: agents changed during the window, and the cohort is self-selected repeat reviewers. |
| P-2026-38 | HUM-3 premise | Not informative | no-exposure | Task completeness rose 42.99 points with AI allowed, and programs were "usually larger" with no line count. At most this is a loose proxy for output per author. The exposure is permission to use AI, with use not logged, and there is no handoff for it to be upstream of. |
| P-2026-41 | HUM-3 premise | Not informative | no-exposure | The code to review was fixed by design and is not described as AI-produced; the AI is a ready-made review given to the receiver. Volume per receiver did not vary, and session review time showed no detected difference. |
| P-2026-42 | HUM-3 premise | Not informative | no-exposure | Time in review, a neighbour (elapsed review time), rose 5.5% (p = 0.029) with AI patches visible to reviewers and showed no detected difference with them collapsed (0.42%, p = 0.86). The treatment is AI patches answering the reviewer's own comments. Whether authors used AI upstream is not stated. |

Hard pairs B named: P-2026-32, hardest (`null-imprecise`); P-2026-35 (`no-exposure`, because the contrast is reviewer experience, not AI against no AI); P-2026-16 (`Consistent`); P-2026-34 (`Weakens`, if commits and merged pull requests are weighted above openings); P-2026-38 and P-2026-41 (`no-measure`); P-2026-31 (`mixed-results` if the exposure were accepted); P-2026-12 (`Supports`, rejected because the measure is a neighbour and both rivals predict the same series).

## Mechanism (23 rows)

`rating_compare.py --direction`: rated by both 23; agreed 23 (100.0%); Cohen's kappa undefined (both used one label throughout).

Reason differs on four rows (direction agreed, `Not informative`):

| Row | A | B | In the matrix |
| --- | --- | --- | --- |
| P-2026-39 | `other-part` | `no-exposure` | `no-exposure` |
| P-2026-41 | `other-part` | `no-exposure` | `no-exposure` |
| P-2026-42 | `other-part` | `no-exposure` | `no-exposure` |
| P-2026-40 | `other-part` | `no-measure` | `no-measure` |

Both labellers read the result as favouring the mechanism for the same 11 rows (P-2026-12, P-2026-04, P-2025-11, P-2026-16, P-2026-05, P-2026-14, P-2026-15, P-2026-33, P-2026-35, P-2026-38, P-2026-42): 11 agreed. Other rows: 12, 12 agreed. Both read P-2025-02 and P-2026-37 as against the prediction and P-2023-03 as not favouring it.

### Labeller A (`claude-sonnet-5-6`)

A's reading: no source measures the pre-registered exposure, so no row can be `Consistent`, and the same test blocks `Weakens` and `Contradicts`. "This is the choice most worth checking by the adjudicator."

| Source ID | Hypothesis | Direction | Reason | Why |
| --- | --- | --- | --- | --- |
| P-2026-12 | HUM-3 mechanism | Not informative | no-exposure | Neighbours (merge and review elapsed time, approval without comment, coverage) move in the predicted direction. Pull requests per available reviewer rose 2.0x, but checking time available to reviewers is not recorded. |
| P-2026-04 | HUM-3 mechanism | Not informative | no-exposure | Elapsed wait and post-comment merge time (neighbour) rose after agent adoption. Neither volume per reviewer nor their available time is measured. |
| P-2025-11 | HUM-3 mechanism | Not informative | no-exposure | Review time (neighbour, unit undefined) rose 91% on high-adoption teams. There is no volume per receiver and no available time. |
| P-2026-16 | HUM-3 mechanism | Not informative | no-exposure | Self-reported review burden (neighbour) rose for many maintainers of large projects. Volume is only reported by respondents, and available time is not measured. |
| P-2025-02 | HUM-3 mechanism | Not informative | no-exposure | Time to score a change was shorter than time to write it (neighbour), against the direction of the concern. Volume and available checking time are not measured. |
| P-2026-05 | HUM-3 mechanism | Not informative | no-exposure | Immediate quiz understanding after AI-assisted work (neighbour) was lower. No volume or checking time is measured or varied. |
| P-2026-14 | HUM-3 mechanism | Not informative | no-exposure | Comprehension after agent-assisted work (neighbour) was lower than with a restricted chatbot. Volume per receiver against available time is not measured. |
| P-2026-15 | HUM-3 mechanism | Not informative | no-exposure | Recall of one's own code after AI-assisted work (neighbour) was lower at 0 and 48 hours. The exposure is AI access, not volume against time. |
| P-2023-03 | HUM-3 mechanism | Not informative | no-exposure | Later unaided performance after AI-assisted practice (neighbour) showed no detected loss, with point estimates favouring the AI group. No volume or checking time is measured. |
| P-2026-10 | HUM-3 mechanism | Not informative | no-exposure | One-week retest (neighbour): the absolute score was not significantly different and the relative drop was marginal. There is no volume measure. |
| P-2026-11 | HUM-3 mechanism | Not informative | no-exposure | Learning post-test (neighbour) showed no detected difference across AI conditions. Volume against checking time is not measured. |
| P-2026-31 | HUM-3 mechanism | Not informative | no-exposure | Elapsed merge time and comment counts (neighbours) point both ways. Pull requests reviewed per maintainer are counted, but available checking time is not. |
| P-2026-32 | HUM-3 mechanism | Not informative | no-exposure | Review turnaround, comments and approval (neighbours) became faster and more permissive within developers, with no detected difference from controls. No volume per reviewer is reported. |
| P-2026-33 | HUM-3 mechanism | Not informative | no-exposure | The share of diffs reviewed within 24 hours (neighbour) fell as code per diff and diffs per author rose. Volume per reviewer and their available time are not measured. |
| P-2026-34 | HUM-3 mechanism | Not informative | no-exposure | Review comments per pull request and merge time (neighbours) showed no detected change. Reviewers and content per reviewer are not quantified. |
| P-2026-35 | HUM-3 mechanism | Not informative | no-exposure | Approval rose, comments fell and time to review lengthened (neighbours) in later reviews. Volume per reviewer against available time is not measured. |
| P-2026-36 | HUM-3 mechanism | Not informative | no-exposure | Gaze time was longer on code labelled as AI-generated, with no detected change in scan length (measure of active checking). Volume was fixed by design. |
| P-2026-37 | HUM-3 mechanism | Not informative | no-exposure | Elapsed merge and first-response times (neighbour) were shorter with GPT used in review, against the direction of the concern. Neither volume nor available time is measured. |
| P-2026-38 | HUM-3 mechanism | Not informative | no-exposure | Correct answers about one's own code (neighbour) were fewer with AI allowed. Lines of code showed no association, but that is not volume per receiver against checking time. |
| P-2026-39 | HUM-3 mechanism | Not informative | other-part | It compares two explanation aids on immediate understanding, which tests a remedy (part 3). Volume and available time are neither varied nor measured. |
| P-2026-41 | HUM-3 mechanism | Not informative | other-part | It tests a ready-made automated review as a reviewer aid (part 3), measuring detection and time with no detected difference. Volume was fixed. |
| P-2026-42 | HUM-3 mechanism | Not informative | other-part | It tests AI-generated fixes shown to reviewers (part 3 aid). Review page time rose when the fixes were visible, but volume against available time is not measured. |
| P-2026-40 | HUM-3 mechanism | Not informative | other-part | It compares sources of code comments on correct answers (part 3 remedy). No volume or checking time is measured. |

Alternatives A named: P-2025-02, P-2023-03, P-2026-37 (`Weakens`, if the exposure test limits only `Consistent`); P-2026-12 (`Consistent` with `neighbour, ALT-1, ALT-2, ALT-5, REV-1`, if a count per reviewer were accepted as the exposure); P-2026-31 (`mixed-results`); P-2026-39 to P-2026-42 (`no-exposure`); P-2026-33 (`other-part`); P-2023-03, P-2026-10, P-2026-11 (`null-imprecise`).

### Labeller B (`claude-opus-5-6`)

B's order: no measure of the outcome or a named neighbour gives `no-measure`; a measure without the pre-registered exposure gives `no-exposure`, whether the result is favourable, contrary or null; AI access, adoption date, pull-request counts, size and experience are not the exposure. "The rule text gives no order for cases where two codes fit. This order is my reading."

| Source ID | Hypothesis | Direction | Reason | Why |
| --- | --- | --- | --- | --- |
| P-2026-12 | HUM-3 mechanism | Not informative | no-exposure | Measures named neighbours: elapsed review lead (about +20%) and cycle time (+22%) for AI-labelled PRs, and short-horizon reverts (no increase). It also reports the share of PRs with human review (89% to 68%), which is close to the coverage response. Load is a ratio of PR growth to available reviewers (about 2.0x), a count that includes unreviewed PRs. It is not content per receiver against checking time, and no response is scaled to it. The waiting and coverage results go in the predicted direction. |
| P-2026-04 | HUM-3 mechanism | Not informative | no-exposure | Neighbour: elapsed submission-to-merge time (+1.99 days) and wait to first human comment (+1.67 days), both in the predicted direction. The exposure is the firm's agent adoption date; reviewer volume and checking time are not measured. |
| P-2025-11 | HUM-3 mechanism | Not informative | no-exposure | Neighbour: elapsed PR review time (+91%), in the predicted direction. Merged PRs and PR size are given per team or author, not per receiver, and no available checking time is recorded. |
| P-2026-16 | HUM-3 mechanism | Not informative | no-exposure | Neighbour: self-reported review burden (more review time in 46% to 64% of projects by size), mostly in the predicted direction; solo maintainers are mixed. Higher volume is only a survey opinion and is not measured per receiver against time. |
| P-2025-02 | HUM-3 mechanism | Not informative | no-exposure | Neighbour: time to score a change against time to write it. Scoring took about 3.5 to 8 minutes and was faster than doing the task for all five issues, which is against the prediction. Neither volume per scorer nor available checking time is varied or measured. |
| P-2026-05 | HUM-3 mechanism | Not informative | no-exposure | Neighbour: understanding after AI-assisted work, on an immediate quiz; lower with AI (d = 0.738, p = .010), in the predicted direction. The exposure is AI access, not volume against checking time. |
| P-2026-14 | HUM-3 mechanism | Not informative | no-exposure | Neighbour: understanding of one's own AI-assisted code; lower with the agent than with a restricted chatbot, in the predicted direction, with nulls on change questions and in the extension. More lines in the agent arm are described but not set against checking time. |
| P-2026-15 | HUM-3 mechanism | Not informative | no-exposure | Neighbour: understanding after AI-assisted work, as recall immediately (g = 0.71) and at 48 hours (g = 0.77); lower with ChatGPT, in the predicted direction. The exposure is ChatGPT against web search; volume and checking time are not measured. |
| P-2023-03 | HUM-3 mechanism | Not informative | no-exposure | Neighbour: performance without AI after AI-assisted practice, immediately and after one week. No difference was detected, and the point estimates lean towards the AI group. The exposure is access to a code generator, not volume against checking time. |
| P-2026-10 | HUM-3 mechanism | Not informative | no-exposure | Neighbour: understanding after AI-assisted work at a one-week retest. No clear difference was detected (B = -4.79, CI -16.86 to 7.46). The exposure is an AI partner against a human partner; volume per receiver is not measured. |
| P-2026-11 | HUM-3 mechanism | Not informative | no-exposure | Neighbour: understanding after AI-assisted work on a post-test. No difference was detected (p = 0.18, 35 of 97 missing). The exposure is the timing of AI hints, not volume against checking time. |
| P-2026-31 | HUM-3 mechanism | Not informative | no-exposure | Neighbour: elapsed time to merge with an AI reviewer; human PRs merge slightly sooner (HR 1.042) and bot PRs later (0.785), so the directions differ. The exposure is adoption of a receiver-side tool. PRs reviewed per maintainer is throughput, not volume against available time. |
| P-2026-32 | HUM-3 mechanism | Not informative | no-exposure | Neighbours: approval rate rises (0.333 to 0.441, predicted direction), but review turnaround is faster (20.43 to 16.75 hours, against it), and no difference was detected against controls. The exposure is the repository's first agent PR; volume per reviewer and checking time are not measured. |
| P-2026-33 | HUM-3 mechanism | Not informative | no-exposure | Neighbours: the share of diffs reviewed within 24 hours falls (about 85% to 68%, read off a figure), in the predicted direction; reverts are lower among selected low-risk diffs, the other way. Growth is reported per author and per diff, with no reviewer load or checking time. |
| P-2026-34 | HUM-3 mechanism | Not informative | no-exposure | Neighbours: PR merge time and merge share, with no significant change in either. The exposure is a repository's first logged chat; content per reviewer and checking time are not measured. |
| P-2026-35 | HUM-3 mechanism | Not informative | no-exposure | Neighbours: elapsed time from opening to review (median 3.9 to 13.5 hours) and approval rate (30.1% to 36.8%), both in the predicted direction; inline comments also fall. The exposure is each reviewer's accumulated review experience. PRs or lines received per period and available time are explicitly not measured. |
| P-2026-36 | HUM-3 mechanism | Not informative | no-exposure | Measures gaze time on fixed code segments, close to the outcome "active checking time per unit of content". It was higher with an AI label (0.33, CI 0.09 to 0.56), with no difference detected in scan length, so checking was not shallower. Volume was fixed by design; only the label varied. |
| P-2026-37 | HUM-3 mechanism | Not informative | no-exposure | Neighbour: elapsed merge and review time; shorter with GPT assistance (medians about 9 against 23 hours to merge, 1 against 3 hours to first response), against the prediction. The exposure is disclosed GPT use by either side; volume per reviewer and checking time are not measured. |
| P-2026-38 | HUM-3 mechanism | Not informative | no-exposure | Neighbour: immediate understanding of one's own code; lower when AI was allowed (OR 0.58, CI 0.38 to 0.91), in the predicted direction. The exposure is permission to use AI. Accepted content and checking time were not logged, and the lines-of-code term (no association) is not volume against time. |
| P-2026-39 | HUM-3 mechanism | Not informative | no-exposure | Neighbour: immediate understanding of AI-generated code (90.2% against 65.0% correct), plus gaze time on the code (no significant difference). Both arms used AI, and the contrast is between two explanation tools. Volume is neither varied nor reported. |
| P-2026-41 | HUM-3 mechanism | Not informative | no-exposure | Measures review time, lines commented on and injected issues found, close to the checking-time, coverage and detection outcomes. With the ChatGPT review, no difference was detected on any of the three. The exposure is a ready-made review; the amount of code was fixed by design. |
| P-2026-42 | HUM-3 mechanism | Not informative | no-exposure | Measures reviewers' page time per diff, close to active checking time (+6.7% when AI patches were visible), and elapsed time in review (+5.5%), both in the predicted direction; no difference was detected with patches collapsed. The treatment is the display of patches. The content added, load per reviewer and available time are not reported. |
| P-2026-40 | HUM-3 mechanism | Not informative | no-measure | Measures immediate correct answers about short existing code with different comment sources. The code is not stated to be AI-produced, so this is not the neighbour "understanding after AI-assisted work". No waiting, checking, coverage, later understanding or escaped defects are measured. Volume was also fixed. |

Alternatives B named: P-2025-02 and P-2026-37 (`Weakens`: "If the contrary rule is meant to override the exposure test, both become `Weakens`"); P-2026-36 (`Weakens`, weaker); P-2026-12 (`Consistent` with `neighbour, ALT-1, ALT-5, REV-1`); P-2026-42 (`Consistent` with `ALT-1, REV-1` and `neighbour`); P-2023-03, P-2026-10, P-2026-11, P-2026-34, P-2026-41 (`null-imprecise`); P-2026-31, P-2026-32, P-2026-33 (`mixed-results`); P-2026-40 (`no-exposure`); P-2026-39 (`other-part`).

## Remedy (13 rows)

`rating_compare.py --direction`: rated by both 13; agreed 13 (100.0%); Cohen's kappa 1.000. No reason differs.

Result read as favouring the remedy by both: P-2026-33, P-2026-37, P-2026-39, P-2026-40 (4 rows, 4 agreed). Others: 9 rows, 9 agreed (P-2026-07: A does not favour, B favours on alarm volume).

### Labeller A (`claude-sonnet-5-6`)

A's exposure test: the source must compare one listed remedy with its absence, for receivers of output the source shows to be AI-assisted.

| Source ID | Hypothesis | Direction | Reason | Why |
|---|---|---|---|---|
| P-2026-13 | HUM-3 remedy | Weakens | — | The exposure is present (generated comments against no comment, for people judging LLM-generated assertions) and the measure is the named neighbour, accuracy and time in a laboratory judgement task. Comments gave no detected overall accuracy gain and took longer (94.3 s with none, 105.3 to 114.5 s with comments, p = 0.022), which is against the predicted intake gain. |
| P-2026-12 | HUM-3 remedy | Not informative | no-exposure | Automated review spread from about 19% to about 84% of AI-era PRs, but receivers with and without it are never compared. The elapsed-time results concern AI-labelled authorship, not a remedy. |
| P-2024-03 | HUM-3 remedy | Not informative | no-exposure | An LLM review bot was compared before and after on closure time (a neighbour, up 5h52m to 8h20m) and comment resolution (a neighbour). The source does not say the reviewed code was AI-assisted, so the exposure is not shown. |
| P-2026-08 | HUM-3 remedy | Not informative | no-exposure | It measures agreement of an automated reviewer with human recommendations (a named neighbour; 10% exact, 23% with partial). No receiver was given the tool and the changes are not shown to be AI-assisted. |
| P-2026-17 | HUM-3 remedy | Not informative | no-exposure | ChatGPT was given to student inspectors and detection of seeded defects (a named neighbour) was about 8% lower with overlapping intervals, with no credible time difference. The requirements documents are not AI-assisted output. |
| P-2026-07 | HUM-3 remedy | Not informative | no-exposure | It measures alarm volume removed with recall (a named neighbour): 94 to 98% of false alarms removed by the better hybrid, recall 0.75 to 0.88. This is an offline run on alarms from code not shown to be AI-assisted, with no receiver workflow compared. |
| P-2026-31 | HUM-3 remedy | Not informative | no-exposure | Maintainers adopted an AI reviewer and time to merge (a neighbour) moved both ways (human PRs sooner, bot PRs later). Contributors' AI use is not observed, so these are not shown to be receivers of AI-assisted output. |
| P-2026-33 | HUM-3 remedy | Consistent | neighbour, ALT-6b | RADAR (automated checks and an LLM reviewer) handles diffs that include AI-generated ones and is compared with human review: median time to close and review wall time (closure-time neighbour) are lower. Deferred post-land review and unreported running cost mean displaced or uneconomic work (ALT-6b) fits the same result. |
| P-2026-37 | HUM-3 remedy | Not informative | no-exposure | Elapsed merge and response times (closure-time neighbour) were shorter where GPT use is recorded in the PR. Use by authors and receivers is pooled, no specified remedy is compared, and AI-written output arriving at review is not established. |
| P-2026-39 | HUM-3 remedy | Not informative | no-exposure | Quiz accuracy and speed (laboratory-task neighbour) were better with anchored explanations of Copilot code than with a chat explainer. Both arms had AI explanations, so explanation against the unchanged workflow without it is not isolated. |
| P-2026-41 | HUM-3 remedy | Not informative | no-exposure | A ready-made ChatGPT review was compared with unaided review on time and detection of injected issues (neighbours): no time saving or detection gain detected, more issues reported. The programs are not AI-assisted output. |
| P-2026-42 | HUM-3 remedy | Not informative | no-exposure | Randomised AI patches in the reviewer's view raised time on the review page (the intake-time part of the outcome, without understanding or detection), and no difference was detected when they were collapsed. The changes under review are not shown to be AI-assisted; the AI content is a patch answering the reviewer's own comment. |
| P-2026-40 | HUM-3 remedy | Not informative | no-exposure | Correct answers (laboratory-task neighbour) were higher with pipeline comments than with human or plain ChatGPT comments, with no time difference detected. The code is not shown to be AI-assisted and every arm had comments. |

Alternatives A named: P-2026-13 (`Consistent` or `mixed-results`, because the record predicts that with a prose summary verification moves onto the summary); P-2026-33 (`no-exposure`: two remedies bundled, differently selected diffs; selection is the strongest other explanation and is not a rival the record lists); P-2026-39 and P-2026-42 (`Weakens`); P-2026-17, P-2026-41, P-2024-03 (`Weakens`, or `mixed-results` for P-2026-41, if the AI-assisted-output condition were dropped); P-2026-31 (`mixed-results`).

### Labeller B (`claude-opus-5-6`)

B's exposure test: (a) a specified remedy is given to receivers of output that the source shows to be AI-assisted, and (b) it is contrasted with receivers working without it in that same workflow. If either fails the row is `no-exposure`, whatever its result; a confounded contrast still passes.

| Source ID | Hypothesis | Direction | Reason | Why |
| --- | --- | --- | --- | --- |
| P-2026-13 | HUM-3 remedy | Weakens | — | Measure: accuracy and time in a laboratory judgement task (named neighbour). Exposure measured: LLM-written comments on LLM-generated assertions, against the same assertions with no comment. Result against the prediction: no overall accuracy gain, and every comment condition took longer (105.3–114.5 s against 94.3 s; condition effect p = 0.022). |
| P-2026-12 | HUM-3 remedy | Not informative | no-exposure | Measures: elapsed review and cycle time (closure-time neighbour) and review coverage. AI use upstream is logged and automated review spread (about 19% to 84% of PRs), but receivers with and without it are never compared. The longer times belong to AI-labelled PRs, not to a remedy. |
| P-2024-03 | HUM-3 remedy | Not informative | no-exposure | Measures: comment resolution and closure time (both named neighbours). An AI reviewer is compared before and after adoption, but the source does not say whether the reviewed code was AI-assisted, so (a) fails. Results: 73.8% of comments resolved, but closure time rose from 5h52m to 8h20m, with one of three projects going the other way. |
| P-2026-08 | HUM-3 remedy | Not informative | no-exposure | Measure: agreement of an automated reviewer with human recommendations (named neighbour). The changes are ordinary merged PRs, not known to be AI-assisted, and no receiver was given the tool: it was run retrospectively. Result unfavourable: 10% exact and 23% exact-or-partial overlap. |
| P-2026-17 | HUM-3 remedy | Not informative | no-exposure | Measures: detection of seeded defects in a document, and task time (named neighbours). ChatGPT is given to inspectors and compared with no ChatGPT, but the requirements documents are not described as AI-assisted, so (a) fails. Result leans against: detection F1 about 8% lower with overlapping intervals, and no credible time difference. |
| P-2026-07 | HUM-3 remedy | Not informative | no-exposure | Measure: alarm volume removed with recall (named neighbour). LLM filters were run offline on 433 static-analysis alarms. The code is not described as AI-assisted, and no receiver worked with or without the filter. Result: the best technique removed 94–98% of false alarms, but recall was 0.75–0.88, below the firm's 90% threshold. |
| P-2026-31 | HUM-3 remedy | Not informative | no-exposure | Measures: time to merge (closure-time neighbour), plus PR and comment counts per maintainer. An AI reviewer for maintainers is compared with none, but contributors' AI use is explicitly not observed and agent bots account for 1.7% of PRs, so (a) fails. Results are mixed: human PRs merge sooner (hazard ratio 1.042) and bot PRs later (0.785). |
| P-2026-33 | HUM-3 remedy | Consistent | neighbour, ALT-6b | Measures: time to close and review wall time (closure-time neighbour), with revert and incident rates as safety proxies. Exposure measured: RADAR (automated checks plus an LLM reviewer), at a firm where AI-generated diffs are a large share, against human-reviewed diffs. Result favourable: wall time 35% lower, time to close lower (the printed "330%" cannot be read as a size), reverts one third of the non-RADAR rate. `neighbour`: elapsed time is not intake time with later understanding or detection. `ALT-6b`: shorter elapsed time is also expected if work is displaced to deferred post-land review or to uncounted costs. |
| P-2026-37 | HUM-3 remedy | Not informative | no-exposure | Measures: time to merge and phase times (closure-time neighbour). GPT use in the PR conversation is pooled over authors and reviewers, so a tool given to receivers is not isolated. The comparison PRs are not an AI-assisted workflow without the tool. Result favourable: median 9 against 23 hours, adjusted coefficient −0.4921. |
| P-2026-39 | HUM-3 remedy | Not informative | no-exposure | Measure: accuracy and answer time on a comprehension quiz (laboratory-task neighbour). Receivers work with Copilot-generated code, so (a) holds. The comparator is another AI explainer (chat) and there is no condition without one, so (b) fails: delivery format is tested, not the remedy. Result favourable: 90.2% against 65.0% correct. |
| P-2026-41 | HUM-3 remedy | Not informative | no-exposure | Measures: injected issues found and time (laboratory-task neighbour). A ready-made ChatGPT review is compared with manual review, but no program is described as AI-produced, so (a) fails. Result: no difference detected in injected issues (odds ratio 1.00, derived interval 0.50–1.98) or in time (mean 56 against 42 minutes, not significant). |
| P-2026-42 | HUM-3 remedy | Not informative | no-exposure | Measures: reviewer page time (near intake time) and time in review and to close (closure-time neighbour). AI patches answering the reviewer's own comments are randomised against no patches, but whether the reviewed diffs were AI-assisted is not stated, so (a) fails. The patches also add to what the reviewer reads. Result unfavourable when patches were visible (page time +6.7% in Table 4, 5.5% in the text); no difference detected when collapsed. |
| P-2026-40 | HUM-3 remedy | Not informative | no-exposure | Measure: correct answers and time on short code tasks (laboratory-task neighbour). The code is not described as AI-written, and every arm had comments (AI pipeline, human or plain ChatGPT), so both (a) and (b) fail. Result favourable on accuracy (84.7% against 71.4% with human comments, p < 0.001); no time difference detected. |

Alternatives B named: the six rows under the looser reading (open question 1); P-2026-33, hardest (`no-exposure`); P-2026-39 (`Consistent` with `neighbour, ALT-6b`); P-2026-13 (`Consistent`); P-2026-12 (`no-measure`). "Tool or model improvement over time" is not the only blocking reason for any row.

## Strength of the two rows that became `Weakens` (E6)

| Row | Rater A (`claude-sonnet-5-6`) | Rater B (`claude-opus-5-6`) | In the matrix |
| --- | --- | --- | --- |
| P-2026-32, HUM-3 premise | `Weak` | `Weak` | `Weak` (unchanged) |
| P-2026-13, HUM-3 remedy | `Weak` | `Weak` | `Weak` (unchanged) |

- P-2026-32: both derived rule 3: three major concerns (selection, confounding, measurement validity), indirect fit (elapsed turnaround is a named neighbour), a p-value without an interval; no E3 cap.
- P-2026-13: both derived rule 3: no major concern, but indirect fit (a laboratory judgement task is a named neighbour) and p-values without an interval or standard error, so the "would be `Strong` but indirect fit" clause is not met; no E3 cap. Rater B noted the rating would be `Moderate` if the original reports an interval that the brief does not record; the original was not opened.
- Neither rating was blind to direction: both raters saw `Cannot distinguish` for P-2026-32 in its brief; for P-2026-13 the brief states no direction for HUM-3. Neither saw a strength for these rows.

## What changed in the repository

- `research/hypotheses/HUM-3/matrix-premise.md`, `matrix-mechanism.md`, `matrix-remedy.md`: five columns, the labels above, a coherence line each; the mechanism and remedy matrices gain the retrospective `Pre-registration` line that the rule requires of a re-labelled matrix. Strengths and families are unchanged.
- `research/hypotheses/HUM-3/card.md`: opening summary, a new dated paragraph *Re-labelling under #236*, the three test-type lines, *Next*. `state.toml`: next action.
- `research/hypotheses/register.md`: a dated sentence and the HUM-3 gap-map counts; the rebuilt appendix.
- Carried over from the reviews of PR #238 (non-material points of review 2 and the Codex comment): the system-model check now reads every hypothesis ID in a support cell; a `Consistent` row cannot name a sub-hypothesis of its own ID; the wording check strips a blockquote mark; the override message and rule 8 say the same thing; the cannot-check list names semicolons, abbreviations and a misspelled part name. Tests added.
- Not done here: the occurrence part at code to review (the next step of AC-5), and the other 92 `Cannot distinguish` rows of the register, which wait for the maintainer's decision after this pilot.

Checks: recorded in the pull request.
