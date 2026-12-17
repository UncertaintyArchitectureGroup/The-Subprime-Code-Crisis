# Issue #177 (HUM-3 matrices): second independent review, part A

**Reviewer model ID:** claude-sonnet-5-5. **Author of the change:** claude-fable-5-2, so the reviewer is a different model.
**Disclosures:**
- Rater A of the strength-rating record is also claude-sonnet-5-5, and so was the first-round part A reviewer. This review adds no model diversity on strength.
- No model outside the Claude family has checked this part.

**Date:** 2026-12-17. **Reviewed head:** ab8ba54 (base 95895fb; first-round head 540cd22), clean worktree `/tmp/rvh3b`.
**Part:** A (P-2026-12, P-2025-11, P-2026-04, P-2026-16): the premise matrix (4 rows), the first four rows of the mechanism matrix, the P-2026-12 row of the remedy matrix, and the part A card text and register rows.

## Outcome: Corrections required

There is one material finding (F1) and five non-material findings (F2 to F6). The material finding is an omitted registered `Verified` source with a receiving-side measure. The card also makes a claim ("the one source") that this omission makes inaccurate. The verdict (`Provisional support`, `Very low`), the strengths and the E6 value are not affected. The correction is small.

## What I read

**Read in full, first line to last:**
- `.claude/agents/independent-reviewer.md`
- `.claude/skills/independent-review/SKILL.md`
- `.claude/skills/validator-pitfalls/SKILL.md`
- `AGENTS.md` (511 lines), `DOCTRINE.md`, `GLOSSARY.md`
- `evidence/README.md`
- `evidence/SOURCES.md` (164 lines)
- `governance/independent-review.md`
- `governance/hypothesis-evaluation.md`, lines 1–150 and 219–698. This covers the five required sections: *Evidence matrix*, *Direction and certainty*, *Source strength rubric*, *Derived verdicts* and *Mechanism, test type and system links*.
- `research/hypotheses/HUM-3/card.md` (322 lines), `matrix-premise.md`, `matrix-mechanism.md`, `matrix-remedy.md` and `state.toml`.
- The four part A briefs, each from first line to last:
  - P-2026-12: `2026-he-enterprise-2x-mandate.md`, 357 lines
  - P-2025-11: `2025-faros-ai-productivity-paradox.md`, 220 lines
  - P-2026-04: `2026-chen-stratton-firm-production.md`, 1147 lines, paged to the end
  - P-2026-16: `2026-linux-foundation-oss-genai-survey.md`, 283 lines
- The author's records: implementation, strength-rating (both rater tables and reading statements), pre-registration, work record, CHANGELOG and memory diff.
- The first-round part A report.
- The diffs `95895fb..ab8ba54` and `540cd22..ab8ba54` for the card, the three matrices, `register.md` and the pre-registration.

**Read in part only (the screening check):**
- P-2025-10 brief: lines 120–215 plus a grep for review, volume and PR size.
- P-2026-24 brief: lines 60–140 and 270–300 plus a grep.
- P-2026-25 brief: lines 60–130 plus a grep.
- P-2025-03 brief: lines 125–168 and a grep. I opened it because of F1.
- Greps for review load, PR size and per-reviewer measures in the briefs of P-2026-02, P-2025-12, P-2026-01, P-2025-05, P-2026-26, P-2026-09, P-2025-14 and P-2025-01. No receiver-side count was found in them.

**Not read in full:** the other briefs, the part B and part C reports, and the other 9 briefs of the 13 sources.

## Commands, scripts and originals used

**Repository checks at ab8ba54:**
- `python3 -m tools.repository_validator`: passed.
- `python3 -m tools.evidence_state_check`: passed.
- `python3 tools/hypothesis_register.py check`: the register matches `research/hypotheses/`.
- `python3 -m unittest discover -s tests -p 'test_*.py'`: 298 tests, OK.
- RI `verify`: fresh.
- `python3 tools/repository_gate.py --policy-root . --candidate-root . --repo . --base 95895fb --head HEAD`: passed. The work record still says `independent_review = "Corrections required"`, which is expected until this round is filed.

**Originals opened by me:**
- **P-2026-12.** I fetched arXiv v3 HTML myself into `/tmp/rv2a_dl/he.html` and converted it to `/tmp/rv2a_dl/he.txt` with a Python script. SHA-256 of the text: `9fd61827dfa670a691b973b5f59fce5fe4679987881c1a1412ca73357ef2a9dd`. It confirms:
  - "PR volume grew 3.1× … the pool of developers acting as reviewers grew only 1.5×, so the load per reviewer roughly doubled (2.0×)";
  - AI-authored PRs grew to about 90% of the total (Figure 2);
  - median PR size 35 to 61 lines; the share of PRs of 10 lines or fewer 31% to 22%;
  - human review 89% to 68%; automated review about 19% to about 84%; substantive human review 39% to 21%; silent approvals doubled;
  - "form a single time series, so we report them descriptively rather than model them";
  - no acknowledgements or funding text (grep for acknowledg, fund, grant, sponsor, conflict returned nothing relevant);
  - footnote 1: "The company's role was limited to data sharing … no company employee is an author";
  - "Data Availability. The data … are proprietary … Our statistical analysis code is at https://github.com/CMUSTRUDEL/2x-mandate".
- **E7** for P-2026-12: `python3 tools/claim_check.py evidence/primary/2026-he-enterprise-2x-mandate.md --source /tmp/rv2a_dl/he.txt` gave numbers 107 found, 0 not found; quotes 18 found, 12 not found.
  - I hand-checked the two HUM-3 quotes (brief lines 181 and 186). They differ only in markup and "~" rendering; the content matches the original.
  - I hand-checked five more (lines 125, 127, 147, 156 and 118). They are also markup or italics differences.
  - The remaining not-found quotes concern the supplement and Table VII (lines 150, 158, 204). They are outside the HUM-3 use and were not examined.
- **P-2025-03 (Xu et al.).** I fetched arXiv v3 PDF myself (`/tmp/rv2a_dl3/xu.pdf`, converted with `pdftotext`). Table 11 gives reviews for the top quartile 0.0628, p = 0.086, 95% interval −0.0089 to 0.1345. Table 12 gives reviewed repositories 0.0530, p = 0.006. Table 6 gives core contributor × Copilot on PR review 0.06 (*) and on reviewed repositories 0.045 (**). Recomputed: exp(0.0628) − 1 = +6.5% (−0.9% to +14.4%); exp(0.0530) − 1 = +5.4%.
- **Not opened (stay unresolved, not validated):**
  - P-2025-11: the Faros report page. `www.faros.ai` is refused by the proxy in this session.
  - P-2026-16: the Linux Foundation PDF. `www.linuxfoundation.org` is refused.
  - P-2026-04: `fion.ac/jellyfish.pdf`. `fion.ac` is refused.
  - `claude_check` is not checked for these three, because there is no plain-text copy. They are listed in neither `/tmp/rvfvsrc/texts/text-paths.txt` nor available through the network. The card figures for them (98%, 154%, 91%, 59%, 64%, −221.8, standard error 239.0, month 12) are checked only against their briefs.
  - P-2025-10, P-2026-24 and P-2026-25 originals: not opened.
- **Arithmetic (`python3 -I`):**
  - 3.1 / 1.5 = 2.07;
  - 44.3 / 21.2 = 2.09;
  - 3.1 / 2.09 = 1.48;
  - −221.76 / 1208.23 = −18.4% (interval −57.1% to +20.4%).

## Findings

### F1. MATERIAL: a registered `Verified` source with a receiving-side count is omitted from the premise screen, and the card says "the one source"

**Location.**
- `research/hypotheses/HUM-3/card.md` lines 169–172: "The He et al. row is `Supports` because it is the one source that gives a count on the receiving side (pull requests per reviewer); the other three report output per author or a self-report."
- `governance/reviews/issue-177-2026-12-17-hum3-matrices-implementation.md`, "Considered and not entered" (lines 54–63) and "Directions" (lines 94–104). The premise screen names P-2025-10, P-2026-24 and P-2026-25 only.

**Problem.**
- P-2025-03 (Xu et al., `Verified`, 2026-11-29) reports exactly the kind of count the author's own rule uses to separate `Supports` from `Cannot distinguish`. Its design is a language-availability difference-in-differences.
  - Per core contributor-month: formal PR reviews performed, +6.5% (95% interval −0.9% to +14.4%; Table 11, p = .086).
  - Per core contributor-month: distinct repositories reviewed, β = .0530, p = .006 (Table 12).
  - Both come from the original (checked above) and from the brief (lines 150 and 152).
- So P-2026-12 is not "the one source" with a receiver-side count. The premise screen did not consider this source, although the brief's own table rows show it.
- This is the only registered receiver-side measure that is null or mixed. The matrix enters the receiver-side measure with the favourable direction and omits the one that is imprecise or mixed. Under the rule to treat favourable and contrary evidence by the same standard, that needs at least a record and a corrected sentence.
- It cannot change the verdict. A row at `Weak` leaves `Provisional support`, `Very low` and `triangulated: no`. It would change the counts (1/0/3 and 1 supporting family) if entered, and the sentence "the one source" is inaccurate as written.
- The record's statement that P-2025-10, P-2026-24 and P-2026-25 have no per-receiver measure holds. I read the relevant parts of the three briefs: DORA is cross-sectional survey associations, and the two Rahman papers follow lines of merged PRs, with no receiver count. The statement is incomplete, not wrong.

**Exact fix (minimum).**
- (a) In `card.md`, replace "because it is the one source that gives a count on the receiving side (pull requests per reviewer); the other three report output per author or a self-report." with "because it is the one of these four sources that gives a count on the receiving side (pull requests per reviewer); the other three report output per author or a self-report. One further registered source, Xu et al. (P-2025-03), has receiving-side counts from a language-availability difference-in-differences: formal pull-request reviews per core contributor rose 6.5% with an interval that includes zero (−0.9% to +14.4%) and the repositories each core contributor reviewed rose (β = .0530, p = .006). They count reviews, not content. It is not entered as a row here and is left to the matrix update of AC-6, where it needs a blind double rating (E6)."
- (b) In the implementation record, add under "Considered and not entered" a premise entry for P-2025-03 with this reason. Change "P-2025-10 (DORA 2025), P-2026-24 and P-2026-25 for the premise: none has a measure per receiver" to say that P-2025-03 is the exception.
- (c) Alternatively, enter `P-2025-03 | Cannot distinguish | Weak | xu-oss-did` after a blind double rating. The family label is the one the REV-1 matrix uses, and the counts become 1/0/4. If so, update the summary row, the gap-map row, the card and the rating record. I do not require this.

### F2. non-material: "maintainers … report longer review" is broader than the source

**Location.** `card.md` lines 192–194: "and maintainers in the Linux Foundation survey report longer review."

**Problem.**
- The brief gives the increased-review share only by project size: 64% large, 55% medium, 46% small (n = 174).
- The all-maintainer share and every reduced-review-time share are chart-only.
- Solo maintainers are the one role where reduced review time "approaches or exceeds" the increase (brief lines 121–133).
- The sentence reads as a general finding. The code-to-review handoff table row has the solo-maintainer qualifier, but this bullet does not.

**Fix.** Replace the clause with "and maintainers in the Linux Foundation survey report longer review (64% of large-project maintainers, 46% of small; the shares reporting reduced review time are chart-only, and for solo maintainers they approach or exceed the increase)."

### F3. non-material: the `post hoc` disclosure is still incomplete

**Location.** `research/hypotheses/HUM-3/matrix-premise.md` line 12 and the *Post hoc changes* section of `issue-177-2026-12-17-hum3-preregistration.md`.

**Problem.**
- The new text names only the "Neighbours" lists, and that is accurate.
- Other criteria in the record were also written with results known:
  - The premise's "Expected strongest test type: straw in the wind from one firm's observational series and vendor telemetry at one handoff" names the sources and their results.
  - The base card (95895fb) contains no test type; its line 14 says the test type was pending.
  - The "Registered sources already known" lists (stated in the record's header paragraph) are also post-result.
- E5 asks that any criterion changed after results were seen be named. `risk of bias` is already a downgrade, so no level changes.

**Fix.**
- In the pre-registration record, change the *Post hoc changes* text to: "The 'Neighbours' lists and the 'Expected strongest test type' in the three parts were written after the results of the sources named above were known; they are not in the card."
- In `matrix-premise.md`, change the value to `lists of neighbouring measures and the expected test type written after the results were known`.
- Rebuild the register.

### F4. non-material: one reason in the card's E6 sentence is weaker than the others

**Location.** `card.md` lines 174–179, "the paper has no funding statement."

**Problem.**
- True: I verified in the v3 HTML that there is no funding or acknowledgements statement.
- But the rubric's conflict-of-interest item asks whether the producer sells a product that the result promotes. The paper says the company's role was limited to data sharing and that no company employee is an author. Its analysis code is public, and only the data are proprietary. The brief does not record the code link.
- Counting the unstated funding item as a major concern is therefore contestable. The `Weak` value rests securely on the other reasons (see the E6 resolution below).

**Fix.** Make it the last, explicitly labelled clause: "...fits the outcome only indirectly; and, read literally, the paper's unstated funding counts as an unstated item." Alternatively, add the code-availability fact to the P-2026-12 brief at its next change.

### F5. non-material: the Chen and Stratton size result is stated without its imprecision

**Location.** `card.md` lines 161–165: "no significant change in lines added per pull request (agents: −221.8, standard error 239.0, at month 12)".

**Problem.**
- The point estimate is negative: −18.4% of the 1,208.23 baseline, interval −57% to +20% by my recomputation.
- That is an imprecise result, which the card does not say. It leans against a prediction of larger changes, and "no significant change" is correct but does not tell the reader the range.

**Fix.** Append "(about −57% to +20% of the baseline mean, so imprecise)".

### F6. non-material: facts in the original P-2026-12 that the brief does not record

- Facts in the paper that bear on the premise and are absent from the brief:
  - AI-authored PRs reached about 90% of all PRs (Figure 2);
  - "Lines changed per developer-month increased faster than PR counts (+0.81 versus +0.57 log points)", a content-per-developer measure;
  - the median reviewer's commented reviews stayed flat (about 3 per month) while silent approvals roughly doubled.
- The card follows the brief and is not wrong. The statement "not attributed to AI use" does not mention that the paper ties the volume to AI-authored PRs descriptively.
- No card change is needed. Record these for the next Flow C of the P-2026-12 brief, or for AC-4 and AC-6.

## Status of the first-round part A findings

| First-round finding | Status |
| --- | --- |
| 1. Resolved E6 pair still described as unresolved | **Resolved.** The card, CHANGELOG, `governance/memory.md` and the implementation record now say `Weak` was chosen by the independent review. |
| 2. The rule that separates `Supports` from `Cannot distinguish` is not stated | **Resolved in wording, with a new defect.** The card states the rule and says the brief records no definition of the reviewer pool (true: the brief has no definition; the original has only "the pool of developers acting as reviewers"). The rule's "one source" claim is the subject of F1. |
| 3. Headings name a hypothesis ID | **Resolved.** Both headings now read "… comprehension asymmetry (cross-cutting card)". |
| 4. Considered-and-not-entered list incomplete for the mechanism | **Resolved for the mechanism.** P-2026-26, P-2025-03, P-2025-12, P-2026-09, P-2025-10 and P-2026-01 are listed. The premise screen has the gap in F1. |
| 5. Stale cross-cutting history sentence | **Resolved.** `register.md` line 153 and the built register (line 153) carry the 2026-12-17 assessment. |
| 6. Start `Moderate` not explained | **Resolved.** The implementation record explains it: the source's difference-in-differences design, the descriptive series carried by `indirectness`, and the same level from a `Very low` start. |
| 7. Wording "fewer are admitted" | **Resolved.** It now reads "fewer changes are admitted". |

## Sentences the corrections added, checked against the brief and the original

- "The He et al. row is `Supports` because it is the one source … output per author or a self-report": **see F1.** Faros's +98% merged PRs and Chen–Stratton's PRs per worker are per author. Faros's +154% average PR size is per PR, not per author, which is a small imprecision in the earlier "measures per author" sentence. LF's 59% is a self-report.
- "the brief records no definition of how the reviewer pool was counted … this row adds little to the per-author rows": the brief has only "reviewer pool 1.5×" and no definition. The original gives "the pool of developers acting as reviewers". My ratio 3.1 / 2.09 = 1.48 is close to 1.5, which suggests the pool tracks active developers. That ratio is my derivation and is not in the card.
- The E6 sentence: the descriptive series, no comparison group, no reported uncertainty and no funding statement are all true of the original (see F4 for the funding clause). "The verdict is the same with either value": confirmed under E1.
- The mechanism-bullet and *Premise* figures (3.1×, 1.5×, 2.0×, 35 to 61, 89% to 68%, about 39% to about 21%, about 19% to about 84%, 154%, 98%, 91%, 59%, −221.8 and 239.0 at month 12) match the briefs; the P-2026-12 figures also match the original. The Table I result that average PR size is higher with adoption matches the brief.
- `post hoc: lists of neighbouring measures written after the results were known`: true as far as it goes (see F3). `risk of bias` is among the downgrades, as E5 requires, and the validator passes.
- "Reading the first as 'hand checking to automation' and the second as 'wait longer' was done after the results were known": consistent with the pre-registration record.
- Calibration (E8): no verb of "shows", "establishes" or "confirms" attaches to HUM-3 in my part. The premise is "consistent with … where AI use rose", at `Very low` certainty. "No significant change" is not worded as no effect.

## Part A rows, strengths, assessment line and verdict (full re-derivation)

**Directions.**
- I accept the four premise directions: P-2026-12 `Supports`; P-2025-11, P-2026-04 and P-2026-16 `Cannot distinguish`.
- The rule behind them ("a count on the receiving side") is the author's, adopted after the sources were known. It is not in the pre-registration. It is applied consistently among the four rows and inconsistently with P-2025-03 (F1).
- The mechanism rows and the remedy row are all `Cannot distinguish`. I accept it:
  - None scales a review outcome to content per receiver or measures active checking time or later understanding.
  - The card says the readings of waiting and automation were made after the results.
  - A `Supports` reading would give `Provisional support` at `Very low` once a scaled measure exists.
  - He et al.'s quality proxies fit ALT-1 as well.

**Strengths (E3 caps and rubric applied literally).**
- P-2025-11: vendor telemetry on its own customers' data, capped at `Weak` by E3 and by derivation (grey literature without a stated design).
- P-2026-04: the E3 text names it, so `Weak`.
- P-2026-16: a self-selected survey with no comparison. Rule 3 gives `Weak`.
- P-2026-12 mechanism and remedy rows: indirect fit and a descriptive series, so `Weak`.
- P-2026-12 premise: see the E6 resolution.
- All eight part A cells in the two rater tables are `Weak` from both raters, except P-2026-12 premise (A `Moderate`, B `Weak`). The matrices carry `Weak` for every row.

**Independence families.** `cmu-vasilescu-group` follows the brief's dependence note. The Faros, Jellyfish and Linux Foundation families are separate. The premise has one `Supports` family. If P-2025-03 were entered, `xu-oss-did` is the family label.

**Assessment line and verdict.**
- Premise: direction `Supports`, start `Moderate`, downgrades `indirectness, risk of bias`, certainty `Very low`, `triangulated: no`, `derived: yes`.
  - The start `Moderate` follows the source's design (staggered difference-in-differences) for the only `Supports` row. The supporting series itself is descriptive, which `indirectness` carries.
  - A `Very low` start would end at the same level.
  - Two levels lowered fit two named reasons.
  - `risk of bias` is now justified by the post hoc disclosure and the retrospective record.
  - E1 gives `Provisional support`: one `Supports` row at any strength, no material contrary row, E2 not met, certainty below `Moderate`.
  - E4 is not needed at `Provisional support`.
  - E5: `retrospective`, date, `post hoc` (see F3).
  - The test type `Straw in the wind` is consistent with the rubric.
- Mechanism (8 rows) and remedy (6 rows): all `Cannot distinguish`, so `Open` and `Not assessed`.

**Card, summary and gap-map rows.**
- Row counts 1/0/3, 0/0/8 and 0/0/6, supporting families 1, 0 and 0, test types `Straw in the wind` and `None available`, and the routes match the matrices.
- The register's summary row and the premise "outcome" cell ("measured only as pull requests per reviewer and pull-request size in one firm") match.
- `report/appendices/mechanism-hypotheses.md` matches `research/hypotheses/` (`hypothesis_register.py check` passes).
- The system-model and register text is consistent with the verdicts (validator passes).

## E6 resolution: P-2026-12 | HUM-3 premise (rater A `Moderate`, rater B `Weak`)

**I choose `Weak`.** The matrix already carries `Weak`, so no row changes. I judged this independently from the original and the rubric, not from the first-round report.

1. **The measure that carries the `Supports` direction is not a comparison.** PRs per reviewer (2.0×) and the 35-to-61-line median are, in the paper's words, a "single time series … reported descriptively". They are not difference-in-differences outputs, so applying the staggered difference-in-differences design to this row overstates it. The rubric says a descriptive design without a comparison is `Weak` under rule 3, even with direct fit.
2. **The fit is indirect.**
   - The outcome is new content per receiving person. The source gives a count per reviewer and a median size separately, and content per reviewer is never computed as one measure.
   - Rule 1 needs direct fit. Rule 2's first clause needs direct fit too, so it is not available.
3. **The "would be Strong" clause of rule 2 does not apply.**
   - The series reports no uncertainty.
   - Adoption was self-selected in one firm with uncapped tools and a public target.
   - The original's mandate was itself aimed at PR counts.
   - One firm's proprietary data cannot be re-run (the paper does say its analysis code is public).
   - The first and second of these, on a literal reading, already counted as major concerns.
4. I do **not** rely on the funding point that rater B used. The paper has no funding statement, but it states the company's role was limited to data sharing and that no company employee is an author. Reading the conflict item as unstated is contestable (F4).
5. The verdict is the same with either value (E1).

**Is the record's account of the two runs an acceptable basis for E6?**
- Yes, with limits.
- The second run is the rating of record, and its reports (reasons and reading statements) are filed verbatim.
- The first run exists only as the author's recollection, and the record says it is not rater output.
- The author knew the first-run values when the second run started, and the raters did not.
- Three of 18 pairs differ between runs on the same models and materials.
- The retrospective pre-registration given to the raters held the neighbour lists written with the results known, so the raters' fit judgements follow lists the author wrote after seeing results. For this row the indirect-fit judgement stands without the list (point 2).
- Rater A and this reviewer are the same model.
- For part A the instability matters little: every part A cell is `Weak` except this one pair, and no value changes a verdict.
- The matrices use the cautious value for every disagreement.

## Sample of other uses checked (listed)

I checked the following uses of the part A sources, in addition to the full check of every load-bearing use above:
- the code-to-review row of the card's "Handoffs to assess" table (card line 133), which cites all four sources;
- the card's status paragraph (lines 3–17) and the premise method fields;
- `register.md` lines 150–153 (the HUM-3 sentence) and the HUM-3 summary and gap-map rows;
- `CHANGELOG.md` entry for 2026-12-17 and the `governance/memory.md` entry;
- the work record, including the `Corrections required` placeholder and its synchronization surfaces;
- the generated headings and the system-model text for HUM-3.

I found no further defect in them beyond those above.

## Unresolved checks (not validated)

- The originals of P-2025-11, P-2026-16 and P-2026-04 could not be opened (hosts refused). The card figures for them are checked only against briefs that earlier reviews confirmed. E7: `not checked`.
- Eleven quotes of the P-2026-12 brief that `claim_check.py` did not find were not examined, beyond the seven I hand-checked. They are outside the HUM-3 use.
- The originals of P-2025-10, P-2026-24 and P-2026-25 were not opened. The screening statement is supported by the parts of their briefs I read, and that reading was partial.

**Outcome: Corrections required** (F1 material; F2 to F6 non-material, to be applied with it). After F1 is corrected, a repeat review need check only F1 and the sentences it touches.
