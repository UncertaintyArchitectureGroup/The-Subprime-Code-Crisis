# Issue #147, C2 intake batch 6: independent review 2

- **Reviewer:** Claude Opus 5.5 (`claude-opus-5-5`). I ran as a read-only subagent with no access to the author's working notes or scripts.
  - Disclosure: the attribution reminder in this environment carries the same session URL (`session_01K7YjB1KYFN27bYPXvtxJa3`) as the `Claude-Session` trailers of 86673e5 and d9c5ca1.
  - I am a different model from the author (Claude Fable 5.2) and ran in a separate context, but I was launched from the same parent session.
  - I am the same model as the review-1 reviewer. I did not see review 1's notes and worked only from its committed record.
- **Date:** 2026-12-15.
- **Commits reviewed:** 86673e5 and d9c5ca1 on base 5df87e7, worktree `/tmp/review147n` (HEAD d9c5ca1).
- **Flow:** Flow A (Add source), P-2026-23 (K23) and P-2025-18 (K24).
- **Review round:** 2.

## Materials opened

**Rules:**
- `AGENTS.md`: independent review, state model and the two-rounds escalation rule.
- The INT-1/INT-2, REQ-1/REQ-2 and ALT-4 cards in full in `report/appendices/mechanism-hypotheses.md`. I checked the ALT-1, ALT-3, ALT-5 and HUM-1 references only as the briefs cite them.
- The register entries K22, K23 and K24 in `governance/reviews/issue-147-2026-12-01-c2-candidates.json`.

**Repository files:**
- The review-1 record.
- The full diff of d9c5ca1.
- Both briefs in full at HEAD.
- The `SOURCES.md` rows, the `evidence/primary/README.md` lines, the `REFERENCES.md` entries and the `CHANGELOG.md` entry.
- The implementation record at HEAD and the work-record diff.

**K23 original** (`/tmp/src/2605.10291/flow.txt`):
- §3, §4, §5 with Equation 3, §6.1, §6.3 with Figure 4, its notes and footnotes 2 and 3, and §6.4.
- Appendix A in full.
- The Figure A3 note.
- Tables A1 to A7 with their notes.

**K24 original** (`/tmp/src/2509.10652/flow.txt`):
- §3.1, §4.1.1 with Figure 1 (text layer), §4.2, §4.3.2 to §4.3.4, §4.5.1 to §4.5.3, §5.2, §5.3 and §5.5.
- The positionality statement.
- A search for "Supplementary Material".

**Scripts** (`python3 -I`, kept in `/tmp/rv4/`):
- `q.py`: a normalised substring check of the quotations in both briefs against `flow.txt`.
- The quotations its regex could not pair were checked by eye against the source lines. Every quotation added or changed in d9c5ca1 is verbatim.

**Recomputed by me:**
- Days per window: 974 and 974.
- Top 10 per day: 6,616/974 = 6.79 and 6,919/974 = 7.10.
- "All" against Top 50: 22,405 − 22,196 = 209 and 58,353 − 26,831 = 31,522.
- Ranked share of Table A1 totals: 22,405/53,265 = 42.1% and 58,353/106,878 = 54.6% (55%).
- Implied team counts: 0.497 × 6,616 = 3,288.2 and 0.530 × 6,919 = 3,667.1.
- Table A7 sums: 6,461 and 6,703. Team counts 6,461 − 3,171 = 3,290 and 6,703 − 3,036 = 3,667.
- Gaps: 6,616 − 6,461 = 155 and 6,919 − 6,703 = 216. The solo gap before is 155 to 157, depending on how 0.497 is rounded.
- Solo launches per year after the release: 2,798.44 × 12 = 33,581. Of these, 0.9% = 302 and 1.9% = 638.
- Figure 1 lists: "Articulate intent, scope, and constraints clearly (P2, P3, P11, P12, P17)" = 5, and "Use LLMs to develop design strategies and structure requirements (P6, P8, P9, P16, P18, P22)" = 6.
- Major-concern counts: K23 has 4 (Selection, Confounding, Measurement, Transparency). K24 has 5 (Selection, Confounding, Precision, Conflict of interest, Transparency).

**Checks on d9c5ca1:**
- `python3 -m tools.repository_validator`: "Repository contract passed."
- `python3 -m tools.evidence_state_check`: "Evidence-state integrity passed."
- `repository_intelligence.py … verify`: "Repository Intelligence context is fresh."
- `git diff 5df87e7 d9c5ca1 -- report protocols governance/hypothesis-evaluation.md` is empty.
- The worktree is clean.

## Not checked

- Plotted values that are not printed as numbers (K23 figures; K24 Figure 1 beyond its text layer). I did not re-derive the stage column of each Figure 1 item from the graphic.
- Reference lists.
- Published versions.
- K24 v2 against v3.
- K24 Supplementary Materials A and B. They are not in the PDF; the PDF only refers to them, at its lines 312, 326 and 332.
- The JSON content of `agent-context.json`, beyond the freshness check.
- Whether the committed review-1 record matches what reviewer 1 delivered.
- Unchanged text that review 1 already confirmed, beyond the fresh read in task C.

## Outcome

**Confirmed**

## Review-1 findings

| Finding | Correction checked against the original | Assessment |
| --- | --- | --- |
| M1 K23 Selection | Selection is now Major. The brief cites the sample sentence "The sample includes 160,143 product launches" (§3) and Appendix A ("more than 315,000 products", since 2013). The 42%/55% shares are correct. The count is now "four major concerns". | Adequate |
| M2 K23 "never updated" | "not updated on the platform within 12 months" now appears in the registry, changelog, Repository interpretation and INT-1 row. This matches §4: "no subsequent updates within 12 months of its initial launch". No "never updated" remains outside the review records. | Adequate |
| M3 K24 "single participants" | The brief and record now use "Some participants" and "Others" (§4.3.3) and "A recurrent finding" (§5.3, which refers to the productivity paradox). All are verbatim and correctly attributed, in the registry, INT-1 row, Repository interpretation and implementation record. | Adequate (see N-c for the registry's added clause) |
| M4 K24 Stage 1 omission | A Stage 1 bullet now carries the three verbatim §4.1.1 quotations and the Figure 1 counts (5 and 6, both verified). The REQ-1, INT-1 and INT-2 rows were updated. The directions stay Context. | Adequate (see N-d) |
| N1 Top 10 places | 974 days, 6.8/7.1 a day and "about seven of the ten" are correct. The Appendix A quotation on updates is verbatim. 209 and 31,522 are correct, as are 0.342 against 0.344. The `REFERENCES.md` entry was reworded. | Adequate (see N-a for a leftover) |
| N2 A6/A7 team counts | The figures are correct. 155/216 equals the solo difference within the rounding of 0.497. | Adequate |
| N3 Confounding wording | Reworded. The month fixed effects are correctly described (§5: "month-specific shocks common to both groups"). | Adequate (see N-b) |
| N4 Inconsistencies | The 2019 estimate (the Table A3 note says the unit of observation is "founding structure by month"); "logarithm of one plus" (Table A2) against "logarithm of the number" (§5); median (Figure A3 note) against mean (§4); "majority" against 0.497. All four are verified. | Adequate |
| N5 "215 additional" | The quotation is verbatim (§6.3). 33,600, about 300 and about 640 are correct. | Adequate |
| N6 Index wording | "about half of the daily Top 10, a share that rose slightly" matches 0.497 to 0.530. | Adequate |
| N7 ALT-4 | The ALT-4 Context row's quotation is verbatim (§4). The vote-network reading is hedged as "may". This fits the ALT-4 card (discovery, demand). | Adequate |
| N8 K22 dependence | "Partial replication of K22's entry finding (same platform)" is verbatim from the register. K22 is not registered in `evidence/`. | Adequate |
| N9 Register misquotation | The record now quotes K23's own relationship text verbatim. | Adequate |
| N10 COI ratings | Unchanged, as review 1 accepted. The note on "Cake Researcher" matches the title page. | Adequate |
| N11 Recruitment channels | §3.1 is now quoted in full and verbatim. The Selection rating, interpretation and limitations wording follow it. | Adequate |
| N12 HUM-1 omissions | "Concerns about over-reliance were also widespread" (§4.3.3) and the P20 quotation (§4.5.2) are verbatim. The §5.2 fragment is verbatim. | Adequate (see N-e and N-f) |
| N13 P3 quotation | Quoted in full under a §4.5.1 handoff bullet. The §4.2 bullet now carries only the §4.2 quotation. | Adequate |
| N14 K24 Transparency | Now Major. The count is "five major concerns", which is correct. | Adequate |
| N15 Section 2 | No change needed. | Adequate |

## New findings

### Material

None.

### Non-material observations (they do not prevent `Confirmed`)

**N-a. K23: "fixed number of daily places" remains in two places after N1.**
- **Where:**
  - Brief, Source strength, Measurement validity: "quality is a rank among a fixed number of daily places".
  - Implementation record, line 71: "the daily Top 10 has a fixed number of places".
  - The implementation record's decision 5 also still lists K23's directions without the new ALT-4 Context row.
- **Source:** Table A6 N pre/post gives 6,616/6,919 Top 10 launches over 974 days each, which is 6.8 and 7.1 a day.
- **Correction:** change both to "a limited number of daily places, about seven of ten of which are in the analysed sample", as elsewhere in the brief. Add ALT-4 Context to decision 5.

**N-b. K23: the Confounding wording overstates exposure for the rank-tier outcome.**
- **Brief:** "the one-shot and rank-tier outcomes are plain before-and-after comparisons, exposed to any common shock."
- **Source:**
  - The rank outcome is a team share: "Teamit equals one if venture i, launched on date t, is team-based" (§5, Equation 3).
  - The one-shot outcome is estimated per group: the Figure 4 note says "Reported β coefficients capture post-ChatGPT changes from regressions clustered by cohort".
- **Why it overstates:** a shock that affects solo and team launches alike cancels in a team share. The one-shot statement is right.
- **Correction:** for the tier shares, name shocks that change composition, such as platform ranking or audience changes, instead of "any common shock". The Major rating stands.

**N-c. K24 registry row: a quantifier is extended to the Stage 1 finding.**
- **`evidence/SOURCES.md`:** "taking on more work and settling for first-draft output are reported for some participants without counts, as is making assumptions explicit before generating".
- **Source:** §4.1.1 says "Before generating anything, participants described…" and "Participants noted that the process forced them…". The quantifier is "participants", not "some". Figure 1 names five participants for "Articulate intent, scope, and constraints clearly".
- **Correction:** for example, "…and participants describe making assumptions and constraints explicit before generating (five named in Figure 1)".

**N-d. K24 REQ-1 row: a Figure 1 item is shortened.**
- **Brief:** "six are named as using language models to structure requirements".
- **Figure 1:** "Use LLMs to develop design strategies and structure requirements (P6, P8, P9, P16, P18, P22)".
- **Correction:** keep "develop design strategies and", because the six names attach to the combined item. The findings bullet already words it correctly.

**N-e. K24: the stigma quantifier is understated.**
- **Brief:** the findings bullet reads "Stigma around using AI (one participant quoted)". The HUM-1 row reads "One participant reports feeling ashamed to use AI in front of senior engineers."
- **Source, §4.5.2:** "Some participants reported feeling judged when using AI tools, particularly in environments where AI-generated outputs were perceived as lower quality or less authentic."
- **Correction:** add the "Some participants reported feeling judged" sentence to the bullet, and say "some participants report feeling judged; one (P20) …" in the HUM-1 row. Context is unaffected.

**N-f. K24: the §5.2 sentence is quoted without its qualifying clause.**
- **Brief:** "the discussion (§5.2) says 'we find that fears of job replacement, especially among junior product designers (cf., [52]), are reduced'".
- **Source, §5.2, the rest of the sentence:** "…are reduced, at least current United States data suggests otherwise."
- **Further point:** the brief's "that this review could locate" could be read as referring to the independent review; "that the brief's author could locate" is clearer. The claim itself holds: §4.5.2 reports worries about junior roles rather than reduced fears.
- **Correction:** add the clause and reword the phrase.

**N-g. K23 registry row: a figure is given without its in-paper conflict.**
- **`evidence/SOURCES.md`:** "rose from 95.1% to 97% among solo launches".
- **Source:** §6.3 states this, but Figure 4 prints b = 0.009 for solo. The brief records the conflict ("about twice the coefficient"); the registry row does not.
- **Correction (optional):** add "(text; Figure 4's coefficient implies about 0.9 points)". The row's "slightly" keeps the direction right.

## Scope

- No report text, verdict, matrix row, protocol or hypothesis card changed between 5df87e7 and d9c5ca1.
- Both briefs and both registry rows read `Reviewed brief` / `In progress` / `—`. `Current use` is `REFERENCES.md` only.
- The front matter `independent_review = "Corrections required"` and the work record describe review 1 accurately. With this outcome, the author should update both to `Confirmed` and record this review.
- Under `AGENTS.md`, this second round's `Confirmed` outcome means no maintainer escalation is triggered.

## Human decision required

None for this round. Review 1 left one question open for the maintainer: how the rubric's rule that an unstated item counts as Major applies to conflict-of-interest and data-provenance items (K24 conflict of interest, K23 Selection, batch-5 M3). It is still open and does not affect this outcome.
