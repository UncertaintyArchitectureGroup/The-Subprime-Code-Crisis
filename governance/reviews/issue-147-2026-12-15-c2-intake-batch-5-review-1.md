# Issue #147, C2 intake batch 5: independent review 1

- **Reviewer:** Claude Opus 5.5 (`claude-opus-5-5`), a read-only subagent with no access to the author's working notes or scripts. Disclosure: the attribution line in this environment carries the same session URL (`session_01K7YjB1KYFN27bYPXvtxJa3`) as the `Claude-Session` trailer of commit 1684379. The reviewer is a different model from the author (Claude Fable 5.2) and ran in a separate context, but it was launched from the same parent session.
- **Date:** 2026-12-15.
- **Commit reviewed:** `1684379` on base `14b889e`, in the worktree `/tmp/review147j`.
- **Flow reviewed:** Flow A (Add source) for P-2026-22 (K53) and P-2025-17 (K25).
- **Rules read:** `AGENTS.md`; `governance/independent-review.md`; `governance/evidence-review.md`; `governance/hypothesis-evaluation.md` (the sections on comparing explanations, the evidence matrix and the source strength rubric); `governance/templates.md` (source strength checklist and comparison template); the cards H0-B, ALT-1, INT-2, REQ-1/REQ-2 and HUM-1 in `report/appendices/mechanism-hypotheses.md`; register entries K53 and K25; the batch 4 review 1 record, for shape and precedent; and the ALT-1 rows of the earlier C2 briefs, for precedent.
- **Originals opened by the reviewer:**
  - `/tmp/src/2606.24060/` (paper.pdf, 8 pages, sha256 prefix `ab9c35e2f3fccda6`) and `/tmp/src/2510.02504/` (paper.pdf, 12 pages, sha256 prefix `5f1cef0bc28e6530`), read from `flow.txt` and `paper.txt` in full up to the reference lists. `paper.txt` (layout mode) was used to place text relative to the figure captions.
  - The PDF link annotations of 2510.02504, extracted with a byte scan run as `python3 -I` from `/tmp/rv`.
  - Both arXiv abstract pages, fetched again today with `curl`. Each still lists only `[v1]` (submitted 23 Jun 2026 and 2 Oct 2025).
- **Recomputed by script or by hand from the tables:**
  - Every Table II and Table III value. The differences B−A, D−B, B−C and D−C. The means over the six criteria.
  - Every K25 count and percentage: 885/5,111; 731/885; the Table 1 sums; the frequency sum; 91/0.12; 77/150.
  - Every quotation, checked by a whitespace-normalised substring script (`/tmp/rv/q.py`) and then by hand. Every locator, checked by hand.
  - The repository search claim: `git grep` at `14b889e` returned no hit.
- **Checks run on `1684379`:** `python3 -m tools.repository_validator` → "Repository contract passed". `python3 -m tools.evidence_state_check` → "Evidence-state integrity passed". `python3 tools/repository_intelligence.py … verify` → "Repository Intelligence context is fresh".
- **Not checked:**
  - Bar values inside the figures (Salgado Figs 1–2; Ulloa Figs 1–4).
  - The reference lists.
  - The Ulloa survey and interview-guide Google Doc linked from footnote 1. `docs.google.com` is blocked by this environment's proxy.
  - Whether published versions exist.
  - Any relationship between the Salgado authors or CESAR School and the Strateegia platform beyond what the paper says.
  - The JSON content of `agent-context.json`, beyond confirming that its diff only adds or rehashes entries.
  - Earlier batches.

## Outcome

**Corrections required**

## Material findings

**M1. P-2026-22: "documents built on a human discussion" includes Condition A, which contradicts the claim.**
- Brief, Repository interpretation: "scored the two documents that drew on a human discussion at or above the one produced from the scenario text alone".
- REQ-1 row: "Its one relevant pattern is that documents built on a human discussion were rated at or above the document built from the scenario text alone (by 0 to 1.0 points per criterion)".
- Source: Condition A was also built from a human discussion ("Participants collaboratively elicited requirements … Discussions, prioritization activities, and document production were performed without AI support", §III-B). Its document was rated below C on all seven criteria (Table II, §IV-A: A 3.5/2.0/3.0/2.5/2.5/2.0/2.5 against C 4.0/3.5/3.5/3.5/3.0/2.5/3.5).
- The 0 to 1.0 range is right only for B and D against C.
- Correction: say "the two documents in which a model synthesised a human discussion (B, D)". State that the one human discussion written up by people (A) was rated below the model-from-scenario document on all seven criteria.

**M2. P-2026-22: Condition C is described as "model-only" and "Model alone", but the paper reports author involvement.**
- Brief: "**Model alone against the group without AI**". ALT-1 row: "Two specialists rated the model-only document above the group's manual document on all seven criteria".
- Source, §III-B, Condition C: "The main author used a Large Language Model to generate a requirements artifact directly from the problem scenario without collaborative activities. A second author followed the process closely and conflicts were solved through discussion and consensus meetings."
- The brief quotes only the first sentence and omits the second. Researchers who designed the quality criteria resolved "conflicts" in producing C. That bears directly on whether C shows a model supplying the function (ALT-1: "observe the substitute supplying it").
- Correction:
  - Add the second sentence with its locator.
  - Describe C as "generated by the main author with an unnamed LLM, with a second author resolving conflicts by consensus".
  - Requalify the ALT-1 "Why" text accordingly.
  - The "Supports (very weak; document ratings only)" direction can stand on the D-against-A comparison (the same discussion, written up by the model against by the people; D higher on all seven criteria), in line with the Ronanki and Krishna precedent. The row should name that comparison, not "model-only", as its basis.

**M3. P-2026-22: Conflict-of-interest item marked against the rubric.**
- Brief: "Conflict of interest: Minor concern. No funding or conflict statement; the paper does not state the authors' relationship to the Strateegia platform it evaluates."
- Rubric (`governance/hypothesis-evaluation.md`, Source strength rubric, Concerns): "A missing or unstated item counts as `Major concern`."
- The brief itself says the item is unstated. The P-2025-17 brief counts "no funding or conflict statement" toward a Major concern, so the two briefs in this batch are inconsistent.
- Correction:
  - Mark the item Major concern, or record a specific reason why it is not "unstated".
  - Update the count to "descriptive; six major concerns", along with implementation-record decision 6.
  - The derived strength is unchanged (Weak). Batch-4 N10 shows that precedent here is unsettled; the maintainer may want to settle it.

**M4. P-2025-17: Transparency item misstates the paper.**
- Brief: "Transparency of data, method or code: Major concern. No survey instrument, interview guide, codebook or data is published or offered in the text read."
- Source, §3.2.1, footnote 1: "This is a link to the survey, interview guide, and a methods diagram". The PDF carries a hyperlink annotation to a Google Docs document (`docs.google.com/document/d/1tuNQB6ij9wxsO-…`). The reviewer could not open it.
- Correction:
  - Record that the paper offers a link to the survey, interview guide and a methods diagram, and that it was not opened (or open it).
  - Limit "not offered" to data and codebook.
  - Reassess the item. Major may remain if data and codebook are absent, but the stated reason must change.

**M5. P-2025-17: the 72%, 56% and 67%/49% statements are attributed to the Figure 4 caption.**
- Brief: "Locator: §4.1.2 and the caption of Figure 4 … Caption: 'the majority of IC PMs (72%) …'". Also "Locator: caption of Figure 4. Quote: 'However, the effort required …'" and "Locator: caption of Figure 4. Quote: '67% reported …'".
- H0-B row: "while the figure caption says effort has not decreased for 56%".
- Registry row: "while a figure caption says effort has not decreased for 56%".
- Source: the Figure 4 caption is only "Figure 4: A selection of responses to Likert questions posed to IC PMs about their thoughts and beliefs on GenAI." The quoted sentences are a separate, indented body paragraph of §4.1.4 ("In addition to believing that GenAI saves them time, the majority of IC PMs (72%) …"), page 6, below the figure. The paragraph continues with the 30% ethical-concerns figure and the P26 and P355 quotes.
- Correction: change the locator to "§4.1.4 (body text, p. 6)" in the brief findings, the H0-B row and the `evidence/SOURCES.md` row.

## Non-material findings

- **N1. P-2026-22 registry row.** "the two discussion-plus-model documents highest or joint highest" is true only of overall quality (B and D both 4.0). B is below D on completeness (4.5 against 5.0) and level of detail (3.0 against 3.5). Add "on overall quality".
- **N2. P-2026-22 limitations.** "the platform supports text only" overstates the source, which says "Strateegia primarily supports textual interactions" (§III-F). Use "mainly".
- **N3. P-2026-22 derived calculations.** "every mean in Table III is a multiple of one third" holds only up to rounding: the printed values are 3.3, 4.3 and 4.7. Say "consistent with".
- **N4. P-2026-22 omission.** §III-A says the Writer output was used "without further manual modification" (it supports the B description). It could be added.
- **N5. P-2026-22 consistency.** The ALT-1 row says Supports, while the source hypothesis comparison says the same ratings are "also what REQ-1 expects of fluent drafts" and that the cards "cannot be told apart beyond the drafting step". This is acceptable if the row's scope is the documentation step only (see M2), but the scope should be stated explicitly.
- **N6. P-2025-17 denominators.** "The paper gives no denominator … implies a base of about 760, which is neither 604 nor 885", and the Precision item says the denominators "do not reconcile with Table 1".
  - §4.1.3 gives managers as n = 150 ("77 managers (51% of 150)"). 885 − 150 = 735, and 91/735 = 12.4%, which rounds to the printed 12%.
  - Table 1 covers only the 731 telemetry consenters, so it is not the right reference.
  - Correct the wording. Precision stays a Major concern because no intervals are given.
- **N7. P-2025-17 analysis.** §3.3.2 also names Mann–Whitney U, with no result reported. The open survey answers were coded by three authors, with three questions double-coded (§3.3.1). They were not coded "first by the author who ran the interviews". Adjust the Analysis bullet and the Measurement item ("one primary coder").
- **N8. P-2025-17 locator.** The P329 quote is in §4.2.2 (team level), not just "§4.2".
- **N9. P-2025-17 omissions relevant to REQ-1 and the "hesitation" framing.**
  - P440 (§4.2.1): "rather than our current focus on using GenAI to replace PM thought work (using GenAI for specs, strategies)".
  - P236 (§4.3.4): "Stop using AI to draft specs or to create messages".
  - Both indicate that drafting specs with AI is common in this setting.
  - Other omissions: the barrier "high overhead (e.g., validating output) making use impractical" and "22 participants said quality isn't good enough" (§4.1.3); the manager barrier figures (n = 150); 30% of ICs report ethical concerns (§4.1.4).
  - Worth adding to the REQ-1 and REQ-2 rows. They do not change the Context directions.
- **N10. P-2025-17 RQ2 paraphrase.** The paper asks "What values shape which tasks PMs delegate to GenAI?" The brief's "what shapes" drops "values".

## Confirmed by the reviewer

- **Citations and metadata:** authors, affiliations, titles, arXiv versions and dates, page counts, hashes, the placeholder conference header and the Miller overlap with P-2025-12.
- **Quotations:** every quotation in both briefs is verbatim (allowing for line breaks) and sits in the stated section, except the locators in M5 and N8.
- **Numbers:**
  - All of Table II and Table III as transcribed.
  - The C-against-B and C-against-D counts (below on 5 and equal on 2; below on 6 and equal on 1).
  - The derived differences B−A (+1.0, +2.0, +1.0, +1.0, +0.5, +1.5, +1.5) and D−B (+0.5, 0, 0, 0, +0.5, 0, 0).
  - The six-criterion means A 2.58, B 3.75, C 3.33, D 3.92.
  - The K25 figures: 17.3%, 82.6%, the Table 1 sums 731/731/726/712/102%/1,249, frequency ≈ 82%, and 91/0.12 ≈ 758.
- **Design and strength:** both design classes (descriptive) are defensible. Even if the K53 design were treated as a comparison, rule 2 fails with five or more major concerns, so the derived strength stays Weak either way.
- **Card directions:**
  - P-2026-22: REQ-1 Context (once M1 is corrected) and REQ-2 Context.
  - P-2025-17: INT-2, REQ-2, REQ-1, H0-B and HUM-1, all Context. Nothing is compared and no outcome is measured. Self-reported worries and beliefs are correctly not treated as observed change, and no nonsignificance is read as equivalence.
- **Scope:**
  - No report, verdict, matrix or protocol file is changed.
  - Briefs and registry agree on `Reviewed brief` / `In progress` / `—`.
  - `Current use` is `REFERENCES.md` only.
  - The placeholder `independent_review = "Corrections required"` is disclosed as such.
  - The search claim at `14b889e` reproduces.
- **Other entries:** the bibliography, index and changelog wording, apart from N1 and the registry part of M5.

## Human decision required

None for this round. The maintainer may wish to settle how the rubric's "unstated counts as Major" rule applies to papers with no conflict-of-interest statement (M3, batch-4 N10).
