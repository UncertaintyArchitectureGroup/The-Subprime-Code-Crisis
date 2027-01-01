# Issue #236 (step 6): the matrix of TST-2 labelled again under the current rules, with three new rows (2026-12-31)

Owning issue: [#236](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236), step 6. Rules: `governance/hypothesis-evaluation.md` at `f419bf5` (*Consistent and Not informative*, *Re-labelling an existing matrix*, *Coherence line*, *What a brief leaves out*). Pre-registration record: [TST-2](issue-236-2026-12-31-tst2-preregistration.md), approved by the maintainer on 2026-12-31 at 20:08 UTC, before any row was labelled under it. Calling session: `claude-opus-5-6` (hypothesis-steward role). The three rows that existed are by `claude-opus-5-5` (#181, 2026-12-15).

TST-2 says that independent oracles, diverse or adversarial checks and suitable automation improve assurance per total effort.

This record has three more files, all of them part of it:

| File | Content |
| --- | --- |
| [labelling reports](issue-236-2026-12-31-tst2-labelling-reports.md) | Both reports as the sessions wrote them, and the task text |
| `issue-236-2026-12-31-tst2-labelling-passages.toml` | The list of passages removed from the labellers' copies, and of those kept with a reason |
| `issue-236-2026-12-31-tst2-labelling-copies.txt` | SHA-256 of every file in the working copies |

The strength ratings are in the [rating record](issue-236-2026-12-31-tst2-strength-rating.md).

## Outcome

- **The verdict changes.** By these labels TST-2 goes from `Provisional support` at `Very low` certainty to **`Open`**. No row is `Supports`.
- **Labels now**, 6 rows: 1 `Consistent` (blocked by `neighbour` and ALT-5), 5 `Not informative`: 2 `mixed-results`, 2 `no-exposure`, 1 `null-imprecise`. No row is `Weakens` or `Contradicts`.
- **Agreement.** Both labellers gave every row the same direction and the same reason.

| Rows | Same direction | Same reason | Cohen's kappa (direction) | Rows both read as favouring TST-2: agreed | All other rows: agreed |
| --- | --- | --- | --- | --- | --- |
| 6 | 6 | 6 | 1.000 | 1 of 1 | 5 of 5 |

The columns on favouring rows use section 4 of each report. Both labellers read P-2026-33 as favouring TST-2. They read P-2026-09 and P-2026-18 as pointing both ways. P-2026-07 is mixed for labeller A and does not favour, on balance, for labeller B.

## Every row

| Row | Label until now | Label now | Named results |
| --- | --- | --- | --- |
| P-2026-07 | `Supports` | `Not informative` (`mixed-results`) | False alarms removed, guarded by recall against the 90% that the firm requires (§5.1.1). Two of 28 variants reach it: chain-of-thought prompting with Claude (recall .94) and with DeepSeek (.90), which remove 25% and 24% of the false alarms (the labellers of the first run had only the range over the four models, 24–40%). The other 26 are below it, all eight of the hybrid techniques among them (recall .65–.88, false alarms removed 84–98%) (Tables 2 and 3) |
| P-2026-09 | `Cannot distinguish` | `Not informative` (`mixed-results`) | Validation issues per 100 tasks against 8.03 in the baseline: V2 8.17, V3 4.19, V4 2.09, no test (Table 3) |
| P-2026-13 | `Cannot distinguish` | `Not informative` (`no-exposure`) | Accuracy of judging a generated check with a comment against without one: no difference detected (p > 0.1; §6.2). The comment explains the check; it is none of the three elements |
| P-2026-18 | no row | `Not informative` (`no-exposure`) | Bugs detected 63.2% against 53.4% at five runs (p = .0352; Table 2); tokens for each detected bug +16.2% (Table 4). The contract step is a further step of the same tool, and the record counts that as neither an independent oracle nor another kind of check |
| P-2026-33 | no row | `Consistent` (`neighbour, ALT-5`) | Reverts at one third and production incidents at one fiftieth of the rate of the other diffs (Table 4). The tool takes diffs that were selected as low-risk |
| P-2026-12 | no row | `Not informative` (`null-imprecise`) | Share of pull requests that are reverts, about 3.2% to about 1.7% while automated review rose from about 19% to about 84%; no test; the source calls it stable and flat (Figure 8). Term for the months after the mandate +0.003, no mark (Table I) |

**P-2026-07 loses its `Supports`.** False alarms are a neighbouring measure, and human effort is not measured, so under the present rules the row could not be `Supports` with any level of detection. The level decides between `Consistent` and `mixed-results`: the earlier label named the lost detections beside the false alarms, and the approved record says that where the source states the level that it requires, that level decides. The maintainer had been asked about this case and answered that they think it is not a success.

**Three rows are new.** The record names the three sources as known without a row. The brief of P-2026-18 has had a judgment for TST-2, `Supports (weak; detection only)`, and the matrix had no row for it.

## What needs the independent reviewer's confirmation

- P-2026-33 as `Consistent`, the only favourable row, and the list of its reasons. Both labellers considered ALT-6b and left it out, because it does not itself predict lower rates of reverts and incidents. Labeller B adds that ALT-6b would be listed if every rival that a result leaves standing counted.
- P-2026-07, which loses `Supports`.
- P-2026-12: `null-imprecise` or `no-exposure`. The measured series counts review events of any bot, and the record sends a tool that only comments to REV-2. Both labellers took automation of checking as measured, because the source reports that automation replaced part of human review and that a tool approved pull requests, and because how well an exposure is measured is a matter of strength. `Consistent` was the other label that both considered, from the fall read off Figure 8.
- P-2026-09: `mixed-results` rests on V2 (8.17 against 8.03) and, for labeller A, also on V1 (8.63). Without V2 as a case of automated checking, labeller B's reading leaves only favourable results, and the row would be `Consistent` (`neighbour`, ALT-5); under labeller A's reading of V1 it stays `mixed-results`.

## Where the labellers differ inside the same label

- **V1 of P-2026-09.** Labeller A reads it as against (8.63 against 8.03). Labeller B gives it no direction, because V1 is not shown to have more of any element than the baseline. The code is `mixed-results` either way.
- **P-2026-18.** Labeller A reads detection as favourable and cost as against and says that neither counts; labeller B gives none of the lines a direction. Both reach `no-exposure`.

## Before the labels: the look for what the briefs leave out

Three sessions that had seen no label compared the briefs of the six sources with their originals before the labelling ([implementation record](issue-236-2026-12-31-tst2-rev1-look-implementation.md)). Its findings were entered in the briefs first. All six originals could be opened. After the labelling, a check of the card's new texts against the originals led to two more rows in the briefs: the false alarms removed and the precision of the two variants of P-2026-07 whose recall reaches 90% (25% and 24%; .29 and .28), and a sentence of the authors of P-2026-12 that shares of reverts are diluted as the number of pull requests grows. The labellers had the range of the first (24–40%) and not the second. Neither changes a direction: the two variants still remove false alarms at the required level, and the row of P-2026-12 gives no direction.

## How it was run

- **Copies.** `tools/labelling_copies.py` (SHA-256 `0204e9d8…9185a55`) made the copies of 7 files, six briefs and the pre-registration record, at `f419bf5` from the filed list (SHA-256 `c6418ff3…7c7c452d`): 26 listed passages and 9 sections, 37 removals in all; 13 label words were kept with a written reason, 3 stand in fields of the record, and none is unaccounted for. The directory also held `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, the rules, the templates, the role file with its skill, `evidence/README.md` and an extract of the source registry with the identity and state of each source.
- **Runs.** Two sessions of the `strength-rater` role with its labelling task: labeller A on `claude-sonnet-5-6` and labeller B on `claude-opus-5-6`. Neither saw the other's report, the card or the matrix.
- **Task text.** It names the fields of the record and has the labeller quote them. It names no result that a row relies on and no expected label.
- **Comparison.** `python3 tools/rating_compare.py <A> <B> --direction`.

## Limits

1. **What the labellers could see.** The record says that the brief of P-2026-18 judges the source `Supports (weak; detection only)` for TST-2. Fields of a record are not removed, so both labellers saw it; both name it and say that they did not use it, and both gave another label. Labeller B adds that three sentences of the record are recognisably written with P-2026-18, P-2026-13 and P-2026-12 in view. Section 6 of each report lists the other places.
2. **Labeller B's model wrote the pre-registration record.** The record says of its author, `claude-opus-5-6`, that it labels no row of TST-2. The calling session read this of the session and not of the model, as for [COD-1](issue-236-2026-12-31-cod1-labelling.md): the rules bar the session that wrote the list of elements, and the models that wrote the rows. Labeller B raises the point and leaves it to the caller. Labeller B's model also enters the three new rows. Labeller A, on another model, gave the same labels.
3. **The author expected `Open`.** The draft of the record says so, in a section that is not in the approved record. The labellers were not told.
4. **The record is retrospective.** It was written with every result known, and its readings decide much: with the lost detection only named beside the result, as in the earlier label, P-2026-07 would be `Consistent`.
5. **The labels rest on briefs.**
6. **Both models are of the Claude family.** This is not a model-diversity check.

## What was found about the method

These are findings and not changes. No rule and no field was changed after the labels were seen. They go to the next proposal of rule changes. None changes a label here.

1. **Detection where the actual checking gives the truth.** In P-2026-07 the true bugs are those that the firm's reviewers confirmed, so any filter detects fewer than they do. The record does not say how relevant detection alone (N1) is read then.
2. **More checking effort without a measure of detection.** The record says that such a source gives no favourable result. It does not say whether a greater effort counts against.
3. **Failures found later (N4).** The record does not say whether the share of pull requests that are reverts counts, nor how the measure is read where the added check is part of the stage at which the failures are found (V2 and V3 of P-2026-09). More issues found there can mean better detection.
4. **Elapsed time.** The record says human time, machine time or money. It does not say whether the time that a change waits counts.
5. **A bot whose comments no person reads** is on neither side of the record's boundary towards REV-2.
6. **A rival without an ID** cannot stand in a `Reason` cell.
7. **A bundle of delivery changes** (P-2026-09): the rules do not say whether the description of a platform version measures the exposure.
