# Hypothesis cards

The hypothesis register [`report/appendices/mechanism-hypotheses.md`](../../report/appendices/mechanism-hypotheses.md) is generated from this folder (#181). Edit here, never in the register, then run from the repository root:

```
python3 tools/hypothesis_register.py build    # write the register
python3 tools/hypothesis_register.py check    # is the register current?
python3 tools/hypothesis_register.py status   # one line per hypothesis
```

The repository validator fails when the register does not match these files.

## Layout

| Path | Holds |
| --- | --- |
| `register.md` | The register's skeleton: thesis, assessment contract, competing explanations, existing evidence and comparisons, node index, system model and summaries of findings, H1–H5 continuity, claim classes |
| `nodes/<NODE>.md` | One SDLC node section (for example `nodes/COD.md`): boundary and comparison, the outcomes table, shared assessment history, verdicts by function, detection metrics and intervention candidates |
| `<ID>/statement.md` | A node hypothesis's statement paragraph (INT-1 to ECO-2) |
| `<ID>/card.md` | A whole card for premise (H0-*), alternative (ALT-*) and cross-cutting (MKT-1, HUM-*, DEBT-1, BAL-1) hypotheses |
| `<ID>/matrix-<part>.md` | One evidence matrix with its assessment and record lines; `main` when the matrix has no part label |
| `<ID>/state.toml` | Where the hypothesis stands in the pipeline (below) |

An include line is exactly `<!-- include: <path relative to this folder> -->` on its own line. Inside a fenced code block it is left as text. Every `.md` file here except this README is included exactly once. Line endings are normalised to LF when the register is built.

## `state.toml`

| Key | Type | Meaning |
| --- | --- | --- |
| `id` | text | The hypothesis ID; equals the folder name |
| `kind` | text | `premise`, `alternative`, `node` or `cross-cutting` |
| `title` | text | Node name, or the card's title |
| `cluster` | text | `C1`–`C4`, or empty when the hypothesis belongs to no cluster |
| `owning_issue` | number | The issue that tests the hypothesis, when one exists |
| `stage` | text | A stage id from [`research/workflow.yaml`](../workflow.yaml), `parked`, or `not-recorded` |
| `next_action` | text | The next concrete step, or empty |
| `blocked_on` | text | What the next step waits for (a decision, a source, a review), or empty |
| `review_rounds` | number | Independent-review rounds on the current change; absent until one is recorded |

The build checks `id` against the folder, `kind` against the folder (H0-* premise, ALT-* alternative, a folder with `statement.md` node, otherwise cross-cutting) and that the ID appears in the register. `title`, `cluster` and `owning_issue` are not checked against the text: keep them in step by hand.

The workflow fields start as `not-recorded` and empty: they record state, they do not infer it. The hypothesis-steward sets them when it next works on the hypothesis. A verdict is never stored here: it lives in the matrix label and is derived by the validator.

## Pre-registration

The #181 plan listed a pre-registration file per hypothesis folder. It is not added here. Under E5 (*Derived verdicts* in `governance/hypothesis-evaluation.md`) a pre-registration record lives under `governance/reviews/`, where the validator checks its path, or is `retrospective`. Each matrix file carries the `Pre-registration` record line that points to it. Moving the records into these folders would change that canonical rule and is left to a later, separate decision.

## History

The split (#181, 2026-12-15) moved text without changing it: the generated register is identical to the register before the split, apart from one generated-file comment under the title.
