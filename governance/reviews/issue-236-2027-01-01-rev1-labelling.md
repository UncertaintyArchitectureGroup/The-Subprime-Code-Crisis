# Issue #236 (step 6): both matrices of REV-1 labelled again under the current rules, with eight new rows (2027-01-01)

Owning issue: [#236](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236), step 6. Rules: `governance/hypothesis-evaluation.md` at `6f2032c` (*Consistent and Not informative*, *Re-labelling an existing matrix*, *Coherence line*, *What a brief leaves out*). Pre-registration record: [REV-1](issue-236-2026-12-31-rev1-preregistration.md), approved by the maintainer on 2026-12-31 at 20:08 UTC, before any row was labelled under it. Calling session: `claude-opus-5-6` (hypothesis-steward role). The rows that existed are by `claude-opus-5-5`.

REV-1 says that more admitted review demand without enough adaptation makes waiting or rework grow, or leaves the quality or ownership function of review less effective. Its first part, narrowed on 2026-12-12, says only that review takes longer with AI or agent adoption.

This record has four more files, all of them part of it:

| File | Content |
| --- | --- |
| [labelling reports](issue-236-2027-01-01-rev1-labelling-reports.md) | The six reports as the sessions wrote them, and the task texts |
| [settlement](issue-236-2027-01-01-rev1-labelling-settlement.md) | The reviewer's report on the row on which the labellers differed, and its task text |
| `issue-236-2027-01-01-rev1-labelling-passages.toml` | The list of passages removed from the labellers' copies, and of those kept with a reason |
| `issue-236-2027-01-01-rev1-labelling-copies.txt` | SHA-256 of every file in the working copies |

The strength ratings are in the [rating record](issue-236-2027-01-01-rev1-strength-rating.md).

## Outcome

- **One verdict changes.** By these labels the review-process component goes from `Provisional support` at `Very low` certainty to **`Open`**. The demand/capacity mechanism, with its quality and ownership consequences, stays `Open`. No row of either is `Supports`.
- **Review-process component**, 12 rows: 3 `Consistent`, 3 `Weakens` (each `Weak`), 6 `Not informative`: 2 `mixed-results`, 2 `no-exposure`, 1 `no-measure`, 1 `null-imprecise`.
- **Demand/capacity mechanism**, 17 rows: all `Not informative`, 13 `no-exposure`, 3 `no-measure`, 1 `mixed-results`.
- **Agreement.** The labellers gave 28 of 29 rows the same direction, and each of those the same reason.

| Part | Rows | Same direction | Same reason where the direction is the same | Cohen's kappa (direction) |
| --- | --- | --- | --- | --- |
| Review-process component | 12 | 11 | 11 | 0.862 |
| Demand/capacity mechanism | 17 | 17 | 17 | undefined (one value throughout) |

## The row on which they differed

**P-2026-42, review-process component.** Labeller A gave `Not informative` (`mixed-results`), labeller B `Weakens`. Both read the results alike: in the first trial the time in review is detected longer (+5.5%), and the total time to close in both trials, with the time in review in the second, is not detected and excludes a rise of one tenth. They differ on whether the first result counts. The record's population is "settings where AI or agent adoption increases admitted change, like the observed firms and enterprise". Labeller B reads the words before the comma as a condition that the brief has to show; labeller A does not take the point up.

The independent reviewer (`claude-sonnet-5-6`, the model of labeller A) opened the original and settled it: **`Weakens`**. The population field is a condition, neither the brief nor the original shows it for these trials, and "A favourable result that would leave a row `Not informative` on its own does not make the row `mixed-results`". A result against the prediction counts in any setting. The reviewer then held the other 11 rows of the part to the same reading and found that every agreed label follows. The task told the reviewer both labels, so its own first label was not blind; it says so.

## Every row: review-process component

| Row | Label until now | Label now | Named results |
| --- | --- | --- | --- |
| P-2026-04 | `Supports` | `Not informative` (`mixed-results`) | Submission to merge. Agents, month 12: +1.99 days (SE 0.64) on 3.56 (Figure 7A). Assistants, month 16: −0.44 (SE 0.35) on 3.95, which excludes a rise of one tenth (App. Figure A14A) |
| P-2026-12 | `Supports` | `Consistent` (`ALT-3, ALT-5`) | Wait for the first human review, AI-labelled against other pull requests of the same author and month: +0.112 pooled, +0.139 after the mandate (Table VI). First review to merge or close: +0.140 and +0.181 (Table IV) |
| P-2025-11 | `Supports` | `Consistent` (`neighbour, ALT-3, ALT-5`) | Median review time +91.1%, two quarters of highest against two of lowest adoption (chart 1) |
| P-2026-16 | `Supports` | `Not informative` (`mixed-results`) | Reports of longer against shorter review time: all maintainers 52% and 17%, solo maintainers 23% and 32% (Figure 1). One of six subgroups; no correction recorded |
| P-2024-03 | `Cannot distinguish` | `Not informative` (`no-exposure`) | Closure time 5 h 52 min to 8 h 20 min after a tool that reviews; one of three projects shorter |
| P-2025-03 | `Cannot distinguish` | `Not informative` (`no-measure`) | Counts, no time |
| P-2026-32 | no row | `Weakens` | Turnaround of the same reviewers 20.43 to 16.75 hours (adjusted p < 0.001); against repositories without agents −1.54 hours, adjusted p = 0.090 (Table 4) |
| P-2026-33 | no row | `Consistent` (`neighbour, ALT-3, ALT-5`) | Share reviewed within 24 hours, about 85% to about 68% (Figure 1d, read off) |
| P-2026-34 | no row | `Not informative` (`null-imprecise`) | Creation to merge: "no significant increase", no value printed |
| P-2026-35 | no row | `Not informative` (`no-exposure`) | Early against late reviews, all of agents' pull requests: 3.9 to 13.5 hours |
| P-2026-37 | no row | `Weakens` | First response about 1 hour against about 3 (Table 3); adjusted time to merge −0.4921, SE 0.0745 (Table 2) |
| P-2026-42 | no row | `Weakens` | See above |

## Every row: demand/capacity mechanism and quality/ownership consequences

| Row | Label until now | Label now | What is missing, or the named results |
| --- | --- | --- | --- |
| P-2026-12 | `Cannot distinguish` | `Not informative` (`mixed-results`) | All three elements: volume 3.1×, reviewer pool 1.5×, load 2.0×. N1: human review 89% to 68%, substantive 39% to 21%, for. N2: share of reverts about 3.2% to about 1.7%, against, no test |
| P-2026-04, P-2026-01, P-2025-11, P-2026-16, P-2025-03 | `Cannot distinguish` | `Not informative` (`no-exposure`) | Element 1 is measured, elements 2 and 3 are not |
| P-2026-33, P-2026-34 | no row | `Not informative` (`no-exposure`) | The same |
| P-2025-02 | `Weakens` | `Not informative` (`no-exposure`) | None of the three. Scoring against writing compares no two levels of demand |
| P-2026-13, P-2025-10, P-2026-09, P-2026-15, P-2026-14 | `Cannot distinguish` | `Not informative` (`no-exposure`) | None of the three |
| P-2025-12, P-2026-05, D-2025-11 | `Cannot distinguish` | `Not informative` (`no-measure`) | No measure of the outcome or of N1 to N3 |

## What needs the independent reviewer's confirmation

- P-2026-04, P-2026-12, P-2025-11 and P-2026-16, which lose `Supports`. For P-2026-04 the change rests on reading 1 of the record (each kind of tool is a result of its own) and on reading 5 (one tenth). Without the assistants the row would be `Consistent` (ALT-5) and not `Supports`.
- P-2026-32 and P-2026-37, `Weakens`. In P-2026-32 the comparison with controls does not detect the fall. In P-2026-37 the use by contributors and by reviewers is pooled; both labellers call it hard and considered `no-exposure`.
- P-2026-16: the result against the prediction is an untested subgroup, and the rules speak of a subgroup result "that the source detects".
- P-2025-02, which loses `Weakens`.
- P-2026-34 in the second part: the rise in pull requests opened is detected before against after and not in the time-series models.

## How it was run

- **Before the labels.** Sessions that had seen no label compared the briefs of the sources with their originals ([implementation record](issue-236-2026-12-31-tst2-rev1-look-implementation.md)). Its findings were entered in the briefs first. No result in a brief of these sources was changed between the labelling and this record.
- **Copies.** `tools/labelling_copies.py` (SHA-256 `0204e9d8…9185a55`) made the copies of 23 files at `6f2032c` from the filed list (SHA-256 `2d9aefdd…1c677a`): 98 listed passages and 21 sections, 130 removals in all; 29 label words were kept with a written reason, and none is unaccounted for. Each directory also held `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, the rules, the templates, the role file with its skill, `evidence/README.md` and an extract of the source registry.
- **Runs.** Six sessions of the `strength-rater` role with its labelling task: the first part, and the second in two halves, each by labeller A on `claude-sonnet-5-6` and labeller B on `claude-opus-5-6`. None saw another's report, the card or a matrix.
- **Task text.** It names the fields of the record and has the labeller quote them. It names no result that a row relies on and no expected label.
- **Comparison.** `python3 tools/rating_compare.py <A> <B> --direction`.

## Limits

1. **Labeller B's model wrote the pre-registration record**, and it wrote or rewrote the briefs of P-2026-12, P-2026-35, P-2026-37 and P-2026-42. The calling session read the sentence of the record that its author labels no row of the session and not of the model, as for [COD-1](issue-236-2026-12-31-cod1-labelling.md) and [TST-2](issue-236-2026-12-31-tst2-labelling.md). Labeller B raises the point. On the one row on which they differ, the reviewer on labeller A's model chose labeller B's label.
2. **The author expected `Open`.** The draft of the record says so, in a section that is not in the approved record. The labellers were not told.
3. **The record is retrospective.** It was written with every result known, and its readings decide much.
4. **The labels rest on briefs.** Only the original of P-2026-42 was opened for this record.
5. **What the labellers could see** is in section 6 of each report.
6. **All models are of the Claude family.** This is not a model-diversity check.

## What was found about the method

These are findings and not changes. No rule and no field was changed after the labels were seen. They go to the next proposal of rule changes. None changes a label here, except that the third decided P-2026-42.

1. **`Weakens` or `Contradicts`.** For a causal matrix the rules do not say when a contrary result is the second.
2. **An untested contrary subgroup** beside an untested favourable total (P-2026-16).
3. **The population field** can be read as a condition or as a description.
4. **Two direct times.** Reading 3 of the record does not say what follows when the time to merge and the wait for a first comment disagree.
5. **Acceptance, close and merge.** The record does not say whether a time that ends at acceptance or abandonment is the direct measure.
6. **A fix written by AI inside a review tool, and chat use by a reviewer** (P-2026-42, P-2026-37): both sentences of the record on fixes can be applied.
7. **A printed standard error.** Reading 5 counts it and says that a labeller forms no interval; it does not say who turns the one into the other.
8. **Individuals.** The record does not say whether a test of one person measures what a team can explain, change and recover.
9. **"Rework"** in the second part is not defined.
10. **A count of reviewers given in words** ("low and stable", P-2026-34): is it a measure of element 2?
11. **The pool of reviewers** in P-2026-12 is everyone with a review event in the month, so it depends in part on how much was reviewed.
12. **Controls and rivals.** The rules do not say how far statistical controls remove part of a rival.
