# Issue #177 (HUM-3): outside check and premise lowered to Open - independent review 1

**Outcome: `Corrections required`.** The row change itself is permitted and defensible. Four material defects surround it.

- **Reviewer:** `claude-sonnet-5-6`, independent-reviewer role, a subagent of the calling session with no separate session ID. I am a Claude-family model, so I do **not** provide the model-diversity check.
- **Author:** `claude-fable-5-2`.
- **Date:** 2026-12-26.
- **Head / base:** `3479dc700e920292a0010671b104a809095c5a31` / `9ad43ce` (detached worktree `/tmp/rv177open1`, clean before and after).

## Start-of-work declaration

- **Issue and plan:** #177, AC-8; live plan #143. I did not verify the scope approval.
- **Flow:** independent review of a model-diversity record and a hypothesis-register row and verdict change.
- **In scope:** P-2026-12, HUM-3 card and premise matrix, register, CHANGELOG, memory, two review records, work record.
- **Type of work:** integration-audit style check of one changed use. No evidence review and no source-state change.
- **Content synchronization:** required, and assessed below.
- **Substantive-change discussion:** the maintainer's decision is recorded by the author; I cannot verify it.

## What was read

- **Bootstrap:** `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`, the role file, both skills, `independent-review.md` and `status-model.md`.
- **Hypothesis evaluation:** the sections you listed, plus *Mechanism, test type and system links*.
- **Change:** the diff (RI file skipped), both new review records, the work record, the HUM-3 card, premise matrix and `state.toml`.
- **Brief:** the P-2026-12 sections you named and most of the rest.
- **Also:** the retrospective pre-registration, parts of the 2026-12-17 reviews, and the previous model-diversity record.
- **Not read in full:** `evidence/SOURCES.md` (P-2026-12 row only) and the other files citing P-2026-12 (searched only). `CONTRIBUTING.md` not read.

## Primary data and originals

- He et al. arXiv v4 PDF (`/tmp/rv7orig/he-v4.pdf`), SHA-256 `3a72cd9584da0db11ee07e9148165fa9c55411517f4e4d7560e507e4f5a71a91`. This matches the brief.
- Text extraction SHA-256 `b344e46e26f849d005fc88bdcde2390549654e8151ba43a66bce535752b22d24`. I read §IV-C and the per-reviewer appendix, and viewed page 8 (Figures 6 and 7) as an image.
- `tools/claim_check.py` on the brief: quotes 65 found, 15 not found; numbers 412 found, 8 not found. Exit code 1. All 23 misses are in *Differences between v3 and v4* (lines 467-490), which quotes v3. I did not fetch v3.
- GitHub PR #237 comments, reviews, reactions, timeline and body; issues #143, #147-#149, #177, #236 (searched); PR #234 merge state.

## Commands and results

| Command | Result |
| --- | --- |
| `python3 -m tools.repository_validator` | passed |
| `python3 -m tools.evidence_state_check` | passed |
| RI `verify` | fresh |
| `tools/hypothesis_register.py check` | built register matches `research/hypotheses/` |
| `tools/hypothesis_register.py status` | all three HUM-3 parts `Open` |
| `unittest discover` | 298 tests, OK |
| `tools/repository_gate.py ... --base 9ad43ce --head HEAD` | passed |

## 1. Verdict and matrix

**Direction: `Cannot distinguish` is permitted and defensible. In my judgment it fits the written rules somewhat better than `Supports`.**

- The card names ALT-3 and ALT-5 as rivals for part 1. The brief says both predict the same series.
- `AGENTS.md` says a shared compatible result alone does not establish relative support.
- Count per receiver and size per change are pre-registered neighbours, not the outcome.
- The month-effects models detect no size difference (+0.11, p < 0.10 per PR; +0.06 per developer). That is not equivalence, so it gives "cannot distinguish", not `Weakens`.

**`Supports` was not unreasonable.** Read as co-occurrence ("volume per reviewer rose where AI use rose"), it is what the brief itself says, and earlier reviews accepted it.

**The outside reviewer's main ground (diversion to automated review) is the weakest one.**
- The card treats hand-off to automation as a part 2 response, not as a part 1 rival.
- The brief's illustration still gives about 1.6 times more human-reviewed PRs per reviewer (about 1.1 times for substantive review).
- The median reviewer's silent approvals also rose.

This is not a finding against the change.

**Other matrix checks.**
- **Strength `Weak`:** correct under rule 3 (descriptive, two major concerns, indirect fit). The Table I size route also gives `Weak`, because only p-values are reported.
- **E1:** thirteen `Cannot distinguish` rows derive `Open`.
- **Assessment line:** correct ungraded form.
- **Pre-registration line:** allowed. The validator requires it only for graded matrices. It is not consistent with the other `Open` matrices, which have none (see N5).
- **E6:** not satisfied (M1).

## 2. Card, register, CHANGELOG, memory

The figures in the new card paragraph match the brief and, for §IV-C and Figure 7, the original:

| Figure | Result |
| --- | --- |
| 89% to 68% | matches |
| about 19% to about 84% | matches |
| about 3 commented a month | matches (the figure labels April 2026 as 4) |
| about 10 to 12, then 16 silent | matches |
| "per available reviewer" | matches |
| numerator includes PRs without human review | matches |

"The median reviewer's reviews rose, mostly as approvals without comment" is supported by the paper's "most of the added load went to approvals without comment". Figure 7 uses monthly medians.

The register, CHANGELOG and memory sentences are true against the records. The CHANGELOG compresses three disagreements into one reason, which I do not count as material.

## 3. Form record

**Quotes.** I re-ran every lookup on `9ad43ce` by script, ignoring Markdown emphasis. Every "Found" is right. The rubric quotation is in fact verbatim in full (N3).

**Outcome summary.** Correct: agrees with 3 and 4, disagrees with 1, 2 and 5, overall `Open`.

**GitHub account.** One statement is not supported (M3).

## 4. Completeness

I found no other current statement in the repository, outside reviews and work records, that the premise is `Provisional support` or the row `Supports`. The exceptions are the brief's two tables and dated history.

**Leaving the `Verified` brief unedited is acceptable.**
- The register is a non-resetting path.
- The stale tables are disclosed in the card, memory and implementation record, so the drift is not silent.
- There is precedent (P-2026-04 and P-2026-19 memory entries).

## 5 and 6. Records

- **Implementation record:** two statements are wrong (M1, M2). The brief statements, the three register sentences, the figure sources, the count of nine other rows and PR #234 check out.
- **Work record:** the fields are valid and consistent with the diff. The registry row of P-2026-12 states no direction, as claimed. I ignored the `independent_review` placeholder.

## Material findings

### M1. E6 blind double rating was required and not run

**Where:** `governance/reviews/issue-177-2026-12-26-hum3-premise-open-implementation.md`, lines 82-84.

**Rule:** `hypothesis-evaluation.md` E6 rates every row "whose source, fit, direction or strength changes". This row's direction changed. The P-2026-12 Flow C review 1 applied the same reading. The maintainer's recorded decision does not waive E6.

**Present text:**
> - **No blind strength rating (E6).** The row's strength does not change, and
>   no row is added. Only its direction changes, by the maintainer's decision
>   after the outside check.

**Fix:**
1. Run `strength-rater` twice on the P-2026-12 premise row. Use `sonnet` and `opus`, since `fable` authored the rows.
2. Give each rater the premise pre-registration fields and a copy of the brief **without** *Repository locations using the source* and *Hypothesis cards this source bears on*. The first prints `Supports` / `Weak` and would break blindness. Do not give them the card, matrix, form record or this review.
3. File both tables, the `tools/rating_compare.py` output and any resolution as `governance/reviews/issue-177-2026-12-26-hum3-premise-strength-rating.md`.
4. Replace the bullet with the text below, filling in the real values:
   > - **Blind strength rating (E6).** The row's direction changes, so E6 applies. Two raters (`<model A>`, `<model B>`), neither of which authored the row, rated it `<A>` and `<B>` ([record](issue-177-2026-12-26-hum3-premise-strength-rating.md)). The matrix carries `<agreed or resolved value>`.
5. If the value is not `Weak`, update the matrix, card paragraph, CHANGELOG, memory and register. Rebuild the register and RI.

### M2. False statement about the other nine rows

**Where:** the same file, lines 96-98.

COD-2 rests on the same median PR size (35 to 61). The REV-1 demand/capacity row and the HUM-3 mechanism row rest on the same load or coverage series. The brief's table of uses says so.

**Present text:**
> - **The other nine rows that cite P-2026-12** (COD-1 ×2, COD-2, REV-1 ×2,
>   REV-2 ×2 and the two other HUM-3 rows) rest on other results of the paper
>   and are not touched.

**Replacement:**
> - **The other nine rows that cite P-2026-12** (COD-1 ×2, COD-2, REV-1 ×2,
>   REV-2 ×2 and the two other HUM-3 rows) are not touched. Some use the same
>   figures as the premise row (COD-2 the median pull-request size; the REV-1
>   demand/capacity and HUM-3 mechanism rows the load or coverage series), but
>   none of those is `Supports`. The one `Supports` row among the nine (REV-1,
>   review-process component) rests on Table IV, and the one `Weakens` row
>   (COD-1) on merged pull requests.

### M3. Unsupported account of the Codex runs

**Where:** `governance/reviews/issue-177-2026-12-26-hum3-model-diversity-form.md`, lines 134-137.

GitHub shows one text answer: 08:28:34, commit `ab1b263`, after the manual request. No separate result of the automatic run is visible. The earlier model-diversity record describes this same limit of the summary comment.

**Present text:**
> Its automatic run and its run on a manual `@codex review` request (completed
> 08:28:35 UTC) both ended with "Didn't find any major issues" and no inline
> comment.

**Replacement:**
> Its one text answer, to a manual `@codex review` request (08:28:34 UTC,
> commit `ab1b263`), was "Didn't find any major issues", with no inline
> comment. No separate result of the automatic run on opening is shown.

If the author saw the automatic run's result during the session, say that instead, and that it is no longer visible.

### M4. PR #237 title and body describe a different change

**Where:** GitHub PR #237, head `3479dc7`.

The body still says "This PR still changes no card, matrix, verdict or rule", "No finding, row, verdict or rule changes", "record only", "changelog not required" and "Do not merge yet: the answers are added first". Its validation section is for an earlier head. The implementation record says the checks are recorded in the PR. This is the human-readable review surface, and it contradicts the work record.

**Fix:**
- **Title:** `Issue #177: record the outside-model answer and lower the HUM-3 premise to Open`
- **Summary:** replace the summary and the form instructions with:
  > Records the answer of a reviewer outside the Claude family (the answer names GPT-6; run by the maintainer) and, by maintainer decision, changes the P-2026-12 row of the HUM-3 premise matrix from `Supports` to `Cannot distinguish`. The derived premise verdict goes from `Provisional support` (`Very low`) to `Open`. No source state, strength or rule changes. CHANGELOG: Updated. Refs #177.
- **Other sections:** fill the template for the current head: human decision, synchronization, independent review (this review, `Corrections required`) and validation results.
- If M1 changes the strength, adjust "No ... strength".

## Non-material points

- **N1.** The card gives the facts but not the rule that makes them `Cannot distinguish`. Consider adding after "...without people taking in more.": "Under the comparison method the series does not favour the premise over the rivals the card names: the brief says ALT-3 and ALT-5 predict it too, and a shared compatible result alone does not establish relative support." Also "without people taking in more" is slightly stronger than the answer's "without requiring increased human content intake"; "without requiring people to take in more" is closer.
- **N2.** `card.md` line 163 still says "The support is narrow" for a row that no longer supports. Use "The observation is narrow". Rebuild the register.
- **N3.** Form record lines 200-202: the rubric quotation is found word for word in rule 3.
- **N4.** Form record lines 216-222 say a row or verdict change "would be a separate change". It is in this same PR. Append: "Update: the maintainer decided the same day, and the change was made on this branch (see the implementation record)."
- **N5.** The premise keeps its `Pre-registration` line, unlike other `Open` matrices. The 2026-12-17 record says the assessment names `risk of bias`, which an ungraded line cannot. That is dated history.
- **N6.** The test type change to `None available` does not follow automatically from the row change. REQ-2 and DES-1 keep `Straw in the wind` with no `Supports` row. Either choice is defensible.
- **N7.** "Its next Flow C" happens only if the source changes. "Its next change" is safer (card line 508, memory, implementation record).
- **N8.** Outside the repository, #177, #143 and the per-node comments in the cluster issues still say `Provisional support`. Update them after merge.
- **N9.** The form record's summary omits the caveat in claim 4 (a `Very low` start and `imprecision`). It no longer matters with an ungraded line.

## Limits

- I cannot see the project thread or the outside session. I cannot confirm the answer's text, its model name, date or commit, that the maintainer ran it, or the maintainer's decision and the quoted "Ок роби". The records mostly word the answer's self-description as reported. The decision and the run rest on the author's account.
- My spawn context included a copy of coordinator-session background, author not established: text that appears to match the recorded answer, and two short maintainer messages. It was marked as context only. I did not treat it as verification.
- I did not open the originals behind the other twelve rows; they did not change.
- I did not re-run the earlier strength ratings, and I did not rate this row.
- A repeat review should check M1-M4 and what they touch.

**Outcome: `Corrections required`.**
