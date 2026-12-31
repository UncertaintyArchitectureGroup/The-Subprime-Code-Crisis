# Issue #236: four HUM-3 matrices and one row of REQ-1 labelled again under the rules on the exposure (2026-12-30)

Owning issue: [#236](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236). Rules: `governance/hypothesis-evaluation.md` at `41849f8`, with the two rules on the exposure and the duty on subgroups that the maintainer approved on 2026-12-29 ([implementation record](issue-236-2026-12-29-exposure-rules-implementation.md)). Pre-registration records, each with its list of elements of 2026-12-29: [causal parts of HUM-3](issue-177-2026-12-17-hum3-preregistration.md) and [REQ-1](issue-147-2026-12-16-c2-preregistration.md). Calling session: `claude-opus-5-6` (hypothesis-steward role). The rows are by `claude-fable-5-2`.

This record has six more files, all of them part of it:

| File | Content |
| --- | --- |
| [premise](issue-236-2026-12-30-hum3-exposure-labelling-premise.md), [mechanism](issue-236-2026-12-30-hum3-exposure-labelling-mechanism.md), [remedy parts](issue-236-2026-12-30-hum3-exposure-labelling-remedy.md), [REQ-1](issue-236-2026-12-30-hum3-exposure-labelling-req1.md) | Both labellers' reports as returned and the task text |
| `issue-236-2026-12-30-hum3-exposure-labelling-passages.toml` | The list of passages removed from the labellers' copies, and of those kept with a reason |
| `issue-236-2026-12-30-hum3-exposure-labelling-copies.txt` | SHA-256 of every file in the working copies |

The strength ratings are in the [rating record](issue-236-2026-12-30-hum3-exposure-strength-rating.md).

## Outcome

- **No verdict changes.** Every part of HUM-3 is `Open`, and so is REQ-1. No row is `Supports`. The eleven rows against a part of HUM-3 stand, all `Weak`.
- **Two rows change, both by both labellers.** Both go from `Consistent` to `Not informative`.
- **Agreement.** The two labellers gave the same direction to 50 of 50 rows.

| Matrix | Rows | Same direction | Same reason | Cohen's kappa (direction) | Rows both read as favouring the part: agreed | All other rows: agreed |
| --- | --- | --- | --- | --- | --- | --- |
| HUM-3 premise | 13 | 13 | 12 | 1.000 | 7 of 7 | 6 of 6 |
| HUM-3 mechanism | 23 | 23 | 23 | undefined, one value | 9 of 9 | 14 of 14 |
| HUM-3 remedy: AI tools | 10 | 10 | 10 | 1.000 | 2 of 2 | 8 of 8 |
| HUM-3 remedy: AI-written prose | 3 | 3 | 3 | 1.000 | none | 3 of 3 |
| REQ-1, P-2025-16 only | 1 | 1 | 1 | undefined, one row | none | 1 of 1 |
| All | 50 | 50 | 49 | | 18 of 18 | 32 of 32 |

The columns on favouring rows use section 4 of each report, where a labeller says which way a source's results point whatever the label. A row that one labeller read as favouring and the other as mixed is among the other rows.

- **Labels now.** Premise: 3 `Consistent` (each blocked by `neighbour`, ALT-3 and ALT-5), 2 `Weakens`, 8 `Not informative`. Mechanism: 23 `Not informative` (`no-exposure`). AI tools: 1 `Consistent` (blocked by `neighbour` and ALT-6b), 7 `Weakens`, 2 `Not informative`, one of them `null-imprecise`. Prose: 2 `Weakens`, 1 `Not informative` (`null-imprecise`). REQ-1 keeps eleven `Not informative` rows.

## Every row whose label changed

| Row | Label until now | Label now | Given by | What it turns on |
| --- | --- | --- | --- | --- |
| P-2026-35, premise | `Consistent` (`neighbour, ALT-3, ALT-5`) | `Not informative` (`no-exposure`) | both | *The conditions compared*. Median time from opening to review, 3.9 to 13.5 hours (§3.1, p. 2), compares early with late reviews of the same reviewers, and all are reviews of pull requests by AI agents |
| P-2026-12, mechanism | `Consistent` (`ALT-1, ALT-5, REV-1`) | `Not informative` (`no-exposure`) | both | *An exposure with several elements*. The source has pull requests per available reviewer (about 2.0×) and no checking time available to a reviewer |

No row leaves `Weakens` or `Contradicts`, and none moves to `Consistent` or `Supports`, so no row needs the confirmation that *After a rule change* asks of the independent reviewer. The review of this change still checks both rows.

The [proposal](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236#issuecomment-8185644381) named the effect it expected and had not tested: that these two rows would lose their direction and that P-2026-32 and P-2026-34 would keep `Weakens`. It came out so. The labellers were not given that expectation.

## Where the labellers differ

| Row | A (`claude-sonnet-5-6`) | B (`claude-opus-5-6`) | In the matrix | What the difference turns on |
| --- | --- | --- | --- | --- |
| P-2026-41, premise (reason only) | `no-measure` | `no-exposure` | A's, the first in the order of the codes and the code of the row until now | Whether logged session time is the neighbour "elapsed review or merge time" |

For P-2026-04 in the premise both gave `mixed-results`, on different contrary results. B rests it on the four subgroups of assistant adopters in which merge time fell (App. Fig. A21 and A27). A rests it on the agent adopters' own mean merge time (2.49 to 2.36 days, App. Fig. A6, untested), does not name the four subgroups, and says that on another reading of that figure the row would be `Consistent`. The card gives both. The rule on a detected subgroup result decides the code without the figure that A uses.

## The rows without a direction for lack of the exposure

- **Mechanism.** The list has two elements, both needed. Both labellers looked for each of them in every brief. The second, "the checking time available to that receiver", is in none. The first is there as a count of pull requests in P-2026-12 and P-2026-31; the card names the other sources that come near it. So this matrix has no row with a direction, for or against.
- **Premise.** The list has one element. Both labellers find it missing in P-2026-16, P-2025-03, P-2026-31, P-2026-38 and P-2026-42, and for P-2026-35 they find the periods alike in it.
- **Remedy: AI tools.** P-2026-37 pools the use by either side of a review; the list says that this does not measure the exposure.
- **REQ-1.** P-2025-16 has all three elements. What each of the other `no-exposure` rows of REQ-1 lacks is in the card, from the labelling of 2026-12-29 and the briefs; those rows were not labelled again.

## How it was run

- **Copies.** `tools/labelling_copies.py` (SHA-256 `0204e9d8…9185a55`) made the copies of 32 files, 30 briefs and the two pre-registration records, from the filed list (SHA-256 `415fb5ca…7632016`): 129 listed passages and 30 sections, 172 removals in all; 42 label words were kept with a written reason, and none is unaccounted for. The working copies were made at `41849f8`. Each also held `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, the rules, the role file with its skill, `evidence/README.md` and an extract of the source registry with the identity and state of each source.
- **Runs.** Eight sessions of the `strength-rater` role with its labelling task: labeller A on `claude-sonnet-5-6` and labeller B on `claude-opus-5-6`, one session each for the premise, the mechanism, the two remedy parts together and the row of REQ-1, each in its own read-only directory. Neither saw the other's report, the card or a matrix.
- **Task texts.** They are those of 2026-12-28 with three additions: the labeller takes the elements of the exposure one by one and quotes the brief for each; says for each comparison whether the conditions differ in the exposure; and reports on subgroups. They do not say what labels are expected.
- **Comparison.** `python3 tools/rating_compare.py <A> <B> --direction`, once for each matrix, with each table in a file of its own. A second script compared both labellers' tables with the matrices before this change; the tables above come from it.
- **How the reports were filed.** The report of labeller B on the mechanism was copied from the file in which the calling session's tool had saved it. The other seven were written into the files from the returned messages. For two of them (premise, B; remedy, A) the labeller also wrote its report to a file from its own context, and the two texts are identical. The reports of labeller A on the mechanism and of labeller B on the remedy parts are such files only, written at the request of the calling session after the report had been returned; each labeller says that every part is the exact text.

## Limits

1. **The labellers could still see something of earlier judgments.** Section 6 of each report lists the places. Among them: interpretation sections of briefs that say how a source relates to a part of HUM-3; the example sentence of the rules that has a mechanism of 23 sources as `Open`; the statement that the E3 cap applies to a source; that the rows had been labelled in earlier rounds; and in the brief of P-2025-16 the heading "Semantic quality (Table II; mixed)". No report says that a label was seen for a row it was labelling.
2. **The background of the sessions.** Each session was started with two choices of the maintainer from decision cards in its context, which allowed one more check of descriptions. They say nothing about a row. Labeller B of the REQ-1 row listed the names of the files in the directory of the task texts and opened only its own.
3. **The lists of elements were written with the results known**, by a session that knew the labels of 2026-12-28. The maintainer approved them after a request that named the rows another reading would move.
4. **The labelling models had a part in the material.** `claude-opus-5-6` (labeller B) wrote the two rules, the lists of elements and several of the briefs, and is the calling session's model. `claude-sonnet-5-6` (labeller A) reviewed several briefs and the change of the rules in other sessions, and is the model of the independent reviewer. All models are of the Claude family; this is not a model-diversity check.
5. **Labeller B on the mechanism** worked over a summary of its own notes after the seventeenth brief.
6. **The labels rest on briefs.** No original was opened for them.
7. **Neighbours and parts are `post hoc`**, as each matrix says on its pre-registration line.
8. **What the removal cost.** One fact of a source stood only in a removed passage and was not before the labellers: in P-2026-40 that the authors' pipeline runs in less than a minute for each 100 lines of code (§6.2). It is not a result on the outcome or a named neighbour. The record of 2026-12-28 names two more facts that stood mostly in removed passages, in P-2026-41 and in P-2026-35; those passages are removed here too.

## What was found about the method

These are findings and not changes. No rule or field was changed after the labels were seen. None blocks this change, and no question is put to the maintainer here; they go into the next proposal of rule changes.

1. **The mechanism has no test in the registered sources, for or against.** That is the price that the proposal named for asking for every element. One named neighbour, "understanding after AI-assisted work without a volume measure", lacks the exposure by its own words and can never give a direction.
2. **Is "recorded before outcomes are measured" a third element of the mechanism?** The rules say that a requirement that the cause be established before the outcome is an element; the approved list puts it in a sentence after the two numbered ones. It decides no label here. The lists of the next cards should number it.
3. **"Measured AI use" is not defined** for a tool that is only available (P-2025-03), for permission to use it (P-2026-38) and for a respondent's estimate that joins AI use with low quality (P-2026-16). If these counted, the rows could be mixed or consistent with the premise. Both labellers treated them alike as not measured.
4. **The very subset or the period.** *The conditions compared* does not say whether the source's measure of the exposure must be reported for the subset compared. P-2026-12 in the part on AI tools depends on it: if it must, the row is `no-exposure`, and six rows and not seven are against that part. Both labellers call it their hardest or closest row there.
5. **A tool that both roles see.** P-2026-42 counts because every treated review had the tool in the reviewer's view and the time measured is the reviewers' own. The rules do not say so.
6. **An untested unfavourable figure beside a tested favourable one** of the same contrast (P-2026-04, see above).
7. **`Weakens` or `Contradicts`.** The rules give no criterion for a causal part. Both labellers used `Weakens` throughout.
8. **Smaller gaps.** The predicted sign of some neighbours (approval rates, active checking time); whether a count per repository stands for output per author (P-2026-34); no rival for selection in the remedy part (P-2026-33); how several criteria and several models are combined within one neighbour (P-2025-16).
