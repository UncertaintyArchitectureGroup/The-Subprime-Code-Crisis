# Issue #236: four repairs of the rule wording — implementation record

Author: `claude-opus-5-6` (session of #236, `hypothesis-steward` role). Date: 2026-12-28. Base: head `6d91369` of the change with five points of the validator (#250), which does not touch the playbook; the playbook at that head is the one of `main` at `ccb7d3a`.

## Approval

- The four texts are in two comments of #236: [draft 3](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236#issuecomment-8155339479) has texts 1 to 3 and text 4 without the words added later; [a later comment](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236#issuecomment-8162402713) has the final form of text 4, which adds the words ", as no difference or as negligible".
- On 2026-12-28 at 19:59 UTC a request in Ukrainian asked the maintainer to approve all four, some or none. It said what each text changes, what speaks against it, what each choice does to the results and the files, and who had read what; it linked a page with the old and new wording of each, and recommended all four. The project's coordinator passed the recommendation on in the project chat.
- At 20:05 UTC the maintainer answered it there: "Ок те що радиш" ("OK, what you recommend"). This record reads that as the approval of all four texts, and the maintainer was told so in the thread at 20:08 UTC. The request and the answer are in the maintainer's project, where a reader of the repository cannot see them; this account is the author's.

## Human decision

- Current position: the rule text approved on 2026-12-27 (17:00 UTC, "Approve all five") and merged in #245.
- Triggering evidence: [independent review 1 of #245, part A](issue-236-2026-12-27-rule-fixes-review-1-part-a.md), points M5 to M7, on three passages that two careful readers can read differently; and one point of the automated review of #245 (Codex), that no rule says when the indicator of AI use is shown to have risen.
- Classification of the signal: workflow ambiguity. No flow, gate, state or transition is added or removed.
- Exact change: the four passages below, in one file, `governance/hypothesis-evaluation.md`.
- Alternatives: some of the texts, or none, with the defects standing as recorded limits. In the reviewer's judgment M5 and the first half of M7 should be settled before HUM-3 is labelled again.
- Duties that change: where a row is not `Not informative`, the card of an occurrence part states beside the verdict each limit on the indicator that the brief records (text 1); the session that calls the strength raters names the result of each row without its direction or value, and the session that calls the labellers does not name it, apart from fields of the pre-registration record that the task text quotes or names (text 3).
- Reversibility: each passage can be taken out by a later approved change; a change to text 1, 2 or 4 would again call for the labelling that *After a rule change* asks for, unless the maintainer agrees that no label can change.
- `AGENTS.md`: not changed. No sentence there states any of the four rules.

## What changed in the rules

| Text | Place in the playbook | Before | Now |
| --- | --- | --- | --- |
| 1 | *Occurrence parts*, rule 6 | How the indicator of AI use was measured was read under `no-exposure`, while another section calls it a matter of strength; it could be counted nowhere. | It does not lower the strength of the row. Where the row is not `Not informative`, the card states each such limit beside the verdict. |
| 2 | *Occurrence parts*, rule 7, last sentence | "Measured equally well" could mean the same start of certainty or the same measurement mark. | It means the same start. Among the rows with the highest start, the strongest decides. |
| 3 | *Source strength rubric*, *Measurement by result* | "The raters" could include the labellers. No rule said what a rater does with one mark for results measured differently. | Only the strength raters are told the result; the labellers see it only where a quoted or named field of the pre-registration record shows it. One mark is taken as it stands, unless the brief itself warns or leaves the mark open and gives none: then `Major concern`. |
| 4 | *Occurrence parts*, rule 5, the item on `no-exposure` and `outside-population` | No text said what shows a rise of the indicator. | The source reports it higher at the end than at the start, does not report the rise as not detected, no difference or negligible, and, where it tests the difference or gives an interval, detects it. |

The table is a summary; the playbook has the approved words. A script took the passages from the two comments as posted, put them into the playbook of `main` at `ccb7d3a`, and found the result equal to the file of this change, white space aside. So nothing else in the playbook changed. The paragraphs concerned are wrapped again at 79 columns.

**One place that the comments fix only in words.** Text 4 stands "after its first sentence" of the item. That sentence has two halves joined by a semicolon, and the text follows the second, on `outside-population`; it begins with "For `no-exposure`" for that reason.

## Other files

- `governance/reviews/issue-236-2026-12-26-hum3-occurrence-preregistration.md`: one dated entry. The record names no test for the rise of its indicator, so the rule's test applies, and the entry says so before any row is labelled again.
- `research/hypotheses/HUM-3/state.toml` and the card's paragraph on what comes next, with the generated register: they named the four texts as open.
- `governance/memory.md`: one entry, and two passages that named the texts as open.
- `CHANGELOG.md`, the work record and the regenerated Repository Intelligence.

**Not changed.** No matrix row, label, reason, strength, checklist mark, verdict, brief or source state; no template, role file, tool or test.

## What it does to HUM-3

- *After a rule change* asks that every row of each re-labelled matrix be labelled again. HUM-3 is the only re-labelled card, and its full labelling is the next step of #236, so these texts cost no extra labelling.
- Until then the matrices keep their labels and strengths, and the card need not yet meet text 1. The card already describes one limit on the indicator (*The indicator of AI use*); the sentences beside the verdict come with the new labelling.
- By two readings before the approval (`claude-opus-5-6` and `claude-sonnet-5-6`), text 4 gives no row of the occurrence matrix another label. How many rows text 3 reaches was not counted.

## Who wrote and read the texts

Texts 1 to 3: the defects and much of the wording come from review 1 of #245 (`claude-opus-5-6`). `claude-fable-5-2` wrote drafts 1 and 2, the second with fixes in the words of a red-team reading by `claude-sonnet-5-6`. `claude-opus-5-6` wrote draft 3, partly in the words of a red-team reading by another session of the same model, and `claude-sonnet-5-6` read it: "ready". Text 4: `claude-opus-5-6` wrote the first form, `claude-sonnet-5-6` the words of draft 3, another session of `claude-opus-5-6` the added words, and `claude-sonnet-5-6` read those. The readings of drafts 2 and 3 and of text 4 are in the two comments; that of draft 1 is in [the comment with draft 2](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236#issuecomment-8127270138). `claude-sonnet-5-6` and `claude-opus-5-6` also label HUM-3, and all are Claude-family models. Codex saw an earlier form of texts 1 to 3 only.

## What is not settled

- **Whether a weakly measured indicator can lower certainty.** Rule 7 does not say. Left out of the proposal on purpose, and the request said so.
- **A mark for every result.** No duty was added to give each result its own mark before a row changes. It would reach most of the HUM-3 briefs and belongs in a later proposal.
- **A rise without a test is accepted** under text 4, and where a rise is not shown, a result against the proposition leaves the verdict too, as one for it does.
- **Two analyses of the rise that disagree.** *Detections and non-detections* settles this by whether a result is favourable, and a rise of AI use is neither. The reviewer knows of no HUM-3 row where it arises and proposes a sentence for a later change (see *Independent review*).
- **The validator's list.** The playbook's list of what the validator cannot check names neither the card's statement of the indicator's limits nor the rise of the indicator.
- **The role file and the template do not repeat the new duties.** `.claude/agents/strength-rater.md` says that the calling session gives a list of source and hypothesis pairs, and not that it names the result, and its step 3 takes each mark from the checklist and speaks only of a missing or blank item, not of a warning without a mark; the summary templates have no line for the limits of the indicator. The playbook governs. The request named one file, so neither is changed here; a pointer in each is for the next change that touches them.
- **Smaller points of review 1 of #245 (part A, notes 1, 2, 4 and 5)** wait for a later proposal, as its record says.
- **Whether the texts reduce disagreement between labellers** has not been tested. The labelling of HUM-3 is their first use.

## Independent review

Review 1 (2026-12-28, head `69f496c`, an `independent-reviewer` session on `claude-sonnet-5-6`; [report](issue-236-2026-12-28-rule-wording-review-1.md)): `Corrections required`. By the reviewer's own script the playbook holds the approved texts exactly, and the review asks for no change in it. It has three material findings on how the records and summaries describe the texts, and eight smaller points.

| Finding | What was done | Difference from the reviewer's words |
| --- | --- | --- |
| M1: the duty of text 1 without its condition, in five places | Replaced in all five | None |
| M2: draft 3 does not hold the first form of text 4 | Replaced | None |
| M3: the handoff reads as if a printed test were required | Replaced | None |
| N1 to N6: conditions and cases that the summaries leave out | Added in each place named | In the handoff a comma after the first addition is now a semicolon |
| N7: two gaps not named | Both added under *What is not settled* | A second sentence on the first gap |
| N8: no statement on reversibility | Added under *Human decision* | None |

For the maintainer to weigh later, from the same review: a sentence in rule 5, after the first sentence of text 4, "Where the source's analyses of that rise disagree, the rise is shown only if all of them detect it." It is a further change of the rule and is not made here.

The corrections go to a new `independent-reviewer` session on the same model, which is not the author's; most of the corrected words are ones that review 1 proposed. The work record gives the outcome.

## Checks

Before the review the unit tests, the repository validator, the evidence-state check, the check of the generated register, the Repository Intelligence check and the repository gate (run locally under the policy of `main` at `ccb7d3a`) were run on the committed head.

## Next

After this change is merged: the five HUM-3 matrices labelled and rated again in full, from copies made by script, by `claude-sonnet-5-6` and `claude-opus-5-6` (#236, step 4).
