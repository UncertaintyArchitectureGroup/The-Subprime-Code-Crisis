# Issue #236: two rules on the exposure and a duty on subgroups — implementation record

Author: `claude-opus-5-6` (session of #236, `hypothesis-steward` role). Date: 2026-12-29. Base: `main` at `57381e1`.

## Approval

- The texts, the lists and the effects are in the [proposal, draft 5](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236#issuecomment-8185644381) on #236. It answers the five questions of the [HUM-3 labelling record](issue-236-2026-12-28-hum3-labelling.md) and the one of the [REQ-1 labelling record](issue-236-2026-12-29-req1-labelling.md).
- On 2026-12-29 at 12:47 UTC a request in Ukrainian in the maintainer's project asked for the approval. It said in plain words what each of the three texts changes, with an example from a source, what the labelling after it is expected to change, and the main argument against it, and it linked the proposal for the exact wording. It named three answers: "Так" ("yes": the text, the lists of elements for HUM-3 and REQ-1, and that the occurrence part of HUM-3 and ten sources of REQ-1 need no new labelling), "Одна" ("one": one measured element is enough) and "Лишити" ("leave": no change). It recommended the first.
- At 20:06 UTC another thread of the project reminded the maintainer of two open answers, the merge of #253 and this choice, and offered "зливай, так" ("merge, yes") as a way to answer there. At 20:08 UTC the maintainer wrote there: "Злив в так але в репо робота англ?" ("Merged [and] yes, but the work in the repository is in English?"). Two sessions read "в так" as "і так" ("and yes"), and so as the first answer. The maintainer was told so in both threads at 20:09 UTC and asked to object if that is wrong.
- The request and the answer are in the maintainer's project, where a reader of the repository cannot see them; this account is the author's.

## Human decision

- Current position: version 3 of the rules with the fixes of #245 and #251. They ask whether a source measures the registered exposure, and do not say what holds when it measures a part of it, or when the conditions compared do not differ in it.
- Triggering evidence: the labelling of HUM-3 and the trial on REQ-1. The same two models asked for one part of the exposure in the mechanism of HUM-3 and for both in REQ-1. P-2026-35 counts as consistent with the premise of HUM-3 although both of its periods have the exposure.
- Classification of the signal: workflow ambiguity. No flow, gate, state or transition is added or removed. The proposal as posted did not name this classification; it is given here.
- Exact change: the texts of the proposal, summarised below, in one file, `governance/hypothesis-evaluation.md`, and the lists as dated entries in two pre-registration records.
- Alternatives, from the proposal: one element is enough; all elements for a favourable result and one for a contrary one; the registered comparator itself in place of conditions that differ in the exposure; no change.
- What it costs, as the request said: results against a hypothesis are set aside as well as those for it. In REQ-1, P-2025-15, P-2023-04 and P-2026-22 do not count against it, and no registered source can weaken the mechanism of HUM-3.
- Duties that change: a dated and approved entry with the elements of the exposure before a matrix is labelled; the request for that approval shows by Source ID which rows the nearest other reading would treat differently; the card names the missing element of a `no-exposure` row whose source measures some of them, and the gap map names it as the observation to look for; where the direction or the code of a row rests on a subgroup result, the card gives the number of subgroups examined and whether the source corrected for it, or says that the brief does not record this.
- Reversibility: the texts can be changed by a later approved change; the matrices labelled under them are then labelled again, unless the maintainer agrees that no label can change.
- `AGENTS.md`: not changed. No sentence there states any of the three.

## What changed in the rules

All in *Consistent and Not informative*.

| Text | Place | Before | Now |
| --- | --- | --- | --- |
| *An exposure with several elements* | New item after *One reading for every row* | No rule for a source that measures a part of the exposure | The record lists the elements before the labelling and says where one of several is enough; a source measures the exposure when it measures every element that is needed, whatever its result |
| *The conditions compared* | New item after it | Neither `Consistent` nor a contrary result asked that the conditions differ in the exposure | A difference between two conditions gives a direction only where they differ in the exposure, by the source's own measure of it. A result read against a threshold, a reference on the same items or a level that the source requires needs the exposure only in what is evaluated. A dated entry of the record, approved by the maintainer before the matrix is labelled, may say how a difference is read where the measure shows both conditions alike or is reported for neither, and a new entry of this kind treats a difference for and against the hypothesis the same way; the comparison rule of 3.2 of the HUM-3 entry of 2026-12-28 stays in force. Neither this item nor *An exposure with several elements* applies to an occurrence matrix |
| *Nulls and results against the prediction*, one sentence | In place | A contrary result needed the exposure "in at least one of the conditions compared" | It needs the exposure and, for a difference between conditions, that they differ in it |
| *Mixed, pooled and two-part results*, last sentence | Added | One detected subgroup result could decide a row, with nothing said about how many were examined | The card gives the number and whether the source corrected for it, or says that the brief does not record this |

The table is a summary; the playbook has the approved words. A script took the texts from the proposal as posted and put them into the playbook. A second script took them out again and found the rest equal to the playbook of `main` at `57381e1`, white space aside. The two items that got new sentences are wrapped again at 79 columns.

## The lists

- [HUM-3](issue-177-2026-12-17-hum3-preregistration.md), entry of 2026-12-29: the premise, the mechanism, AI tools, and the two parts on AI-written explanations.
- [REQ-1](issue-147-2026-12-16-c2-preregistration.md), entry of 2026-12-29.
- The record of the occurrence part has no entry, because neither rule applies to an occurrence matrix.
- The other cards get their lists before their first row is labelled.

## Other files

- `research/hypotheses/HUM-3/card.md` (the notes on P-2026-14 and P-2026-37 and the paragraph on what comes next), its `state.toml`, `research/hypotheses/REQ-1/state.toml` and one passage of `research/hypotheses/nodes/REQ.md`, with the generated register: they named the questions as open.
- `governance/memory.md`, `CHANGELOG.md`, the work record and the regenerated Repository Intelligence.

**Not changed.** No matrix row, label, reason, strength, checklist mark, verdict, brief or source state; no template, role file, tool or test.

## What it does to the labels

- **Labelled again, in the next change:** the premise, the mechanism and both remedy matrices of HUM-3 (49 rows), and P-2025-16 in REQ-1. Until then they keep their labels, and their cards and pre-registration records need not yet meet what the change asks of them (*After a rule change*). The duty of the gap map to name the missing element is met in the same change that labels them. The proposal expects P-2026-12 in the mechanism and P-2026-35 in the premise to lose `Consistent`; that is not tested.
- **Not labelled again:** the occurrence matrix of HUM-3 and the other ten rows of REQ-1, for which the maintainer agreed that no label can change. The duties of the card and of the gap map for the ten rows of REQ-1 are met in the change that labels P-2025-16 again, because it is one card and one gap-map row.

## Who wrote and read the texts

`claude-opus-5-6` wrote all drafts, and it also wrote most of the present rule text and knows the labels that the texts can move. Three red-team sessions on `claude-sonnet-5-6` read drafts 1, 2 and 4 ([reports](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236#issuecomment-8185644753)). The third found draft 4 "Ready with the changes named"; draft 5 makes them in its words. Its first two findings kept three rows against HUM-3 (P-2026-32, P-2026-34, P-2026-39) from being set aside by the wording. `claude-sonnet-5-6` and `claude-opus-5-6` also label the matrices, and all are Claude-family models.

## What is not settled

- **How ratings on several criteria are combined** into one direction. P-2025-16 depends on it.
- **Whether a participant's own "faster than before" is a comparison.** It decides the code, and not the direction, of P-2026-20, P-2025-18 and P-2025-17.
- **The template and the skill for a pre-registration record** do not have a line for the elements, and the playbook's list of what the validator cannot check does not name the new duties. The approval named the playbook and the lists. The playbook governs; the lines are for the next change that touches these files, with those carried from #251. `research/workflow.yaml` lists the fields of the record without the elements too.
- **Two points of the wording, from review 1.** The replaced sentence in *Nulls and results against the prediction* does not repeat the exception for an approved entry of the record; the exception stands in *The conditions compared*, which says that *The comparison* stays in force, and P-2026-39 is read by it. And for an exposure of two elements that pull in opposite ways, as volume and checking time do, "more of it" does not say which condition has more where both rise. No registered source records the checking time available to a receiver (some record the time spent), so no label depends on it today.
- **The playbook does not say when the gap map has to meet a changed rule**; *After a rule change* names the card and the pre-registration record.
- **Whether the rules reduce disagreement between labellers** is not tested. The next labelling of HUM-3 is their first use.

## Independent review

[Review 1](issue-236-2026-12-29-exposure-rules-review-1.md) (2026-12-29, head `1e01ed0`, an `independent-reviewer` session on `claude-sonnet-5-6`): `Corrections required`. By the reviewer's own script the playbook holds the approved texts exactly, and the lists match the approved table. It has five material findings on how the records and summaries describe the change, and seven smaller points.

| Finding | What was done | Difference from the reviewer's words |
| --- | --- | --- |
| M1: a false sentence on the remedy parts without a source | Replaced | None |
| M2: the Requirements node still called the question open | Both passages replaced | None |
| M3: summaries of *The conditions compared* without its conditions | Replaced in all three places | None |
| M4: summaries of the duty on subgroups without its second half | Replaced in all four places | None |
| M5: a deferral for gap maps that the rule does not give | Replaced | None |
| N1 to N7 | Applied in each place named | None, except that for N3 the sentence is quoted |
| Matter 1: how the approval was read | Stays with the maintainer, to be confirmed at the merge; see *Approval* | — |
| Matters 2 to 5 for the maintainer | Named under *What is not settled* | The author's words |

Most of the corrected words are ones that review 1 proposed.

[Review 2](issue-236-2026-12-29-exposure-rules-review-2.md) (2026-12-29, head `8ef606e`, a new session on the same model, which is not the author's): `Corrections required`. The playbook did not change between the two reviews, and the points of review 1 are corrected. It has one material finding and five smaller points.

| Finding | What was done | Difference from the reviewer's words |
| --- | --- | --- |
| M1: three summaries of *The conditions compared* give the permission for a new entry of the record without its limit | Replaced in all three places | None |
| N1 to N5 | Applied in each place named, all in this record | None |
| Not named by the review: `primary_flow` of the work record gave the rule on the conditions compared without its exception and without the matrices it leaves out | Both added | The author's words |

This is the second `Corrections required`, so the maintainer decided how to go on (`governance/independent-review.md`, round limit). The author's and the reviewer's position was the same: correct, and have only the corrected lines read again.

**Decision of the maintainer** (2026-12-29, 20:53 UTC, on a card in the project). The question was whether to allow one more reading of the descriptions this time or from now on too. The options were: this time (another model reads what was corrected, then the merge is requested); from now on too (the same now, and later a third reading of descriptions without asking, once the maintainer has approved an exact text for that); and no further reading. The choice was "Цього разу" (this time). It is no standing permission, and no acceptance of the change. The corrections go to a new session on `claude-sonnet-5-6`, the model of both reviews, which proposed most of the corrected words. The card did not name stopping. The work record gives the outcome.

[Review 3](issue-236-2026-12-29-exposure-rules-review-3.md) (2026-12-29, head `9706b1c`, a new session on `claude-sonnet-5-6`): `Corrections required`. The points of review 2 are corrected. The material finding, M1, is the phrase that the author had added to `primary_flow` of the work record (last row of the table above). M1, N1 and N2 are applied in the reviewer's words. 
**Decision of the maintainer** (2026-12-30, 12:40 UTC, on a card in the project). The question was whether to allow one more short reading after the author's own fault. The options were: read once more; read once more and, if needed, up to two further readings of this change without asking; no reading, with the correction made and the merge requested; and stopping. The choice was "Звірити ще раз" (read once more). It is no acceptance of the change. The work record gives the outcome of that reading.

## Next

After the merge: the four HUM-3 matrices and P-2025-16 labelled again by two models from copies made by script, with strength ratings where E6 asks for them. The sentence "Both labellers of 2026-12-29 read P-2025-16 so." of the REQ-1 entry goes on the list of passages removed from the labellers' copies. Then #236, step 6, with COD-1 proposed first.
