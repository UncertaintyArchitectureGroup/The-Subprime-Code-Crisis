# Issue #236 (step 5): the method tried on REQ-1, every row labelled again under the current rules (2026-12-29)

Owning issue: [#236](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236), step 5: "A trial on REQ-1, a matrix that was not used to write the rules, before any other matrix is labelled; its record goes to the maintainer." Rules: `governance/hypothesis-evaluation.md` at `68ddfc7` (*Consistent and Not informative* with *Re-labelling an existing matrix* and *After a rule change*, *Coherence line*). Pre-registration record: [C2 record](issue-147-2026-12-16-c2-preregistration.md), section REQ-1, with its entry of 2026-12-29. Calling session: `claude-opus-5-6` (hypothesis-steward role). The rows and the record are by `claude-fable-5-2`.

REQ-1 says: "Fast drafting propagates unresolved intent or domain assumptions into implementation and generated tests, increasing semantic rework."

This record has three more files, all of them part of it:

| File | Content |
| --- | --- |
| [labelling reports](issue-236-2026-12-29-req1-labelling-reports.md) | Both labellers' reports as returned (tables, every result considered, hard pairs, what they could see) and the task text |
| `issue-236-2026-12-29-req1-labelling-passages.toml` | The list of passages removed from the labellers' copies, and of those kept with a reason |
| `issue-236-2026-12-29-req1-labelling-copies.txt` | SHA-256 of every file in the two working copies |

The strength ratings are in the [rating record](issue-236-2026-12-29-req1-strength-rating.md).

## Outcome

- **The verdict changes.** REQ-1 goes from `Provisional support` at `Very low` certainty to **`Open`**. All eleven rows are `Not informative`, so no row supports REQ-1, none is consistent with it, none is against it and none is a null.
- **What this means.** No registered source tests REQ-1 as its record states it. That is a statement about the evidence and not about the world: it does not say that quickly drafted requirements do no harm.
- **Agreement.** The two labellers gave the same direction to 11 of 11 rows and the same reason code to 11 of 11. Rows both read as favouring REQ-1 (section 3 of each report: P-2026-17 and P-2026-19): 2 of 2. All other rows: 9 of 9. Cohen's kappa is undefined, because each labeller used one direction only.

## Every row

Every row changed its label. All strengths are `Weak`.

| Row | Label until now | Label now, given by both | Named results |
| --- | --- | --- | --- |
| P-2026-19 | `Supports` | `Not informative` (`no-exposure`) | Failed hidden tests of 33: 11.38 with the fullest specification template against 21.54 with no written specification (Table I); adjusted ratio 0.48 [0.24, 0.93], Holm-adjusted p = 0.205 |
| P-2025-16 | `Cannot distinguish` | `Not informative` (`mixed-results`) | User stories of three models against those of analysts, no test: rejected on a semantic criterion 23.08%, 20% and 28.57% against 15.79% (Table II); with a syntactic defect 53.85%, 10% and 7.14% against 37% (Table I) |
| P-2026-17 | `Cannot distinguish` | `Not informative` (`no-exposure`) | F1 in detecting requirement smells about 8% higher without ChatGPT, overlapping 95% intervals (§4.2) |
| P-2026-20 | `Cannot distinguish` | `Not informative` (`no-measure`) | Practitioner reports and repository counts at one time, no comparison group |
| P-2026-21 | `Cannot distinguish` | `Not informative` (`no-exposure`) | Pull requests with against those without a specification: matched defects −0.6 points, p = 0.133; same author's rework +1.2 points, p = 0.001 (Tables 4 and 5) |
| P-2025-18 | `Cannot distinguish` | `Not informative` (`no-measure`) | Interview reports, no comparison group |
| P-2025-17 | `Cannot distinguish` | `Not informative` (`no-measure`) | Shares of self-reported use, time saved and effort, no comparison group |
| P-2024-04 | `Cannot distinguish` | `Not informative` (`no-exposure`) | Ratings of two models' requirements documents and a human one, in both directions, no test (Figures 2 and 3) |
| P-2025-15 | `Cannot distinguish` | `Not informative` (`no-exposure`) | Idea owners' rating of alignment: 8.450 for the GPT-4 draft against 7.347 for the freelancer's, p = 0.002 (Table A-1) |
| P-2023-04 | `Cannot distinguish` | `Not informative` (`no-exposure`) | Average expert rating higher for ChatGPT's answers in 38 of 42 cells, no test (Figure 3) |
| P-2026-22 | `Cannot distinguish` | `Not informative` (`no-exposure`) | Each of three documents that a model wrote or wrote up rated above the one of the group without AI on all seven criteria, no test (Table II) |

No row leaves `Weakens` or `Contradicts` or moves to `Consistent` or `Supports`, so *After a rule change* sends no row to the independent reviewer for confirmation. The row that leaves `Supports` changes the verdict, so the reviewer is asked to judge it all the same.

## Why the row that supported REQ-1 no longer does

The record names the exposure as "fast drafting that leaves intent or domain assumptions unresolved, with the mistaken assumptions identified independently before downstream failures are scored", and the population as changes "whose requirements or specifications are drafted quickly with AI assistance". In P-2026-19 the participants wrote the specifications themselves, in the authors' templates, or wrote none; ChatGPT wrote the code. The brief does not say that a specification was drafted with AI, and it lists the time spent on writing them as not reported.

The card said the substance of this on 2026-12-16: "the participants wrote the specifications themselves, in templates the authors supplied, so that contrast neither meets nor tests" the falsifier. It kept the `Supports` row for "that one link only", from unresolved assumptions to unnoticed failure. The rules of that day did not ask of a row whether its source measures the exposure. The present rules do, and the answer comes before the direction.

If the exposure were taken as met, the row would still not be `Supports`. Labeller A names `Consistent` as the alternative, and labeller B `Not informative` (`null-imprecise` or `mixed-results`). Both say that the favourable contrast is not a detection, because the adjusted analysis does not survive the paper's own correction. The independent reviewer reads the rules as labeller B does.

## How it was run

- **Copies.** `tools/labelling_copies.py` made the copies of twelve files (eleven briefs and the pre-registration record) from the filed list, at `6001279`, the first commit of this change: 28 listed passages and 11 sections, 46 removals in all. The tool writes nothing while a label word outside the fields is unaccounted for; six such words were kept with a written reason. SHA-256 of the list: `013e9944…28b5bc6`; of the tool: `0204e9d8…9185a55`. Each working copy also held `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, the rules, the templates, the role file with its skill, `evidence/README.md` and an extract of the source registry with the identity and state of each source.
- **Runs.** Two sessions of the `strength-rater` role with its labelling task: labeller A on `claude-sonnet-5-6` and labeller B on `claude-opus-5-6`, at the same time, each in its own read-only directory. Neither saw the other's report, the card or the matrix.
- **Task text.** It names the fields of the record and has the labeller quote them. It names no result that a row relies on and no expected label. It departs from the letter of the rules in one place: for a rival without an ID it lets the labeller write the words of the record as a blocking reason, because four of the five rivals of REQ-1 have none. No row came to need it.
- **Comparison.** `python3 tools/rating_compare.py <A> <B> --direction` for the directions; the reason codes were compared by eye.

## Limits

1. **Full agreement on one label shows little.** The rules could be applied to a further matrix, and both labellers reached the same end for each row by much the same steps. But no row called for a choice between directions, so the trial does not show that the rules tell a supporting row from a contrary one. Both models are of the Claude family; this is not a model-diversity check.
2. **What the labellers could see.** Neither saw a direction, code or strength of a REQ-1 row. Section 5 of each report lists the places that come near. Among them: the entry of 2026-12-29 in the record says "The labelling record says for which rows this mattered" and so hints that a rival without an ID mattered for some row; the record expects "straw in the wind from a controlled task"; interpretation sections of briefs say what a study cannot show.
3. **What the removal cost.** The removed sections of the briefs, *Hypothesis cards this source bears on*, held three readings of the exposure by the author of the briefs that differ from both labellers'. For P-2024-04: "Shows the exposure (drafts 7–47× faster than self-reported human writing)". For P-2025-15: "Establishes the exposure side only". For P-2025-17: "The exposure exists in this setting". The labellers did not know them. They bear on the first finding below; the P-2025-17 row is `no-measure`, a code that comes before `no-exposure`. One source fact also went with those sections: the median of prior commits in P-2026-21 (§6.1).
4. **The labelling models had a part in the material.** Labeller B's model wrote the entry of 2026-12-29 in the record and the present wording of the rules, and it is the calling session's model. Labeller A's model reviewed several of these texts in other sessions.
5. **One labeller looked outside its directory.** Labeller B's first command listed the file names of the calling session's working folder. It opened only its task. The names show no label.
6. **The labels rest on briefs.** No original was opened.
7. **The record is retrospective**, as the matrix says on its pre-registration line.
8. **The row was looked at when the rules were written.** Draft 4 of version 3, section 1, discussed the REQ-1 row and expected it to fall; the labellers were not given that. So "a matrix that was not used to write the rules" holds only in part.

## What was found about the method

These are findings and not changes. No rule or field was changed after the labels were seen.

1. **An exposure with several parts.** The rules say that a row is `no-exposure` when the exposure "is absent or not measured", and that how well it is measured is a matter of strength. They do not say what holds when a source measures one part and not the other. For REQ-1 both labellers asked for both parts: a draft made fast or with AI, and assumptions in it found to be unresolved. For the mechanism of HUM-3 the same two models let one of two terms stand for the exposure ([record](issue-236-2026-12-28-hum3-labelling.md), finding 1). The two readings do not fit together. By labeller B's table, if any requirements draft made with AI were enough, P-2025-15 and P-2023-04 would be `Weakens`, P-2026-22 `Weakens` or `mixed-results`, and P-2024-04 `mixed-results`. The rows are `Weak` today. If a new rating, which E6 asks for when a row takes a direction, left them so, the verdict would be `Open` on that reading too.
2. **Neighbours that can hardly count.** "rated quality of a draft" and "perceived alignment" come from studies that rate a draft and do not look for what it leaves unresolved. Under the strict reading such a study almost never has the exposure.
3. **Neighbours without a direction.** The record does not say which result on a neighbour is the predicted one. It matters most for "drafting time or cost", because quick drafting is part of the exposure. Both labellers gave it no direction.
4. **Rivals without an ID.** Four of five have none and no stated prediction. No row was `Consistent`, so it had no effect here; the validator accepts only `neighbour` or an ID that has a card as a blocking reason, so a later row could not name them.
5. **The registered comparator is in no definition**, as in finding 4 of the HUM-3 record. It bears on P-2025-15 (a freelancer without access to the client) and P-2023-04 (spoken answers).
6. **An unnamed proxy of the direct outcome.** Hidden tests (P-2026-19) and defects traced to earlier changes (P-2026-21) are neither the outcome as registered nor a named neighbour. Both labellers took them as proxies of the outcome; the rules do not say whether they may.
7. **Smaller gaps.** Whether a test of three groups and an adjusted comparison of two of them are analyses of one contrast; whether an interviewee's own "less rework than before" is a comparison; whether rating criteria count as subgroups; what "assisted" means in the record's falsifier, "clearer assisted specifications".
8. **A verdict under the earlier rules could rest on a row that does not measure the hypothesis's own exposure.** REQ-1 was the only card of C2 with a `Supports` row. COD-1, the review-process component of REV-1 and TST-2 have such rows too, labelled under the earlier rules. Whether they keep them is open until their matrices are labelled again.
9. **The card is wider than its record.** The *Context* line of the card also names requirements "left implicit in prompts", which is the condition of P-2026-19 without a specification. The population and the exposure of the record do not name it, and the labels follow the record. On the wider reading the row would still not be `Supports`, for the reason given above.

## Question for the maintainer

It joins the five questions of the HUM-3 record, and like them it is best settled before another matrix is labelled. It does not block this change.

**When an exposure has several parts, how many must a source measure?**

| Answer | What it does to REQ-1 | What it does to HUM-3 |
| --- | --- | --- |
| All parts, for every row | The labels stand | No row of the mechanism has the exposure, and P-2026-12 there is no longer `Consistent` |
| One part is enough, for every row | P-2025-15 and P-2023-04 turn against REQ-1, P-2026-22 turns against it or becomes mixed, P-2024-04 becomes mixed, and, if unresolved assumptions alone count, P-2026-19 becomes `null-imprecise` or `mixed-results` | The labels of the mechanism stand |
| All parts for a favourable result, one part for a contrary one | P-2025-15, P-2023-04 and P-2026-22 turn against REQ-1 and, on the same rule, so does P-2024-04: a favourable result in a source that lacks a part would not count, so it could not make P-2026-22 or P-2024-04 mixed. What P-2026-19 becomes is not worked out | P-2026-12 in the mechanism is no longer `Consistent` |
| The pre-registration record names the part that decides | Decided for each hypothesis; for the present cards that is done with the results known | The same |

What the table says of P-2024-04 takes a rating on a single criterion as a result, as both labellers did for that row. For P-2023-04 both named `Weakens`, although the experts were rated higher in four of its 42 cells; counted one by one, those cells could make that row mixed under the second answer. The rules do not say how such ratings are combined (finding 7). The third answer also needs a change to the rule *One reading for every row*, which asks for the same test whatever the result. No answer makes a row support either card, and both stay `Open` as long as the rows that turn against REQ-1 are rated `Weak`.
