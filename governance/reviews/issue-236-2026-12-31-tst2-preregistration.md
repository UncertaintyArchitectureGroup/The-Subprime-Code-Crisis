# Issue #236, step 6: retrospective pre-registration for TST-2 (2026-12-31)

**Approval.** The maintainer approved this record on 2026-12-31 (20:08 UTC). They were asked whether the triage in P-2026-07 counts as a success of the remedy, although real bugs are lost and human time is not measured, and answered "Подумай сам. Думаю ні" ("Think for yourself. I think no"); the author's judgment is "no" as well. The [decision record](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236#issuecomment-8264320803) has the question, the answer word for word and how it is read. The text is that of the [draft](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236#issuecomment-8263766096), with these changes: this paragraph is added, the title and the link to the issue are adapted, and two sections stay in the draft only, *What the readings do to the rows known today*, which has the labels that the author expects, and *What is asked*. A labeller must not read them. No row of TST-2 had been labelled under this record when it was filed. The red team's two reports are in [`issue-236-2026-12-31-tst2-red-team.md`](issue-236-2026-12-31-tst2-red-team.md).

Owning issue: [#236](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236), step 6. Rules: `governance/hypothesis-evaluation.md`, *Consistent and Not informative* and *Derived verdicts* (E5). Author: `claude-opus-5-6` (session of #236, `hypothesis-steward` role), which labels no row of TST-2. A red team on `claude-sonnet-5-6` read two earlier drafts of this record. The six corrections that it required on the second reading are made here with the words that it gave, and it has not read the text again since; its two reports will be filed with this record.

**This record is retrospective.** The matrix of TST-2 carries `record: retrospective` since 2026-12-15 and has no record file. The author knew the results, the labels and the verdict. The fields restate the statement of the card (`research/hypotheses/TST-2/statement.md`) and the text of the Test node (`research/hypotheses/nodes/TST.md`: the table of functions and the method fields of 2026-11-30). What goes beyond those texts is listed under *What this record adds*.

## The fields

- Written before assessing: retrospective: results already seen.
- Population and setting: "teams that can add independent oracles, diverse or adversarial checks, or automated triage". The checking is of software; the inspection of a requirements document belongs to the Requirements cards, so P-2026-17 (inspection with ChatGPT; `Weakens` in the HUM-3 part on AI tools for the receiving role) gets no row here.
- Exposure or intervention (defined independently of the outcome): independent oracles, diverse/adversarial checks or suitable automation in the checking of software.
- Comparator: "actual checking": the checking of the same team, code or cases without the addition.
- Outcome, unit and horizon; direct measure or neighbouring proxy: direct, relevant detection (the share of the real failures, defects or violations that the checking finds) per total checking effort, with the human effort counted. Neighbours: (N1) relevant detection alone; (N2) false-alarm burden, guarded by relevant detection; (N3) checking effort or cost (human time, machine time or money), as a total or for each defect found, guarded by relevant detection; (N4) escaped failures: failures that the checking let through and that were found at a later stage of the same delivery, such as validation, or after release, per unit of work; N4 has no guarding quantity, so the card says beside such a result that fewer failures found later can also mean a weaker later check.
- Prediction: direction and meaningful size: the addition raises relevant detection per total checking effort. The card states no size.
- Falsifier: "Unchanged/worse relevant detection, greater false-alarm burden or no meaningful net benefit weakens the remedy."
- Competing explanations and what each predicts: ALT-6b (the remedy's cost exceeds its benefit, or the work is displaced); ALT-1 (the unchanged checking is already adequate); ALT-5 (selection of the teams or of the cases, or a concurrent change); tool or model improvement over time.
- Expected strongest test type: straw in the wind. A study that measures detection, false alarms and human effort together against actual checking would test the claim directly.
- Registered sources already known (IDs): P-2026-07, P-2026-09 and P-2026-13, which have a row; and three without a row: P-2026-18, whose brief judges it `Supports (weak; detection only)` for TST-2; P-2026-33 (automated review and landing of low-risk changes) and P-2026-12 (a firm where review by a tool and automatic approval spread), whose briefs give no judgment for TST-2.

## The elements of the exposure

Entry `post hoc`: the results and the labels of all sources were known. One of the three is enough. The card joins them with "and"; the record follows the "or" of the node's *Context*. Requiring all three could only turn rows into `no-exposure`. No row is `Supports` under this record, so TST-2 would be `Open` too.

1. an independent oracle: what the checked behaviour is held against comes from a source other than the artifact that is checked and other than the tool or person that produced it;
2. diverse or adversarial checks: checks of a kind that the actual checking did not have; a check built to make the artifact fail counts only where the actual checking had none of that kind;
3. automation of checking: a tool, and not a person, decides about a case, or runs or writes the checks.

*Words left out.* "Suitable": no rule for judging whether an automation is suitable, apart from its results, has been registered. "Specify the oracle independence, coverage and intervention": a duty to describe; how well a source describes them is a matter of strength.

*Two tools compared.* Two automated checks differ in the exposure only where one has an independent oracle, or a kind of check that the other lacks. A further step of the same tool that reads the same artifact is neither.

*Boundary.* A tool that comments on a change for a human reviewer belongs to REV-2, and not here; a tool that decides about the change, or about an alarm, in the person's place is element 3. A text that explains a check to the person who judges it is none of the three: the person still decides, and against the same thing. Without the first sentence P-2024-03, P-2026-08, P-2026-31 and P-2026-41 would be labelled for TST-2 too. The first two have rows in REV-2; whether the other two get one is decided with the conditions of REV-2. In the HUM-3 part on AI tools three of the four are `Weakens` and P-2026-41 is `Not informative`, all `Weak`; those labels are on other outcomes. The boundary keeps possible contrary rows out of TST-2, and at `Weak` they would not change its verdict.

## How the outcome is read

1. **What detection is held to.** In N2 and N3 the guarding quantity is relevant detection. Where the source states the level that it requires, that level decides, and this record names none in its place. Where it states none, the level is the detection of the actual checking on the same cases; for a result known before this record is approved, that level counts only where it makes the reading less favourable to the hypothesis (*A size, threshold or level named late*). Fewer false alarms or less effort with detection below that level is against the hypothesis, also where the defects found for each alarm examined, or for each hour, go up: the card counts "worse relevant detection" as weakening the remedy. A source that does not measure detection gives no favourable result on N2 or N3. A greater false-alarm burden that it reports is still against the hypothesis, because the card names it as a ground of its own.
2. **Unchanged detection.** This reading departs from the words of the falsifier, which names unchanged detection as a ground of its own. The record reads it together with the card's "per total effort": unchanged detection is no gain in N1, and it is not against the hypothesis where effort or false alarms fall. By the falsifier's words alone it would be against.
3. **Several variants in one source.** Each variant of the addition that the source evaluates is a result of its own. Where some variants are favourable and others against, the row is `mixed-results`, whatever the authors recommend.
4. **More detection for more effort.** A gain in N1 is favourable on N1 only. Where detection rises, N3 is read by the cost for each defect found, if the source reports it: if that cost rises, N3 is against, and the row is `mixed-results`.
5. **What effort is.** Machine time, tokens and money are effort in N3. An estimate that the authors give without a method is recorded in the text and gives no direction.

All five are named with the results known. Reading 2 can make a result more favourable to the hypothesis than the card's own words do. Reading 4 can do either: where the total effort rises and the cost for each defect found falls, it reads N3 by the second. Readings 1 and 5 can do either too: reading 1 more favourable only for a source whose results were not known when the record was approved, reading 5 where machine time or money falls. The author knows of no registered source in which readings 1, 2, 4 or 5 make a result more favourable. Reading 3 works both ways: it takes a favourable headline to `mixed-results`, and it does the same to a result against the hypothesis where a single variant is favourable, as in P-2026-07.

## What this record adds

Everything here is written with the results known, so each item is `post hoc`.

1. The four neighbours. The card names no neighbour; the method fields name "detection on defined failures, false alarms, escaped severity and total checking effort" as the outcome. "Severity" is left out: no source with a row or a candidate row here reports the severity of escaped failures.
2. The condition that the direct measure counts human effort.
3. The limit to software, which leaves P-2026-17 out, and the definition of relevant detection as a share, of "actual checking" as the checking without the addition, and of an escaped failure.
4. The list of elements, the "or" between them, the words left out, the sentence on two tools and the boundary towards REV-2.
5. The five readings of the outcome.
6. The rivals. The node names ALT-1 and ALT-6b for one source, and uses ALT-1 there for a tool that supplies part of the function; in this record that is the exposure itself (element 3) and not a rival. Tool or model improvement follows the remedy part of HUM-3; ALT-5 follows its premise and mechanism parts; "or of the cases" is added to it.
7. The rows for P-2026-18, P-2026-33 and P-2026-12.
