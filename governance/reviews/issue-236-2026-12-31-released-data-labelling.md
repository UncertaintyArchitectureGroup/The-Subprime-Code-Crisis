# Issue #236 (step 6): the rows of P-2026-14 labelled again after its released data were read (2026-12-31)

Owning issue: [#236](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236), step 6. Rules: `governance/hypothesis-evaluation.md` at `a80f93b` and `23fba20`, the same text (*Consistent and Not informative*, with *What a brief leaves out*). Pre-registration records: [COD-1](issue-236-2026-12-30-cod1-preregistration.md) and [HUM-3](issue-177-2026-12-17-hum3-preregistration.md). Calling session: `claude-opus-5-6` (`hypothesis-steward` role), which also corrected the brief ([implementation record](issue-236-2026-12-31-released-data-implementation.md)).

The brief of P-2026-14 changed in what it records on the outcome, a neighbour and the exposure, so the rule asks for its rows to be labelled again. Two of its rows carry labels under the present rules: COD-1 (correct accepted useful change) and the HUM-3 mechanism. Its rows in REV-1 and REV-2 still have labels of the earlier rules and are labelled with their matrices.

The rows were labelled twice on this date. Independent review 1 of the change found that the brief still left out counts of the code that the look had tried, so the brief was completed and two new sessions labelled the rows from new copies.

Four more files are part of this record: the [reports and the task texts](issue-236-2026-12-31-released-data-labelling-reports.md), the lists of removed passages of the [first](issue-236-2026-12-31-released-data-labelling-passages.toml) and the [second](issue-236-2026-12-31-released-data-labelling-passages-2.toml) labelling, and the [SHA-256 of every file in the working copies](issue-236-2026-12-31-released-data-labelling-copies.txt). The strengths are in the [rating record](issue-236-2026-12-31-p-2026-14-strength-rating.md).

## Outcome

| Row | Label until now | First labelling, A and B | Second labelling, A and B | Label now |
| --- | --- | --- | --- | --- |
| P-2026-14, COD-1 (correct accepted useful change) | `Not informative` (`no-measure`) / `Moderate` | `Not informative` (`no-exposure`); `Not informative` (`no-measure`) | `Not informative` (`no-exposure`); `Not informative` (`no-measure`) | `Not informative` (`no-measure`) / `Weak` |
| P-2026-14, HUM-3 mechanism | `Not informative` (`no-exposure`) / `Weak` | `Not informative` (`no-exposure`), both | `Not informative` (`no-exposure`), both | unchanged |

- **The direction of both rows stays.** `python3 tools/rating_compare.py <A> <B> --direction` gives 2 of 2 on the direction in each labelling (kappa undefined, one label) and reports one reason that differs, the same in both. Split by whether the results favour the hypothesis (the HUM-3 row: yes; the COD-1 row: no, on the paper's own line count and if the score is counted as the outcome), that is 1 of 1 in each group, in each labelling.
- **The reason of the COD-1 row was open between two codes; independent review 1 resolved it as `no-measure`.** In both labellings labeller B says that a score of requirements met, with no decision to accept the work, is neither the outcome nor a named neighbour (`no-measure`). Labeller A counts the score as the outcome, for an assigned task, and then finds that both groups have an AI assistant (`no-exposure`). The two reviewers of review 1 each gave `no-measure`, for the reason that B gives and because it comes first in the order of the codes ([part A](issue-236-2026-12-31-released-data-review-1-part-a.md), [part B](issue-236-2026-12-31-released-data-review-1-part-b.md)). They had the first labelling only; the second has the same two readings.
- **`Weakens` is the near alternative for the COD-1 row.** Every labeller names it in one form or another. The reviewer of part A labelled the pair from the paper, the data and the pre-registration records before opening a label, a card or the brief, and wrote `Weakens`. The report says that this step had not addressed the word "accepted" in the outcome, and does not hold the label against the row. The label would be `Weakens` if the score were the outcome and the agent were more of the exposure than the chatbot. The pre-registration record decides neither.
- **If the reason became `no-exposure`,** the rules would ask the card to list the row among those whose result goes against the prediction. The card's paragraph on this source says that the reading depends on the count and gives some of the counts; it does not list the row among those against the prediction.
- No strength decides anything here. That of the COD-1 row changes; the rating record says why.

## What the released data changed for the labels

No labeller used a figure that the repository calculated from the released data to give a direction, as the rule asks. All set the paper's own numbers beside each other: requirements met grew by 73.5% and lines of the whole file by 50.3% in the first task (1.46), and by 17.6% and 39.8% in the second (0.44; no difference in accuracy detected, and both groups had the chatbot).

## How it was run

- **The look.** Before the labelling, a session of `claude-sonnet-5-6` read the whole paper and the released data for what the brief leaves out ([report](issue-236-2026-12-31-released-data-look-report.md)). It had seen no label of this source; in its copy of the COD-1 record it read how one pair of another source of that matrix reads (P-2026-04, entry of 2026-12-31), while the rule asks for a session that has seen no label of the matrix. The rule also asks that what is found goes into the brief first. Before the first labelling that was done in part only; before the second it was done.
- **Copies.** `tools/labelling_copies.py` (SHA-256 `0204e9d8…9185a55`) made the copies: for the first labelling at `a80f93b` from the first list (SHA-256 `a56c9f0f…e1b0f9`), with 13 places removed; for the second at `23fba20` from the second list (SHA-256 `69d3a08a…672379`), with 14. No label word was left unaccounted for. Each directory also held `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, the rules, the templates, the role file with its skill, `evidence/README.md` and an extract of the source registry.
- **Runs.** Four sessions of the `strength-rater` role with its labelling task: A of each labelling on `claude-sonnet-5-6`, B on `claude-opus-5-6`. None opened another's report, a card or a matrix. Labeller B of the second saw the names of the two reports of the first in a listing of a directory and did not open them.
- **What the brief gained between the two.** The first copies had one wrong description: they called the coefficient of the authors' regression the group difference in comprehension, and it is the difference at a background score of zero. They also lacked a sentence each on the number of reasoning scores, on the editor events and on the printed d of Figure 1, every count of the code beyond ten, the result rule by rule, and the values of Figures 5 and 7 as drawn. The second copies had all of these.
- **After the second labelling** only the section *Repository interpretation* of the brief changed: Cohen's d of the three question types takes the place of "by a large margin", as the maintainer approved.

## Limits

1. **What the labellers could see.** None reports a label of a row it was labelling. All saw in the brief that a COD-1 judgment had rested on the length of the starter file, and that the ratios had been set against nine tenths. Section 6 of each report lists the places.
2. **Labeller B's model wrote the record of COD-1, the list of elements of HUM-3 and the added text of the brief**, in the calling session. The calling session reads the bar on the author as one on the session and on the models that wrote the rows (`claude-opus-5-5`, `claude-fable-5-2`), as in the labellings before. Labeller B of each labelling raises it. Labeller A, on another model, gave the same directions.
3. **The registry extract** in the copies has the older words "main-outcome group means are figure-only and not read". The labellers followed the brief.
4. **Both models are of the Claude family.** This is not a model-diversity check.

## What was found about the method

For the conditions of the next cards; no rule is proposed here.

1. Whether a score of an assigned task, with no decision to accept the work, is the outcome, and whether one AI tool is more of the exposure than another. The maintainer accepted on 2026-12-31 that both need no decision now. The accepted proposal says that, if both were answered yes, the paper's own count of the whole file could give the row a direction, against COD-1.
2. A share cannot grow beyond a ceiling, so its growth against a count without one is limited by construction (labeller B of the first labelling).
3. HUM-3 names the neighbour "understanding after AI-assisted work without a volume measure", and this source has a line count. A source that fits the words of that neighbour exactly can never measure the exposure, whose first element is the volume per receiver.
4. HUM-3 does not say whether the length of the final file is the volume per receiver.
5. The rules say how an exposure with several elements is read, and not how an outcome with several words ("correct, accepted useful") is read when a source measures some of them. This decides the COD-1 row (labeller B of the second labelling).
