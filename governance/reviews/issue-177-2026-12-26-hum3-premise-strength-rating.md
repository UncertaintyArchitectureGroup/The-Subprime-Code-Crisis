# Issue #177 (HUM-3): double rating of the P-2026-12 premise row after its direction changed (2026-12-26)

Owning issue: [#177](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/177), AC-8. Rule: `governance/hypothesis-evaluation.md`, *Derived verdicts*, E6, with the *Source strength rubric* and the E3 caps. This record covers one (Source ID, part) pair, `P-2026-12 | HUM-3 premise`, whose direction changes from `Supports` to `Cannot distinguish` in this change. [Independent review 1](issue-177-2026-12-26-hum3-premise-open-review-1.md) found (M1) that E6 applies to a row whose direction changes and asked for this rating.

The row's author is claude-fable-5-2. As in the ratings of 2026-12-25, rater A is the `strength-rater` role's default model (claude-sonnet-5-6) and rater B is claude-opus-5-6 in place of the alternate. Neither authored the row.

## Materials

- Each rater worked in its own clean detached checkout of `main` at `9ad43ce`, and was told not to open `research/hypotheses/`, `report/`, `governance/reviews/`, `governance/work-records/`, `governance/memory.md`, `CHANGELOG.md`, `governance/repository-intelligence/` or the brief in the checkout.
- The criteria were the premise part of the [pre-registration record of 2026-12-17](issue-177-2026-12-17-hum3-preregistration.md), without its list of sources and with a note that the list of neighbouring measures and the expected test type were written after the results were known.
- The brief was given as a copy of `evidence/primary/2026-he-enterprise-2x-mandate.md` with two sections removed, as review 1 asked: *Hypothesis cards this source bears on* and *Repository locations using the source*.
- **Result named for the pair** (the author's statement): the review load per reviewer (pull-request volume 3.1× against a reviewer pool of 1.5×, about 2.0× per reviewer, April 2026 against January–April 2025) together with the median pull-request size (35 to 61 lines); the developer-level size models (Table I baseline; the models with month effects) are a second result the row's text mentions.
- One session per rater. The tables and statements below are verbatim.

## Limits: this rating was not blind

- **Both raters had seen a strength and a direction for this pair before rating.** Each rater reports that the context copied into its session at spawn held the outside reviewer's answer, which agrees with `Weak` for this row and argues for `Cannot distinguish`. The author did not give them this text and has no way in this session to start a rater without it. Both raters say so and say the rating should not be counted as blind. E6's blindness is therefore **not met**; what this record shows is that two models other than the author's, applying the checklist and the rubric, each derive `Weak`, and each notes that the value follows from the two major concerns whatever the fit.
- Whether a rating from a session without that context is needed is for the maintainer. The strength does not affect the derived verdict here: a `Cannot distinguish` row counts for nothing under E1 at any strength.
- The brief copy's history sections give directions and strengths of this source's rows for other hypotheses (COD-1, COD-2, REV-1, REV-2), and say that the source has a HUM-3 matrix row, without direction or strength.
- Rater B runs on claude-opus-5-6, the model that rewrote this brief and its checklist from arXiv v4 (another session). It did not write the row. Rater B's statement discloses this.
- Both raters are Claude-family models.

## Rater A (`strength-rater`, claude-sonnet-5-6)

| Source ID | Hypothesis | Strength | Reason |
|---|---|---|---|
| P-2026-12 | HUM-3 premise | Weak | Descriptive time series (load per reviewer about 2.0x; median PR size 35 to 61 lines) with two major concerns (confounding, precision); fit is neighbouring (change count per reviewer and change size reported separately, never combined into new content per reviewer), so rule 3 applies; E3 cap does not apply (university authors and one independent researcher on data one firm shared about its own staff, not a vendor's customer or user data). |

Statement of rater A's session, verbatim (the table above is left out).

> **Model ID:** `claude-sonnet-5-6`. This is not the author model (`claude-fable-5-2`).
>
> **Derivation notes**
> - **Named result:** the other marks for it are Selection, Measurement, Conflict of interest and Transparency, all `Minor concern`. Grey-literature items are not applicable.
> - **Fit:** `Weak` follows even if fit were judged direct, because the descriptive result has two major concerns.
> - **Second result (developer-level size models):**
>   - Both versions (the Table I baseline and the month-effects models) are quasi-experimental with no major concern.
>   - Their fit is neighbouring: size per PR or lines per developer, not content per receiver.
>   - They report only significance marks or p-values, with no interval or standard error. The rubric's "Precision" rule therefore keeps them out of the "Strong but indirect fit" clause of rule 2, and they also derive `Weak`.
>   - The two named results give the same value, so "Several results" changes nothing.
>
> **Blindness notes (independence is compromised; please weigh this rating accordingly)**
> - **Injected context:** before I read the task, my context contained background copied from the coordinator session, in an earlier model's review of five claims.
>   - It stated that `Weak` applies to this source's results under rubric rule 3, citing the descriptive design and two major concerns.
>   - It argued about direction: it proposed `Cannot distinguish` over `Supports`, and an overall verdict of `Open`.
>   - It also quoted the card's opening sentence.
> - I derived the value from the checklist and rubric as set out above, but I had already seen that answer. This should not be counted as a blind rating under E6. If blindness matters for the record, re-run it in a session without that background.
> - **Brief copy:** its history sections give directions and strengths for other pairs (COD-1, COD-2, REV-1, REV-2), none for HUM-3. It mentions that HUM-3 matrix rows exist. Its "Repository interpretation" section comments on the load figure (attribution and content per reviewer) but states no direction or strength.
>
> **Read in full**
> - From `/tmp/rt177o1`: `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, `.claude/agents/strength-rater.md`, `.claude/skills/validator-pitfalls/SKILL.md`, `evidence/README.md`.
> - `/tmp/s177h/rate/task1.txt`, `/tmp/s177h/rate/prereg-premise.md`, `/tmp/s177h/rate/brief-copy.md`.
>
> **Read in part**
> - `governance/hypothesis-evaluation.md`: the heading list, and lines 454 to the end of "Derived verdicts" (rubric, E1 to E8).
> - `evidence/SOURCES.md`: the start of the P-2026-12 row (identity and state) and the table header lines.
>
> **Start-of-work:** I worked as `strength-rater`, read-only, on a detached checkout at `9ad43ce` with a clean status. I did not read the handoff file (`governance/memory.md`), as the task forbids it. I edited, committed and posted nothing, and opened none of the forbidden paths.

## Rater B (`strength-rater`, claude-opus-5-6)

| Source ID | Hypothesis | Strength | Reason |
| --- | --- | --- | --- |
| P-2026-12 | HUM-3 premise | Weak | Descriptive before/after time series from one firm, no model; two major concerns (confounding, precision); indirect fit (PRs per available reviewer without their size, and median PR size without the number of receivers, are both listed neighbours, and the source does not combine them into content per receiver); rule 3; no E3 cap applies on the brief's facts, and a cap would not change the value. |

Statement of rater B's session, verbatim (the table above is left out).

> **Derivation for the named result (review load per reviewer 2.0x, with median PR size 35 to 61 lines)**
> - Design class from the checklist: descriptive time series.
> - Marks from the checklist:
>   - Major concern: confounding, precision.
>   - Minor concern: selection, measurement, conflict of interest, transparency.
>   - No item is blank.
> - Conflict of interest stays Minor under the rubric's rule. No funding or conflict statement was found, and the brief does not record a visible link to a company that sells tools of the kind studied.
> - Rule 1 fails on design, major concerns, uncertainty and fit. Rule 2 fails on design, on the count of two and on fit. Rule 3 gives `Weak`.
> - The value does not depend on the fit judgment: with direct fit, two major concerns still give `Weak`.
>
> **Second result the row mentions (developer-level size models, Table I baseline and the month-effects models)**
> - Quasi-experimental (staggered difference-in-differences), no major concerns. Precision is Minor: significance marks or p-values only, no interval or standard error.
> - Fit is indirect: size of a change without the number of receivers, or total output per author, both listed neighbours.
> - Rule 1 fails on fit and on reported uncertainty.
> - Rule 2 fails in both relevant clauses:
>   - the "at most one major concern" clause needs direct fit;
>   - the "would be `Strong` but with indirect fit" clause needs reported uncertainty, which p-values alone do not meet (#208).
> - Rule 3 gives `Weak`.
> - Under "Several results" the row takes the class and marks of the result it relies on, the first one. Both results derive `Weak`, so there is no conflict to resolve.
>
> **E3 cap:** university authors and one independent researcher analysed data shared by an anonymous firm about its own staff. The firm is a user of AI coding tools and took no part in the analysis. This is not a vendor study of its own customers or users, and the source is not among the named cap cases.
>
> **Model ID:** claude-opus-5-6. This is not the row author's model (claude-fable-5-2). The brief copy names claude-opus-5-6 as the primary agent for the v4 rewrite of this brief, so the checklist marks I applied were probably written on my own model. The task bars only the row's author model, so I continued; you may want to note this in the rating record.
>
> **Read in full**
> - /tmp/s177h/rate/task2.txt
> - /tmp/s177h/rate/prereg-premise.md
> - /tmp/s177h/rate/brief-copy.md
> - In /tmp/rt177o2 (HEAD confirmed at 9ad43ce5fd36cb0ece506bf68229582d97875906):
>   - AGENTS.md
>   - DOCTRINE.md
>   - GLOSSARY.md
>   - .claude/agents/strength-rater.md
>   - .claude/skills/validator-pitfalls/SKILL.md
>   - evidence/README.md
>
> **Read in part**
> - /tmp/rt177o2/governance/hypothesis-evaluation.md: "Source strength rubric" and "Derived verdicts" in full, plus the list of section headings.
> - /tmp/rt177o2/evidence/SOURCES.md: identity and state columns of the P-2026-12 row only (arXiv v4, preprint; Reviewed brief; Verified; 2026-12-25), plus the table header lines. "Can support" and "Current use" were cut from the output.
>
> I opened none of the files the task prohibits and edited nothing.
>
> **Blindness notes: this rating was not fully blind**
> 1. **Material exposure.** The context copied into my session at spawn, before I read the task, held another model's (labelled GPT-6) review of HUM-3 claims.
>    - For this source and part it agreed with a `Weak` strength, citing "descriptive; two (confounding, precision)" and rule 3.
>    - It indicated that the current row direction is `Supports`, and argued for `Cannot distinguish`.
>    - It discussed the verdict (`Provisional support` against `Open`) and the certainty (`Very low`).
>    - I did not use it. The value above follows mechanically from the checklist and the rubric, but I cannot claim I had not seen a strength and a direction for this pair. You should decide whether E6 needs a repeat rating from a session without that context.
> 2. **Brief copy, history section (2026-11-30).** It still lists directions and strengths of this source's rows for other hypotheses (COD-1, COD-2, REV-1, REV-2). It states none for HUM-3.
> 3. **Brief copy, elsewhere.** It says the source has a HUM-3 matrix row, without giving direction or strength. Its "Repository interpretation" and "What the source does not establish" sections comment on how the load figure should be read, also without a direction or strength for this pair.

## Comparison

`python3 tools/rating_compare.py` on the two tables:

```
Rated by both: 1; agreed: 1 (100.0%)
Cohen's kappa: undefined
```

Both raters give `Weak`. The matrix carries `Weak`, unchanged. No resolution was needed.
