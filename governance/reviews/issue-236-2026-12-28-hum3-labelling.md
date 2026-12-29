# Issue #236 (step 4): every HUM-3 row labelled again under the current rules (2026-12-28)

Owning issue: [#236](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236), step 4. Rules: `governance/hypothesis-evaluation.md` at `6a3cace` (*Consistent and Not informative* with *Re-labelling an existing matrix* and *After a rule change*, *Coherence line*, *Occurrence parts*). Pre-registration records: [causal parts](issue-177-2026-12-17-hum3-preregistration.md) and [occurrence part](issue-236-2026-12-26-hum3-occurrence-preregistration.md), each with its entries of 2026-12-28. Calling session: `claude-opus-5-6` (hypothesis-steward role). The rows are by `claude-fable-5-2`.

This record has six more files, all of them part of it:

| File | Content |
| --- | --- |
| [premise](issue-236-2026-12-28-hum3-labelling-premise.md), [mechanism](issue-236-2026-12-28-hum3-labelling-mechanism.md), [remedy parts](issue-236-2026-12-28-hum3-labelling-remedy.md), [occurrence](issue-236-2026-12-28-hum3-labelling-occurrence.md) | Both labellers' reports as returned (tables, every result considered, hard pairs, what they could see) and the task text |
| `issue-236-2026-12-28-hum3-labelling-passages.toml` | The list of passages removed from the labellers' copies, and of those kept with a reason |
| `issue-236-2026-12-28-hum3-labelling-copies.txt` | SHA-256 of every file in the four working copies |

The strength ratings are in the [rating record](issue-236-2026-12-28-hum3-strength-rating.md).

## Outcome

- **No verdict changes.** Every part of the card is `Open`. No row is `Supports`, and all eleven rows against a part are `Weak`.
- **Agreement.** The two labellers gave the same direction to 59 of 62 rows (95.2%).

| Matrix | Rows | Same direction | Cohen's kappa | Rows both read as favouring the part: agreed | All other rows: agreed |
| --- | --- | --- | --- | --- | --- |
| Premise | 13 | 12 (92.3%) | 0.874 | 7 of 7 | 5 of 6 |
| Mechanism | 23 | 21 (91.3%) | 0.465 | 7 of 9 | 14 of 14 |
| Remedy: AI tools | 10 | 10 (100%) | 1.000 | 2 of 2 | 8 of 8 |
| Remedy: AI-written prose | 3 | 3 (100%) | 1.000 | none | 3 of 3 |
| Occurrence | 13 | 13 (100%) | 1.000 | 3 of 3 | 10 of 10 |
| All | 62 | 59 (95.2%) | | 19 of 21 | 40 of 41 |

The columns on favouring rows use section 3 of each report, where a labeller says which way a source's results point whatever the label. A row that one labeller read as favouring and the other as mixed is among the other rows.

- **Labels now.** Premise: 4 `Consistent` (each blocked by `neighbour`, ALT-3 and ALT-5), 2 `Weakens`, 7 `Not informative`. Mechanism: 1 `Consistent` (blocked by ALT-1, ALT-5 and REV-1), 22 `Not informative`. AI tools: 1 `Consistent` (blocked by `neighbour` and ALT-6b), 7 `Weakens`, 2 `Not informative`, one of them `null-imprecise`. Prose: 2 `Weakens`, 1 `Not informative` (`null-imprecise`). Occurrence: 1 `Consistent` (blocked by the four measurement rivals), 12 `Not informative`.

## Every row whose label changed

| Row | Label until now | Label now | Given by | Named results |
| --- | --- | --- | --- | --- |
| P-2026-04, premise | `Consistent` (`neighbour, ALT-3, ALT-5`) | `Not informative` (`mixed-results`) | tie-break (B), then resolved so | Each against firms that had not yet adopted: merge time +1.99 days after agent adoption (Fig. 7A) and pull requests opened +1.73 per worker (Fig. 3F); merge time −30.0% and −24.3% (App. Fig. A21), −22.5% and −25.4% (App. Fig. A27) in subgroups after assistant adoption |
| P-2026-34, premise | `Not informative` (`mixed-results`) | `Weakens` | both | Commits per repository-month 19.2 to 7.7 (§IV-B1) |
| P-2026-41, premise | `Not informative` (`no-exposure`) | `Not informative` (`no-measure`) | both | No measure of the outcome or of a named neighbour |
| P-2026-12, mechanism | `Not informative` (`no-exposure`) | `Consistent` (`ALT-1, ALT-5, REV-1`) | both | Any human review 89% to 68% of pull requests, automated review about 19% to about 84% (§IV-C, p. 9); load per reviewer about 2.0× |
| P-2026-40, mechanism | `Not informative` (`no-measure`) | `Not informative` (`no-exposure`) | both | Correct answers by source of the comments; no volume per person |
| P-2026-12, remedy: AI tools | `Not informative` (`no-exposure`) | `Weakens` | both | 90th-percentile cycle time with substantive review about 73 against about 63 hours (Suppl. C-D, p. 15) |
| P-2026-31, remedy: AI tools | `Not informative` (`mixed-results`) | `Weakens` | both | Bot pull requests with the AI reviewer merged later, hazard ratio 0.785 (Table 5) |
| P-2026-13, remedy: AI-written prose | `Weakens` | `Not informative` (`null-imprecise`) | both | Accuracy with a comment against none, p > 0.1, no estimate (§6.2) |

"Label until now" for the remedy rows is their label in the single remedy matrix, which the approved division replaces. All other rows keep direction and reason. The rows of the remedy that keep `Weakens` now rest on both labellers; on 2026-12-26 five of them rested on one.

**Rows that the independent reviewer has to confirm** (*After a rule change*): P-2026-13, which leaves `Weakens`, and P-2026-12 in the mechanism, which moves to `Consistent`. Both are confirmed (*Resolutions*, below).

## Where the labellers differ

The tie-break of *Re-labelling an existing matrix* gives the label until the independent reviewer or the maintainer resolves the row.

| Row | A (`claude-sonnet-5-6`) | B (`claude-opus-5-6`) | In the matrix | What the difference turns on |
| --- | --- | --- | --- | --- |
| P-2026-04, premise | `Consistent` (`neighbour, ALT-3, ALT-5`) | `Not informative` (`mixed-results`) | B's | B counts the four subgroup results on assistants against the prediction, by the rule that a detected subgroup result against is not set aside. A's report does not name them; it lists the pooled assistant estimate as a non-detection |
| P-2026-14, mechanism | `Consistent` (`neighbour, HUM-1`) | `Not informative` (`no-exposure`) | B's | Whether the longer file written with the agent (124.89 against 83.08 lines of JavaScript, the same 50 minutes) is volume that the person had to take in, or output per author |
| P-2026-38, mechanism | `Consistent` (`neighbour, HUM-1`) | `Not informative` (`no-exposure`) | B's | The same question; here no line count by condition is printed |
| P-2026-37, remedy: AI tools (reason only) | `outside-population` | `no-exposure` | B's, the first in the order of the codes and the code of the row until now | Whether use of GPT by either side of a pull request measures "an AI tool for the receiving role" |

For `outside-population` labeller A quotes the brief: "The study does not say which side used GPT. It is therefore neither a study of AI-written code arriving at reviewers nor a study of a tool given to reviewers." The condition not stated is "receivers of AI-assisted output who are given an AI tool for their own role".

If a review resolves P-2026-14 or P-2026-38 as `Consistent`, the row changes direction and is rated for strength (E6) before the matrix changes.

### Resolutions

By [independent review 1, part A](issue-236-2026-12-28-hum3-labelling-review-1-part-a.md) (`claude-sonnet-5-6`, 2026-12-28). It gives the rule sentence for each.

| Row | Resolution | What it rests on |
| --- | --- | --- |
| P-2026-13, prose | Confirmed: `Not informative` (`null-imprecise`) | No other label is open under the text |
| P-2026-12, mechanism | Confirmed: `Consistent` (`ALT-1, ALT-5, REV-1`) | A reading that the text "allows but does not force"; `no-exposure` is open too, because the checking time is not measured |
| P-2026-04, premise | Resolved: `Not informative` (`mixed-results`) | A detected subgroup result against is not set aside by a favourable pooled estimate. The original could not be opened; the intervals are those of the brief |
| P-2026-38, mechanism | Resolved: `Not informative` (`no-exposure`) | No volume by condition is printed |
| P-2026-14, mechanism | Not decided by the rule text; the tie-break stands | Whether an author's own longer file is "volume per receiver against the checking time" is not stated. For the maintainer |
| P-2026-37, AI tools, code | Not decided by the rule text; the code stands | Whether pooled use of the tool by either side measures "an AI tool for the receiving role" is not stated. For the maintainer |

No resolution changes the label that a matrix carries, so no further strength rating is needed.

**A third reading before the labels were seen.** The reviewer first gave its own direction for eleven rows: the eight whose label changed and three of those on which the labellers differ. It agreed with the matrix on five. Of the other six it gave up four on finding a result or a rule it had missed (P-2026-04 in the premise; P-2026-12, P-2026-31 and P-2026-37 in the part on AI tools), accepted one on the reading that commits per repository stand for output per author (P-2026-34), and left one undecided (P-2026-14). These rows were chosen because their labels changed or the labellers differed on them; they are not a sample, and one first reading says nothing about the other rows.

## The occurrence row with the direct measure

P-2026-12 is the only row with the direct measure. Both labellers answered for each measurement rival; the locators are in its brief.

| Rival | Applies | What the brief records | Removed? Both labellers |
| --- | --- | --- | --- |
| `definition-change` | Yes | The code applies the same statements to every month (*Rules in the two periods*), but "The code cannot show whether the flags treat the two periods alike", and no reviewer count is given for either period (*Counts and units*) | No |
| `sample-change` | Yes | Volume and pool are company-wide; no number of reviewers is given for any month, and "Neither computation restricts the series to developers, reviewers or repositories present in both periods" (*Counts and units*) | No |
| `denominator-undefined` | Yes | The paper has only "developers acting as reviewers"; the code has two computations of the pool, which differ (*The reviewer pool and the load ratio*), and which one gave the printed numbers is not shown for certain (*Which computation gives the printed numbers*) | No |
| `selective-reporting` | Yes | The original and the code were checked; no dated plan is named, and the ratio is given for one pair of periods although the data begin in January 2024 (*Periods, baselines and measures reported*) | No |

Both labellers also answered for the inset of Figure 7, a neighbour result in the same firm. It does not decide the label. The pre-registration record asks for the counts in both periods in addition to what rule 5 asks; no count is published. The size of the change named on 2026-12-28 (one tenth) changed no label: the ratio of P-2026-12 is above it, and P-2026-31 (1.104) and P-2025-03 (1.065) are `no-exposure` whatever their size.

## How it was run

- **Copies.** `tools/labelling_copies.py` at `6a3cace` made the copies of 31 files (29 briefs and the two pre-registration records) from the filed list: 128 listed passages and 29 sections, 170 removals in all. The tool writes nothing while a label word outside the fields is unaccounted for; 55 such words were kept with a written reason, and 15 stand in fields of the records. SHA-256 of the list: `1f5ffb7f…7f42b63`; of the tool: `0204e9d8…9185a55`. Each working copy also held `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, the rules, the role file with its skill, `evidence/README.md` and an extract of the source registry with the identity and state of each source.
- **Runs.** Eight sessions of the `strength-rater` role with its labelling task: labeller A on `claude-sonnet-5-6` and labeller B on `claude-opus-5-6`, one session each for the premise, the mechanism, the two remedy parts together and the occurrence part, each in its own read-only directory. Neither saw the other's report, the card or a matrix.
- **Task texts.** They name the fields of the records and have the labeller quote them; they do not put a field, a rival or what a rival predicts into other words. They do not name the result a row relies on, and they do not say what labels are expected.
- **Comparison.** `python3 tools/rating_compare.py <A> <B> --direction`, once for each matrix. The tool reads the first table of a file, so the tables of the two remedy parts were put in files of their own. A second script checked that every matrix row carries the label the comparison gives and listed every change against `6a3cace`; the table above is that list.

## Limits

1. **The labellers could still see something of earlier judgments.** Section 5 of each report lists the places. Among them: interpretation sections of briefs that say how a source relates to a part of HUM-3; the statement that the E3 cap applies to a source, which bears on strength; the record's list of which rows go to which remedy part and that they had been labelled in two rounds; and, in the occurrence record, that a rule once showed this part with the verdict `Provisional support`. No report says that a label was seen for a row it was labelling.
2. **What the removal cost.** Three facts of sources stood only or mostly in removed passages and were not before the labellers: in P-2026-40 that the authors' pipeline runs in less than a minute for each 100 lines of code (§6.2); in P-2026-41 that reviewers mostly commented on the places that the provided review had commented on (p. 7); and part of the split of reviewers in P-2026-35 (p. 4). None is a result on an outcome or a named neighbour.
3. **Two sentences of the pre-registration records.** One sentence of the record of the causal parts was removed, although it states no label, because it steers a reading: "Read as a place, the word alone would keep both studies out of this neighbour." One of the occurrence record, on what the card has to state about the AI-use indicator, was kept with a reason.
4. **The labelling models had a part in the material.** `claude-opus-5-6` (labeller B) wrote or rewrote several of the briefs, among them P-2026-12 and P-2026-37 to P-2026-42, filed the entry on the division of the remedy part, wrote the other entries of 2026-12-28 in both records and the present rule wording, and is the calling session's model. `claude-sonnet-5-6` (labeller A) reviewed several of these briefs in other sessions, and other sessions of it are the independent reviewer of this change. All models are of the Claude family; this is not a model-diversity check.
5. **One labeller looked outside its directory.** The report of labeller B on the mechanism says that it listed the file names in the directory of the task texts once and opened only its own task. The names show that parallel tasks exist, and no label.
6. **The labels rest on briefs.** No original was opened. The subgroup intervals in P-2026-04 were read off plots by the brief's author.
7. **Neighbours and parts are `post hoc`**, as each matrix says on its pre-registration line.

## What was found about the method

These are findings and not changes. No rule or field was changed after the labels were seen.

1. **The mechanism can hardly be tested as it is registered.** Its exposure has two terms, the volume per receiver and the checking time available to that receiver. No registered source measures the second. Both labellers let the first stand for the exposure in P-2026-12, on the rule that how well an exposure is measured is a matter of strength, and both say that on a strict reading all 23 rows are `no-exposure`.
2. **One named neighbour can hardly ever count.** The mechanism names "understanding after AI-assisted work without a volume measure" as a neighbour, and the rules ask for the exposure, which is a volume, before any label with a direction. This is where the labellers differ on P-2026-14 and P-2026-38.
3. **`Weakens` or `Contradicts`.** The rules give no criterion between the two for a causal part. Both labellers used `Weakens` throughout and said so.
4. **The registered comparator is in no definition.** `Consistent` asks for a result, the exposure and the population; a contrary result asks for the exposure in one of the conditions compared. Neither asks that the comparison be the record's own. This bears on P-2026-35 in the premise (early against late reviews, all of agent pull requests) and on P-2026-12 in the AI-tools part (before against after a rollout in which much else changed).
5. **Favourable and contrary results are treated unlike by population.** A favourable result from a setting that the brief does not place drops out, and a contrary one stays. The rules say so on purpose. In the AI-tools part six of the seven contrary rows come from such settings, and P-2026-31 is `Weakens` for this reason and not mixed.
6. **Many subgroup intervals.** A detected subgroup result against the prediction counts, and no rule speaks of the number of subgroups examined where the source makes no correction. P-2026-04 rests on this.
7. **Smaller gaps.** An untested unfavourable figure beside a tested favourable one of the same contrast (P-2026-04, adopters' own merge time); which direction of elapsed time is favourable for volume or for the mechanism; whether `neighbour` is named in an occurrence row that also has the direct measure; how fit is judged where a source measures one component of a compound outcome, or measures it in another unit (P-2026-12, P-2026-42); "judgement task", which the record does not define (P-2026-39, P-2026-40); and whether a count per repository may stand for output per author, a named neighbour, on which P-2026-34 in the premise rests (the last point is from the independent review).

## Questions for the maintainer

None of them blocks this change, and none is needed to read the labels. The fourth and fifth come from the independent review.

1. Should the mechanism keep an exposure with two terms? As registered, it is tested by no source we have, and P-2026-12 counts only on a lenient reading (findings 1 and 2).
2. Should the rules say when a contrary result needs the registered comparator, or a comparison that isolates the exposure (finding 4)?
3. Should the rules limit what one subgroup among many can do (finding 6)?
4. Is the longer file that a person writes with AI a higher volume for that person as its receiver (P-2026-14 in the mechanism)? If yes, the row can become consistent with the mechanism, blocked by `neighbour` and HUM-1, after a strength rating; the verdict stays `Open`.
5. Does use of a tool by either side of a review, not told apart, measure a tool for the receiving role (P-2026-37)? Only the code of the row depends on it.

The other gaps are for the next proposal of rule changes.
