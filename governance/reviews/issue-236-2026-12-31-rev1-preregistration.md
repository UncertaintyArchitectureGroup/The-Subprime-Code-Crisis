# Issue #236, step 6: retrospective pre-registration for the two parts of REV-1 (2026-12-31)

**Approval.** The maintainer approved this record on 2026-12-31 (20:08 UTC). They were asked whether a study must rule out the other causes of a longer wait, and answered "Так" ("Yes"). The [decision record](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236#issuecomment-8264320803) has the question, the answer word for word and how it is read. The text is that of the [draft](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236#issuecomment-8264139881), with these changes: this paragraph is added, the title and the link to the issue are adapted, and two sections stay in the draft only, *What the readings do to the rows known today*, which has the labels that the author expects, and *What is asked*. A labeller must not read them. No row of REV-1 had been labelled under this record when it was filed. The red team's two reports are in [`issue-236-2026-12-31-rev1-red-team.md`](issue-236-2026-12-31-rev1-red-team.md).

Owning issue: [#236](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236), step 6. Rules: `governance/hypothesis-evaluation.md`, *Consistent and Not informative* and *Derived verdicts* (E5). Author: `claude-opus-5-6` (session of #236, `hypothesis-steward` role), which labels no row of REV-1. A red team on `claude-sonnet-5-6` read two earlier drafts of this record. The corrections that it required on the second reading are made here, and it has not read the text again since; its two reports will be filed with this record.

**This record is retrospective.** The matrix of the first part carries `record: retrospective` since 2026-12-15 and has no record file; the matrix of the second part has no record. The author knew the results, the labels and the verdicts of all sources below. The fields restate the statement of the card (`research/hypotheses/REV-1/statement.md`), the text of the Review node (`research/hypotheses/nodes/REV.md`: the method fields of 2026-11-30 and the narrowed part of 2026-12-12) and the summary tables of `research/hypotheses/register.md`. What goes beyond those texts is listed under *What this record adds*.

## REV-1, part "review-process component"

The maintainer narrowed this part on 2026-12-12, after the results were known: "with AI or agent adoption, per-PR elapsed time from submission to merge is longer, relative to not-yet-adopters (Chen–Stratton) or other PRs (He et al.)."

- Written before assessing: retrospective: results already seen.
- Population and setting: "settings where AI or agent adoption increases admitted change, like the observed firms and enterprise."
- Exposure or intervention (defined independently of the outcome): the use or adoption of an AI coding assistant or agent in producing the changes that are reviewed.
- Comparator: teams, repositories or firms that have not (yet) adopted; the same ones before adoption or with less of it; or other pull requests.
- Outcome, unit and horizon; direct measure or neighbouring proxy: direct, "elapsed time from PR submission to merge, and the wait for a first reviewer comment, in days per PR". Neighbours: (N1) another elapsed or reported time of review, among them a time from the first review to the merge and a "turnaround" or "review time" whose start and end the source does not define; (N2) the number of changes that wait for review, or the share that is reviewed within a stated time.
- Prediction: direction and meaningful size: the time is longer. The card states no size; reading 5 names one.
- Falsifier: "comparable settings in which AI or agent adoption leaves review elapsed time unchanged, or [...] evidence that the patterns come from selection or pre-existing trends (ALT-5)."
- Competing explanations and what each predicts: ALT-5 (who adopts, which changes are made with the tool, a trend that began earlier or another change at the same time explains the longer time); ALT-3 (the changes are of another kind, or are counted or batched differently, and this explains it); ALT-1 (headroom or a substitute absorbs the changes, and the time does not grow). ALT-2 is no rival of a longer time: it accepts an early rise as real and predicts that it shrinks.
- Expected strongest test type: hoop.
- Registered sources already known (IDs): P-2026-04, P-2026-12, P-2025-11, P-2026-16, P-2024-03 and P-2025-03, which have a row; and P-2026-32, P-2026-33, P-2026-34, P-2026-35, P-2026-37 and P-2026-42, which report such a time or share for changes made with AI, or in repositories after agents arrived, and have no row. P-2024-02 (DORA 2024) names a rise of 3.1% in the speed of code review with more AI adoption, which is against this part; its brief is not finished, so it can have no row yet. P-2026-31 studies a tool that reviews and gets no row.

## REV-1, part "demand/capacity mechanism and quality/ownership consequences"

- Written before assessing: retrospective: results already seen.
- Population and setting: as above, "where admitted demand exceeds competent review capacity".
- Exposure or intervention (defined independently of the outcome): "increased admitted review demand without sufficient adaptation".
- Comparator: the same or comparable teams with less admitted review demand for the capacity they have, or before the rise.
- Outcome, unit and horizon; direct measure or neighbouring proxy: direct, (a) waiting or rework; (b) how well review serves its quality function: defects found, or defects let through; (c) how well it serves its ownership function: whether the team can explain, change and recover the code. Neighbours: (N1) the share or the depth of human review (less of it is for the hypothesis); (N2) reverts and later fixes as a stand-in for defects let through (more of them is for it); (N3) active review effort for each change (more of it is for it, as the "added burden" of the falsifier). Counts of comments and of rounds measure neither N1 nor N3. A time of review of any definition, and the number and the share that N2 of the first part names, are measures of waiting.
- Prediction: direction and meaningful size: more waiting or rework, or a weaker quality or ownership function. The card states no size; reading 5 names one for waiting.
- Falsifier: "Stable waits, quality and demonstrated ownership without meaningful added burden under higher comparable demand weaken the claim."
- Competing explanations and what each predicts: ALT-1 (headroom, better generated output or a substitute absorbs the demand, and nothing gets worse); ALT-3 (smaller changes, batching or another mix explains the waiting); ALT-5 (selection, "unrelated dependencies" or another change at the same time explains it). ALT-2 as above.
- Expected strongest test type: none available.
- Registered sources already known (IDs): P-2026-04, P-2026-12, P-2025-02, P-2026-13, P-2026-01, P-2025-11, P-2026-16, P-2025-03, P-2025-12, P-2025-10, P-2026-09, P-2026-05, P-2026-15, P-2026-14 and D-2025-11, which have a row; and P-2026-33 and P-2026-34, which report a rise of the changes admitted and a wait, and have no row. P-2026-31 gets none: what rose there is the number of pull requests that a maintainer reviews, which by element 1 is work done and not demand, and its times to merge compare pull requests that a tool reviewed with others.

## The elements of the exposure

Entry `post hoc`: the results and the labels of all sources were known.

*First part.* One element: the use or adoption of an AI coding assistant or agent in producing the changes that are reviewed. Code that a coding assistant or agent writes for the change, the fix that a review comment asks for included, is part of producing it. What a tool that reviews posts on a change, the edits it suggests included, is not, whether or not the author applies them. Adoption counts where the source shows it for the developer, the team, the repository or the firm; that the single change was made with the tool need not be shown. A tool that reviews a change, comments on it for the reviewer or decides about it is not this exposure: it belongs to REV-2 or TST-2.

*Second part.* All three are needed:

1. admitted review demand: the source measures how much is admitted to review (the number of changes, their size, or both), and it is higher in one condition than in the other. A count of changes reviewed or merged is work done; it measures demand only where the source shows that everything admitted was reviewed or merged;
2. the capacity to review it: the source measures, over the same change of condition and by something other than the queue, the people who review or the time they have. Time recorded in calendars or estimated from a model as spent on review is work done and not the time that reviewers have. Automated checks are not counted here or in element 3; whether checks did the rest is a question for ALT-1;
3. demand is higher for the capacity there is: the source's measures of 1 and 2 show more demand for each unit of capacity in one condition than in the other.

*Words left out.* "Sufficient": element 3 takes its place with a comparison of demand and capacity; whether the adaptation was enough beyond that is read from the outcomes. "Independently estimated service requirements" and "specified policies": how well a source describes them is a matter of strength.

*A count for each developer.* A count for each developer is a measure of demand. It is a measure of capacity only where the source gives the number of people who review or the time they have.

## How the outcome is read

1. **Assistants and agents.** They are variants of one exposure. The result for each is a result of its own, and so is each other contrast that the source reports.
2. **Each function alone.** In the second part each of (a), (b) and (c) is a result of its own, in both directions. This goes beyond the falsifier, which asks for stable waits, quality and ownership together: a result against one of the three counts against the hypothesis.
3. **Direct and neighbouring times.** In the first part a source that reports both a direct time and a neighbour is read by the direct time where that gives a direction; where it gives none, the neighbour is read by the rules. A neighbour that points the other way makes the row `mixed-results`.
4. **What is not a time.** Counts of comments, rounds, change requests or reviewers, and the share of changes with a human review, are no measure of the first part, except the number and the share that N2 names. A time that begins at the first commit includes the coding and is no time of review; this holds for both parts. The card reports all of these in the text.
5. **The size.** One tenth of the level of the comparison condition, for a time in the first part and for waiting in the second. It is the size that the maintainer approved on 2026-12-28 for the occurrence part of HUM-3. The reasons given there concern pull requests for each reviewer; the value is taken over here without a reason of its own for a time. A result of no difference counts against the hypothesis where its interval excludes a rise of one tenth. An interval counts where the source prints it or a standard error, or where the brief forms it from a printed p-value; a labeller forms none. The size applies to a result of no difference only: a detected rise below one tenth keeps its direction, as the rules for a causal matrix read it. The occurrence part of HUM-3 reads a smaller rise as no change; this record does not, which favours the hypothesis. No size is named for rework or for the quality and the ownership functions, so no result of no difference on them can count against the second part; this favours the hypothesis too.

All five are named with the results known. Reading 2 can only make a result less favourable. In reading 5 the size can only do so, and the two sentences that say that they favour the hypothesis do so. Readings 1, 3 and 4 work both ways; the sentence of 4 on the first commit leaves out, for P-2026-12, a longer total time of the changes labelled as AI-written (about 22%) and a time of the slowest tenth of all merges that rose and fell back.

## What this record adds

Everything here is written with the results known, so each item is `post hoc`.

1. The neighbours of both parts. The card names none.
2. The list of elements of both parts, the words left out, the reading of a count for each developer and the sentences on what counts as producing a change.
3. The comparators, and in the second part the split of the outcome into (a), (b) and (c).
4. The five readings of the outcome, the size among them, and the directions of the neighbours of the second part.
5. The predictions of the rivals, shortened from their cards; ALT-3 as a rival of the first part, for which the node names ALT-1, ALT-2 and ALT-5; and the sentence that ALT-2 is no rival of a longer time.
6. The rows for P-2026-32, P-2026-33, P-2026-34, P-2026-35, P-2026-37 and P-2026-42.
