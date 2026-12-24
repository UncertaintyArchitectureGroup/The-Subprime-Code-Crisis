# Issue #177 AC-6, HUM-3 intake batch 3: independent review 1, part A (P-2026-39, P-2026-40)

- **Reviewer:** `claude-sonnet-5-6`, clean session, no access to the author's notes. I wrote none of this work.
- **Authors, as the files and my brief state them:** `claude-opus-5-6` (briefs) and `claude-fable-5-2` (registry, shared files, implementation record).
- **Date:** 2026-12-24. **Reviewed head:** `d5d9268` (`d5d92683c84efc36482d4f015a54885b8f4eec2b`). **Base:** `8b861aa`.
- **Worktree:** `/tmp/rv177k1`, read-only, clean at the end.
- This report carries no user authority. Statements about the maintainer's decisions are the author's and I have not verified them.

## Outcome

**Corrections required.** There are five material findings, all in the wording of the HUM-3 comparisons or in omitted qualifications. No number or quote is wrong. I found no direction that should change from `Cannot distinguish` or `Not applicable` to `Supports` or `Weakens`. No hypothesis verdict is assigned here.

## Start-of-work declaration

- **Role:** `independent-reviewer`, under role-scoped reading.
- **Issue and plan:** #177 AC-6, live plan #143. Neither thread was opened.
- **Flow:** A (add source). Both evidence review and integration audit are in scope.
- **Sources:** P-2026-39 and P-2026-40.
- **Content synchronization assessment:** required by the change, because it adds sources and reader-facing entries.
- **Substantive-change discussion:** not triggered by this review.

## Material findings (ranked)

### M1. P-2026-40: non-significant and equal results are counted in favour of a rival (ALT-6b)

`evidence/primary/2024-grandel-comcat-documentation-comprehension.md`, line 267.

"equal debugging averages and no detected time saving count for it" reads a non-significant time result, and an average with no uncertainty, as evidence that the remedy adds too little.

Present row:

> | ALT-6b (remedy adds too little) | Cannot distinguish (indirect) | The gain in short answers counts against "too little"; equal debugging averages and no detected time saving count for it. The cost of making, reading and correcting the comments is not measured, and unchanged AI-assisted practice is not the comparator. |

Replacement:

> | ALT-6b (remedy adds too little) | Cannot distinguish (indirect) | The gain in correct answers, overall and on short-answer questions, counts against "too little" at the immediate level. Code writing was higher with no difference detected (p=0.097), no difference in time was detected (p=0.17), and the debugging averages are equal with no measure of uncertainty; none of these three shows too little gain or equivalence. The cost of making, reading and correcting the comments is not measured, and unchanged AI-assisted practice is not the comparator. |

### M2. P-2026-40: the remedy 3 row reports a higher code-writing score as "Not toward one"

Same file, line 260.

Code writing was 82.22% against 66.67%. It is not significant, but it does not point away from a benefit. No reported correctness average favours the human comments, so "Results point both ways" is also too strong.

Present text, from the start of the "Why" cell to "(82.22% against 66.67%, p=0.097; page 8).":

> Results point both ways. Toward a benefit, and so against the card's expectation for prose: more correct short answers (86.46% against 72.38%, p<0.001; §V-B1, page 8) and overall (83.88% against 71.90%, p<0.001; page 7). Not toward one: the same debugging average (75.6% for both; §V-B3, page 8), no difference detected in time (p=0.17; page 10) and in code writing (82.22% against 66.67%, p=0.097; page 8).

Replacement (the rest of the cell stays):

> Toward a benefit, and so against the card's expectation for prose: more correct short answers (86.46% against 72.38%, p<0.001; §V-B1, page 8) and overall (83.88% against 71.90%, p<0.001; page 7). Code writing was also higher (82.22% against 66.67%), with no difference detected (p=0.097; page 8). No gain is shown for debugging (75.6% for both, no measure of uncertainty; §V-B3, page 8) or time (no difference detected, p=0.17, no times or direction printed; page 10). No reported correctness average favours the human comments.

### M3. P-2026-40: the brief contradicts itself on whether inline comments are "checkable"

The three statements:
- Screening item 1 (lines 391–394) says they are, so "the gain would not weaken it".
- *Source hypothesis comparison* (lines 269–277) says "it is not clear on which side of the card's line they fall".
- The remedy 3 row treats them as prose.

The implementation record gives the first reading as a reason for the direction. The card's examples of checkable representations are "tests, invariants, a stated behaviour change", and the paper does not settle the question.

(a) Brief, present text:

> 1. *Direction.* The record expects "Weakens (prediction on prose explanation)".
>    Its own field calls the representation checkable, which is the kind for which
>    the card predicts a benefit, so the gain would not weaken it. This brief
>    records `Cannot distinguish`.

Replacement:

> 1. *Direction.* The record expects "Weakens (prediction on prose explanation)".
>    Its own field calls the representation checkable against the code line by
>    line. The card's examples of a checkable representation are tests, invariants
>    and a stated behaviour change, and it is not clear on which side short inline
>    comments fall. If they are checkable, the gain does not bear on the prose
>    prediction; if they are prose, it is a gain over other prose, not over the
>    unchanged AI-assisted workflow. This brief records `Cannot distinguish`.

(b) `governance/reviews/issue-177-2026-12-24-hum3-intake-batch-3-implementation.md`, lines 116–117. Present text:

> a line-by-line checkable comment is a kind of representation for which the card itself predicts a benefit,

Replacement:

> it is not clear whether a short inline comment is a checkable representation, for which the card predicts a benefit, or prose,

### M4. P-2026-39: the authors' reply to the validity threat is left out

The brief says "The authors name the likeness of answers and explanations as a potential threat to validity". On page 8 the threat is that the answers "resembled Ivie's in length". The next sentence replies: "We note, however, that answers resembled descriptions of expressions similarly well for the the baseline and Ivie." The brief uses the likeness to discount the favourable result and omits the reply.

(a) Brief, lines 134–135. Present text:

> The authors name the likeness of answers and explanations as a potential threat to validity.

Replacement:

> The authors name as a potential threat to validity that the answers resembled Ivie's descriptions in length, and reply that answers "resembled descriptions of expressions similarly well for the the baseline and Ivie" (the doubled "the" is the paper's).

(b) Screening item 3, lines 396–398. Present text:

> and that the authors call the likeness a potential threat to validity.

Replacement:

> and that the authors raise the likeness as a potential threat to validity while noting that it held similarly for both conditions.

(c) Implementation record, lines 112–113. Present text:

> which the authors name as a threat to validity;

Replacement:

> which the authors raise as a threat to validity while noting that it held similarly for both;

### M5. P-2026-39: the remedy 3 row uses an untested count and omits the parameter results

Line 276.

"four error states against none" sits beside p<0.001 as evidence against the card's prediction, without saying that no test was reported. The other task result, closer settings on two of four parameters with no difference detected on the other two, is missing from this row. The closing clause "cannot be executed as a check" also uses a different test from the card's "can be checked against the artifact".

(a) Present text:

> Pointing against the prediction: 90.2% against 65.0% correct (p < 0.001), and four error states against none (§6.1, page 9).

Replacement:

> Pointing against the prediction: 90.2% against 65.0% correct (p < 0.001; §6.1, page 9). With weaker support: four programmers ended a task in an error state with the chat explainer and none with Ivie (no test reported; page 9), and final settings were closer to the target on two of four parameters (p = 0.004 and 0.003) with no difference detected on the other two (Appendix C, page 14; some printed values cannot be right).

(b) Present text:

> The labels are tied to code expressions, but they are prose and cannot be executed as a check.

Replacement:

> The labels are tied to code expressions but are prose, not one of the card's examples of a representation checkable against the artifact (tests, invariants, a stated behaviour change), and nobody was observed checking a label against the code.

## Non-material findings

**N1. "Each finding carries a verbatim quote" is not true of either brief.** Several P-2026-39 findings (answer speed, self-reported understanding, task load) and the P-2026-40 preference-over-human-comments finding have none.
- P-2026-39, line 26: replace "and a verbatim quote (E7," with "and, where the text allows, a verbatim quote (E7,".
- P-2026-40, line 24: replace "and a short verbatim quote (E7," with "and, where the text allows, a short verbatim quote (E7,".

**N2. P-2026-39, lines 207–211: the derived p-value rests on an unstated assumption.** Holm's multiplier depends on a result's rank in its family, and the family is not stated. My recomputation at 28–30 degrees of freedom reproduces 0.14 and 0.011 with a factor of 3. Replace the bullet with:

> - Uncorrected p for gaze time: if the test had about 30 denominator degrees of
>   freedom (not printed) and Holm's multiplier for it was 3 (the corrected family
>   is not stated, and the multiplier depends on rank in it), F = 4.25 gives p of
>   about 0.048 and the printed 0.14; the same multiplier turns F = 9.82 into the
>   printed 0.011. On that reading the correction decides whether the gaze result
>   crosses the 0.05 threshold. This is an inference from two printed values.

**N3. P-2026-39, *Source strength*: two facts are missing.**
- Selection (line 305): after "how many declined or were excluded is not stated." add "All 32 appear in the closing comparison ratings (Figure 9, page 12); how many are in the quiz and gaze analyses is not stated." This is what supports `Minor concern` here against `Major concern` for P-2026-40.
- Measurement validity: add "For the first five participants the eye tracker was calibrated only once (footnote 4, page 9)."

**N4. P-2026-40, line 231.** "Time was not shorter to any degree the study could detect." implies a direction the paper does not print. Replace with "No difference in time was detected, and the paper prints no direction."

**N5. P-2026-39, lines 70–71.** For longer suggestions the expression labels appear on hover (page 4). Replace "They appear by themselves and are typically one or two sentences long (page 4)." with "Block notes, and labels for single-line suggestions, appear by themselves; for longer suggestions the expression labels appear on hover. They are typically one or two sentences long (page 4)."

**N6. Part 2 marks differ for the same structure (optional).** Volume is fixed and a response is measured in both studies. P-2026-39 says `Cannot distinguish (indirect)`; P-2026-40 (line 253) says `Not applicable`. P-2026-36 used `Cannot distinguish`. To align, change only the direction cell of line 253 to `Cannot distinguish (indirect)`. Neither value moves anything.

## Judgment calls in the implementation record

| Call | My view |
| --- | --- |
| P-2026-39 design class quasi-experimental | Agree. Order is counterbalanced and random assignment is not stated. |
| P-2026-40 selection `Major concern` | Agree. The rubric marks unstated drop-outs as major. See N3 for consistency with P-2026-39. |
| Effect of the selection marks on HUM-3 | None on present rows. Fit is indirect and each brief's main comparison would derive `Weak`, since rule 2 needs direct fit for a design with a major concern. |
| Conflict of interest `Minor concern`, both | Agree. It rests only on the papers; neither states funding, and no vendor link is visible. |
| Derived values, P-2026-39 | All reproduced: 25.2 points; 22% and 19%; 16/20 = 80%; maximum SD 5.64 and 33.76; visible Ivie ksize mean at least 2.75. |
| Derived values, P-2026-40 | All reproduced: 11.98 points (16.7%); 83.63% and 71.91%; 37, 30 and 34 of 45; 25/30 and 26/30; 6.3 times; 21.69 and 3.43. |

## Checks with no defect

**Originals.** All page locators, quotes and figures I checked match. Figure 6 readings (77, 95, 62, 89; lows 5, 15, 45, 60), Figures 8 and 9 counts, Figure 10's four error states, P-2026-40's Figure 3 values and Tables II and III all match the rendered pages. Non-significance is kept as "no difference detected" outside M1 and M2.

**E7 (`claim_check`).**

| Source | Quotes found / not found | Numbers found / not found | Text copy SHA-256 |
| --- | --- | --- | --- |
| P-2026-39 | 32 / 0 | 155 / 4 (77%, 95%, 89% are figure readings; 181 is the issue number) | `5f4b7fc6…33bbd4bc5` |
| P-2026-40 | 48 / 0 | 131 / 1 (181, the issue number) | `fbebc4b9…9d5b5eb1` |

Both match the record. Fewer than ten numbers per brief were unfound, so I checked all of them by hand. I also checked well over fifteen found numbers per brief: every number in both HUM-3 tables, the sample descriptions, and the main findings.

**Citation and status.** Authors, affiliations, versions and dates match the PDFs and abstract pages. Each abstract page lists only v1. CHI '24 publication is correctly left resting on the authors' copy, and P-2026-40 is correctly called a preprint.

**Screening comparisons.** I sampled items 1, 2, 3, 5, 6 and 8 for H54 and 1–5, 7 and 9 for F12 against the Candidate Register. The statements about the records are accurate; the problems are those in M3 and M4.

**States.** `Reviewed brief`, `In progress`, `Last verified —` and `current_use = ["REFERENCES.md"]` agree between brief and registry. The placeholder `independent_review = "Corrections required"` is disclosed as such, follows earlier intake practice as described, and permits no `Verified` transition. After the corrections, the *Current state* and *Independent review* sections need updating.

**Shared files.** The P-2026-39 and P-2026-40 statements in `evidence/SOURCES.md`, `evidence/primary/README.md`, `REFERENCES.md` and `CHANGELOG.md` match the briefs and originals. No change is needed. I checked all of these uses, not a sample.

**Duplicates.** None found by title, identifier or author in `evidence/SOURCES.md`.

## Commands and results

The repository checks ran in a copy, `/tmp/rvA_copy.89BJ`. `claim_check` ran from the worktree.

- `python3 -m tools.repository_validator`: "Repository contract passed."
- `python3 -m tools.evidence_state_check`: "Evidence-state integrity passed."
- `repository_intelligence.py … verify`: "Repository Intelligence context is fresh."
- `python3 -m unittest discover -s tests -p 'test_*.py'`: 298 tests, OK.
- `python3 tools/claim_check.py <brief> --source <text>`: counts above.
- Derived values and p-values: an inline `python3 -I` script.
- Repository Gate: not run, as instructed.

## Originals opened

One `curl -sL` try per URL, all HTTP 200.

| Original | SHA-256 |
| --- | --- |
| https://arxiv.org/pdf/2403.02491v1 (15 pages) | `1e1da9d4c8e03c159e8985834a79c366668bd1be5eb77630875a2c28c83ac21b` |
| https://arxiv.org/pdf/2407.13648v1 (12 pages) | `4bc01c89bfe77d3771e906359779ce32a05789ee2b5cc0f6805d66058f830718` |

Both hashes match the record. Both abstract pages were also opened.

## Read in full

- `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md` (which holds the evidence brief standard).
- The reviewer role file and the three skills: independent-review, flow-a-intake, validator-pitfalls.
- `governance/independent-review.md`, `status-model.md`, `evidence-review.md`, `integration-audit.md`.
- The named sections of `templates.md` (source strength checklist, plus source comparison and review record) and `hypothesis-evaluation.md` (rubric with *Concerns* and *Caps*).
- The HUM-3 card, the implementation record, both briefs.
- Both originals: the full text to the last reference, with the figure and table pages rendered.
- `evidence/SOURCES.md`, `REFERENCES.md`, `evidence/primary/README.md`, `CHANGELOG.md`.

## Limits

- **Later P-2026-40 version.** I made no request to conf.researchr.org, osf.io or dl.acm.org. The ASE 2025 listing, its 13.3% figure and author match, the replication packages and the publisher's version of P-2026-39 are unverified. The unread later version should be resolved before `Verified` is proposed.
- **Not opened:** the supplemental material and video for P-2026-39; the #177 and #143 threads.
- **Not read in full:** `governance/repository-intelligence/agent-context.json`, a generated index that also lists these IDs. I checked it only with RI `verify`. I did not treat it as a mandatory citing document.
- **Scope:** `CONTRIBUTING.md` was not needed (no PR). P-2026-41 and P-2026-42 belong to part B.
- **Unverifiable:** the record's statements about which sessions and models ran.

**Outcome: Corrections required.**
