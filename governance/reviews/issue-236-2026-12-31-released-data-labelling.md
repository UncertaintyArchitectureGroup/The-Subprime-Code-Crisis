# Issue #236 (step 6): the rows of P-2026-14 labelled again after its released data were read (2026-12-31)

Owning issue: [#236](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236), step 6. Rules: `governance/hypothesis-evaluation.md` at `a80f93b` (*Consistent and Not informative*, with *What a brief leaves out*). Pre-registration records: [COD-1](issue-236-2026-12-30-cod1-preregistration.md) and [HUM-3](issue-177-2026-12-17-hum3-preregistration.md). Calling session: `claude-opus-5-6` (`hypothesis-steward` role), which also corrected the brief ([implementation record](issue-236-2026-12-31-released-data-implementation.md)).

The brief of P-2026-14 changed in what it records on the outcome, a neighbour and the exposure, so the rule asks for its rows to be labelled again. Two of its rows carry labels under the present rules: COD-1 (correct accepted useful change) and the HUM-3 mechanism. Its rows in REV-1 and REV-2 still have labels of the earlier rules and are labelled with their matrices.

Three more files are part of this record: the [reports and the task text](issue-236-2026-12-31-released-data-labelling-reports.md), the [list of removed passages](issue-236-2026-12-31-released-data-labelling-passages.toml) and the [SHA-256 of every file in the working copies](issue-236-2026-12-31-released-data-labelling-copies.txt). The strengths are in the [rating record](issue-236-2026-12-31-p-2026-14-strength-rating.md).

## Outcome

| Row | Label until now | Labeller A | Labeller B | Label now |
| --- | --- | --- | --- | --- |
| P-2026-14, COD-1 (correct accepted useful change) | `Not informative` (`no-measure`) / `Moderate` | `Not informative` (`no-exposure`) | `Not informative` (`no-measure`) | `Not informative` (`no-measure`) / `Weak` |
| P-2026-14, HUM-3 mechanism | `Not informative` (`no-exposure`) / `Weak` | `Not informative` (`no-exposure`) | `Not informative` (`no-exposure`) | unchanged |

- **The direction of both rows stays.** `python3 tools/rating_compare.py <A> <B> --direction` gives 2 of 2 on the direction (kappa undefined, one label) and reports one reason that differs. Split by whether the results favour the hypothesis (the HUM-3 row: yes; the COD-1 row: no, on the paper's own line count and if the score is counted as the outcome), that is 1 of 1 in each group.
- **The reason of the COD-1 row is open between two codes.** Labeller B says that a score of requirements met, with no decision to accept the work, is neither the outcome nor a named neighbour (`no-measure`). Labeller A counts the score as the outcome, for an assigned task, and then finds that both groups have an AI assistant (`no-exposure`). A names `no-measure` as the closest alternative, and B says that `no-exposure` would follow from A's reading. The same two readings met in the first labelling of COD-1 on this date; in the second, both labellers gave `no-measure`. The row keeps `no-measure`, which comes first in the order of the codes and stands in the card's text that the maintainer approved. The independent reviewer is asked to resolve it.
- **If the reason became `no-exposure`,** the rules would ask the card to list the row among those whose result goes against the prediction. The card's paragraph on this source already says how the comparison reads on each count.
- No strength decides anything here. That of the COD-1 row changes; the rating record says why.

## What the released data changed for the labels

Neither labeller used a figure that the repository calculated from the released data to give a direction, as the rule asks. Both set the paper's own numbers beside each other: requirements met grew by 73.5% and lines of the whole file by 50.3% in the first task (1.46), and by 17.6% and 39.8% in the second (0.44; no difference in accuracy detected, and both groups had the chatbot). Both add that with the first number the row would read `Weakens` if the score were the outcome and the agent were more of the exposure than the chatbot. The pre-registration record decides neither.

## How it was run

- **The look.** Before the labelling, a session of `claude-sonnet-5-6` that had seen no label of this source read the whole paper and the released data for what the brief leaves out ([report](issue-236-2026-12-31-released-data-look-report.md)). What it found went into the brief first.
- **Copies.** `tools/labelling_copies.py` (SHA-256 `0204e9d8…9185a55`) made the copies at `a80f93b` from the filed list (SHA-256 `a56c9f0f…e1b0f9`): 13 places were removed, and no label word was left unaccounted for. Each directory also held `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, the rules, the templates, the role file with its skill, `evidence/README.md` and an extract of the source registry.
- **Runs.** Two sessions of the `strength-rater` role with its labelling task: A on `claude-sonnet-5-6`, B on `claude-opus-5-6`. Neither saw the other's report, a card or a matrix.
- **The brief after the labelling.** The copies had one wrong description: they called the coefficient of the authors' regression the group difference in comprehension, and it is the difference at a background score of zero. It was corrected after the labelling, with the difference at the mean background added. Later the brief got a sentence each on the number of reasoning scores, on the editor events and on the printed d of Figure 1, and the entries on its rows. Neither label rests on these passages: the HUM-3 label rests on the missing checking time, and the COD-1 label on what the score measures.

## Limits

1. **What the labellers could see.** Neither reports a label of a row it was labelling. Both saw in the brief that a COD-1 judgment had rested on the length of the starter file, and that the ratios had been set against nine tenths. Section 6 of each report lists the places.
2. **Labeller B's model wrote the record of COD-1, the list of elements of HUM-3 and the added text of the brief**, in the calling session. The calling session reads the bar on the author as one on the session and on the models that wrote the rows (`claude-opus-5-5`, `claude-fable-5-2`), as in the labellings before. Labeller B raises it. Labeller A, on another model, gave the same directions.
3. **The registry extract** in the copies has the older words "main-outcome group means are figure-only and not read". Both labellers followed the brief.
4. **Both models are of the Claude family.** This is not a model-diversity check.

## What was found about the method

For the conditions of the next cards; no rule is proposed here.

1. Whether a score of an assigned task, with no decision to accept the work, is the outcome, and whether one AI tool is more of the exposure than another. The maintainer left both open on 2026-12-31, because no calculation of ours can give this row a direction.
2. A share cannot grow beyond a ceiling, so its growth against a count without one is limited by construction (labeller B).
3. HUM-3 names the neighbour "understanding after AI-assisted work without a volume measure", and this source has a line count (both labellers).
4. HUM-3 does not say whether the length of the final file is the volume per receiver (labeller B).
