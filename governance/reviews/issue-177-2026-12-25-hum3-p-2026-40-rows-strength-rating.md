# Issue #177 (HUM-3): blind double rating of the two rows for P-2026-40 (2026-12-25)

Owning issue: [#177](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/177), AC-6. Rule: `governance/hypothesis-evaluation.md`, *Derived verdicts*, E6, with the *Source strength rubric* and the E3 caps. This record covers the two (Source ID, part) pairs proposed as new rows of the HUM-3 matrices after the final verification of P-2026-40: one for the mechanism and one for the remedy. The rows already in the matrices are not rated again; their ratings of record are the records of [2026-12-17](issue-177-2026-12-17-hum3-strength-rating.md) and [2026-12-25](issue-177-2026-12-25-hum3-matrix-update-strength-rating.md).

The rows' author is claude-fable-5-2. Fable is the `strength-rater` role's alternate model, so, as `research/models.yaml` prescribes, `opus` took its place: rater A is the role's default model (claude-sonnet-5-6) and rater B is claude-opus-5-6. Neither authored the rows.

## Materials and blindness

- Each rater worked in a clean detached checkout of `main` at `933166e` (after PR #230), which has the HUM-3 matrices without the two rows. The raters were told not to open `research/hypotheses/`, `report/`, `governance/reviews/`, `governance/memory.md`, `CHANGELOG.md` or `governance/repository-intelligence/`.
- The criteria were given as the same copy of the three parts of the [pre-registration record of 2026-12-17](issue-177-2026-12-17-hum3-preregistration.md) that the rating of 2026-12-25 used, without its lists of sources and with a note that the lists of neighbouring measures and the expected test type were written after the results of the sources then registered were known.
- The raters read the brief itself at `933166e`, whole, not a sanitized copy. It has a `## Source strength` checklist with a class, marks and a count per named result.
- The raters were told to take every concern mark from the checklist as written, to count a blank item as `Major concern`, to apply the rubric's *Concerns* rules to what a source does not state, to use the class, marks and count of the result named for the pair, and to apply the E3 caps on the facts the brief gives.
- One session per rater. The tables below are verbatim, followed by each session's statement, verbatim. From each statement the session's table and a repeated model-ID line after it are left out, because the table is given above it.

**Results named for the pairs** (the author's statement of which result of the source each row relies on):

- `P-2026-40 | HUM-3 mechanism`: study 2, time taken with the pipeline's comments against human-written comments and against plain ChatGPT comments (no difference detected; p = 0.15 and p = 0.83).
- `P-2026-40 | HUM-3 remedy`: study 2, correct answers with the pipeline's comments against human-written comments (overall and by task), and time against human-written comments.

## Limits

- The brief carries its own provisional direction judgments for HUM-3 (`Cannot distinguish (indirect)` for the mechanism and for remedy 3) and said at `933166e` that the card had no matrix row for the source. The raters read the brief whole, so they saw these. The brief gives no strength for a HUM-3 pair.
- Rater B runs on claude-opus-5-6, the model that wrote the brief's findings and its checklist marks (another session). It did not write the rows. Rater B's statement discloses this.
- Both raters read `governance/hypothesis-evaluation.md` only in the sections named, and `evidence/SOURCES.md` only for the row in scope; rater A's search showed the whole row, including `Current use` (stated below).
- The mechanism pair names a result with two comparators that have different counts of major concerns in the checklist (one against human-written comments, two against plain ChatGPT comments). Both raters name both counts; either gives the same value.
- Both raters are Claude-family models.

## Rater A (`strength-rater`, claude-sonnet-5-6)

| Source ID | Hypothesis | Strength | Reason |
| --- | --- | --- | --- |
| P-2026-40 | HUM-3 mechanism | Weak | Randomised (against plain ChatGPT, only within trial 2); major concerns: one against human comments (selection), two against plain ChatGPT (selection, confounding); indirect fit (time per task with no volume per receiver, no checking-time response scaled to volume, no later understanding or detection); rule 3 (rule 2 fails on fit, and its "would be Strong" clause fails on the major concern and p-value-only uncertainty); no E3 cap (university authors, recruited participants, public code). |
| P-2026-40 | HUM-3 remedy | Weak | Randomised, correct answers (overall and by task) and time against human comments; one major concern (selection); indirect fit (the named neighbour, accuracy or time in a laboratory task, with no later understanding or detection, total effort or unchanged AI-assisted workflow as comparator); rule 3 (rule 2 fails on fit, and its "would be Strong" clause fails on the selection concern and on p-value and Cohen's d without an interval or standard error); no E3 cap. |

Statement of rater A's session, verbatim.

> Model ID: `claude-sonnet-5-6`. This is not the rows' author model (`claude-fable-5-2`), so I proceeded.
>
> **What I read in full** (from `/tmp/rt177r1` at `933166e`, unless another path is given):
> - `/tmp/rt177r1/AGENTS.md`
> - `/tmp/rt177r1/DOCTRINE.md`
> - `/tmp/rt177r1/GLOSSARY.md`
> - `/tmp/rt177r1/.claude/agents/strength-rater.md`
> - `/tmp/rt177r1/.claude/skills/validator-pitfalls/SKILL.md`
> - `/tmp/rt177r1/evidence/README.md`
> - `/tmp/s177m/prereg.md`
> - `/tmp/rt177r1/evidence/primary/2024-grandel-comcat-documentation-comprehension.md`, including its source strength checklist
>
> **Read in part:**
> - In `/tmp/rt177r1/governance/hypothesis-evaluation.md`, lines 454 to 713: the whole source strength rubric (with *Concerns*, *Several results* and *Caps*) and *Derived verdicts*, which contains E3 and E6. I also listed the file's headings.
> - In `/tmp/rt177r1/evidence/SOURCES.md`, only the P-2026-40 row.
>
> **Blindness notes:**
> - The registry search returned the whole row, including its `Current use` column. I did not use that column.
> - The brief, read whole as instructed, contains its own provisional judgments on HUM-3 and states that the card had no matrix row for this source. I did not use those judgments to set strength.
> - I opened none of the excluded files.
>
> There was nothing I needed and could not read. I did not open the original paper; marks and facts come from the brief. I edited, committed and posted nothing.

## Rater B (`strength-rater`, claude-opus-5-6)

| Source ID | Hypothesis | Strength | Reason |
| --- | --- | --- | --- |
| P-2026-40 | HUM-3 mechanism | Weak | Design: randomised (time against human comments, two trials pooled; time against plain ChatGPT, within trial 2). Major concerns: one against human comments (selection), two against plain ChatGPT (selection, confounding). Precision is a minor concern: p-value only (0.15 and 0.83), no estimate, interval or standard error, so not reported uncertainty for rule 1. Fit: indirect; volume per receiver did not vary, and time was compared between kinds of comments, with no later understanding or detection measured. Rule 3 (everything else): rule 1 fails on major concerns, uncertainty and fit; rule 2 fails because fit is not direct and the "would be Strong" clause is not met. No E3 cap: university authors, recruited participants, no vendor data. |
| P-2026-40 | HUM-3 remedy | Weak | Design: randomised (correct answers overall and by task, and time, against human comments; two trials pooled). Major concerns: one (selection). Precision is a minor concern: p-value and Cohen's d for correct answers, p-value only for time, no interval or standard error, so not reported uncertainty for rule 1. Fit: indirect; immediate accuracy and time in a laboratory task is a listed neighbour, with no later understanding, detection or total effort measured, and the comparator is other comments, not the unchanged AI-assisted workflow. Rule 3 (everything else): rule 1 fails on the major concern, uncertainty and fit; rule 2 fails because fit is not direct and the "would be Strong" clause is not met. No E3 cap: the authors built the tool, but no vendor runs the study on its own customers' or users' data. |

Statement of rater B's session, verbatim.

> Model ID: `claude-opus-5-6`. This is not the rows' author model (`claude-fable-5-2`), so I went ahead.
>
> **Read in full, from disk** (checkout `/tmp/rt177r2`, HEAD `933166eeb4429cbf6e952d10a66e70042ccb7f0c`):
> - `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`
> - `.claude/agents/strength-rater.md`, `.claude/skills/validator-pitfalls/SKILL.md`
> - `evidence/README.md`
> - `/tmp/s177m/prereg.md`
> - `evidence/primary/2024-grandel-comcat-documentation-comprehension.md`, including its `## Source strength` checklist
>
> **Read in part, as instructed:**
> - `governance/hypothesis-evaluation.md`: lines 454 to 713, which hold *Source strength rubric* (with *Concerns*, *Several results* and *Caps*) and *Derived verdicts* (E1 to E8). I also listed the file's headings.
> - `evidence/SOURCES.md`: the P-2026-40 row only, cut to the identity, state and date columns. `Can support` and `Current use` were not displayed for it. A search for column headings also showed the table header lines.
>
> Nothing I was told to read was unreadable. I opened none of the forbidden files and saw neither the other rater's table nor any matrix value.
>
> **Points that bear on independence:**
> - The brief says its primary agent was `claude-opus-5-6`, my model. The rows' author is a different model, so the stop condition did not apply. However, the checklist marks I used, as the rules require, were written by the same model that is rating here.
> - The brief contains its own HUM-3 judgments ("Cannot distinguish (indirect)" for the mechanism and for remedy 3) and says there is no matrix row yet. Reading the brief whole made these visible. They are not strength values, and I judged fit from the pre-registration criteria.
> - I made no edits, commits, pushes or comments.

## Agreement

`python3 tools/rating_compare.py` on the two tables: rated by both 2; agreed 2 (100.0%); Cohen's kappa undefined (both raters gave one value to every pair). There is no disagreement to resolve. Both pairs are `Weak` from both raters, by rule 3: the fit is indirect, and rule 2's indirect-fit clause is not met because of the major concern (selection) and because uncertainty is reported without an interval or standard error (p-values and Cohen's d for correct answers, p-values only for time).

## Caps (E3)

Both raters find that no E3 cap applies on the brief's facts: the authors are at universities and built the tool they evaluate, the participants were recruited, and no vendor runs the study on its own customers' or users' data. The value is `Weak` by derivation in any case.
