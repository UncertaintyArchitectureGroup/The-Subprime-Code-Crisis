# Issue #236, COD-1 labelled again and two briefs corrected: independent review 1, part B

**Outcome for this part: Corrections required.** There are two material findings and 13 non-material points. The verdicts (`Open`, `Open`), both coherence lines, the assessment lines and the source states do not change under either material finding.

- **Reviewer:** independent reviewer (role `independent-reviewer`, skill `independent-review`), model `claude-sonnet-5-6`, a Claude-family model.
- **Authors:** the change, the pre-registration record and the brief corrections are by `claude-opus-5-6`. The rows were first written by `claude-opus-5-5` and `claude-fable-5-2`.
- **Finished:** 2026-12-31, 09:18 UTC.
- **Reviewed head:** `8138c8d3b32b5b49a6fcd71dd6f6c41bd6375a65`. **Base:** `d21fec3a177834aeddb89648f3c9fd147927eb34`, which was also the head of `main` when checked.
- **Model limits:** other sessions of my model were labeller A (both labellings) and strength rater A. Other sessions of `claude-opus-5-6` were labeller B and rater B. Author, labellers, raters and reviewer are all Claude models. This is not a model-diversity check.

## Start-of-work declaration

Role: independent reviewer. Active issue: #236, step 6; live plan #143. Flow under review: re-labelling of the two COD-1 matrices, plus Flow D with same-PR final verification for P-2026-04 and P-2025-01. Read-only; nothing edited, committed, pushed or commented.

Read in full:
- `AGENTS.md`, the role file, the `independent-review` and `validator-pitfalls` skills, `governance/independent-review.md`.
- The named sections of `governance/hypothesis-evaluation.md`, and the named parts of `governance/templates.md`.
- The pre-registration record, `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`.
- `research/hypotheses/nodes/COD.md`, the four COD-1 files, the labelling record, the implementation record, the work record, the CHANGELOG and memory diff, the H0-A and H0-B cards.

Read in part:
- The labelling reports and the rating record (long outputs were cut in display).
- The 19 briefs: their diffs, plus targeted passages of P-2026-04, P-2026-01, P-2026-12 and P-2025-01.
- `evidence/SOURCES.md`: the changed rows.

## Commands and results

| Command (at the reviewed head) | Result |
| --- | --- |
| `python3 -m tools.repository_validator` | Repository contract passed |
| `python3 -m tools.evidence_state_check` | Evidence-state integrity passed |
| `python3 tools/hypothesis_register.py check` | Built register matches `research/hypotheses/` |
| `repository_intelligence.py ... verify` | Context is fresh |
| `python3 -m unittest discover -s tests` | 471 tests, OK |
| `repository_gate.py ... --base d21fec3a` | Fails with one issue: the `Verified` transitions of P-2025-01 and P-2026-04 need `independent_review = "Confirmed"`. Expected, not a finding |
| `labelling_copies.py ... --check --json` on `git archive` trees of `39952ad` and `c35b9ad` | 20 files, 86 removals, 22 kept, 0 unaccounted; all 20 copy hashes appear in the filed list; tool and list SHA-256 match the record |
| Scratch script over the four labelling tables and both matrices | 24 and 3 pairs; one reason differs (P-2026-14, first labelling); the matrices agree with labeller B throughout and with A except that reason |
| Script recomputing the ratios | 0.49, 0.23, 0.98, 0.93, 0.95, 0.97, 0.38, 0.09, 0.73, 0.71 agree |
| Script comparing the label in each of the 19 briefs with the matrices | All labels and strengths agree |
| Diff of the record with the proposal comment (draft 4) | Differs only in the approval paragraph and the dated entry, as the record says |

`git status` in the worktree stayed clean. No original was opened (part A checks them), so `claim_check.py` was **not checked**.

## Findings by item

1. **Code card.** Numbers checked against the briefs agree. Both results of the `mixed-results` row are named. No row's direction or code rests on a subgroup, and the card says so. The results set aside in the narrowed part are named. Consistent-row wording and the banned words are in order. **One thing reading 5 asks for is missing (M1).** Smaller points: N2, N3, N6, N9.
2. **Matrices.** Both have the re-labelled form (five columns, `derived: yes`, `Open` assessment line, `Pre-registration` and coherence lines). I recounted both coherence lines from the rows; they agree. `record: retrospective` with the record file elsewhere follows earlier re-labelled matrices. No defect.
3. **Register.** The history paragraph, summary rows (`Open` form) and gap-map counts agree with the matrices. The link Code → Review queue is marked `inferred`, and the stale list names the changes. **One false statement (M2).** Smaller points: N1, N4, N5, N13.
4. **What else rests on COD-1.** I searched `README.md`, `report/`, `protocols/`, `research/`, `evidence/`, `governance/` (outside dated reviews) and `.claude/`. No report chapter or protocol states a COD-1 verdict. The README crisis map and claim-confidence map do not cite COD-1; "bounded attenuation" there is an observation about P-2026-01. H0-B, ALT-3, the TST-1 system link and DEBT-1 state no COD-1 verdict or count. REV-1's system link was updated. The H0-A and H0-B notes are true and enough. `REV-1` (review-process component) and TST-2 are the other matrices that still have `Supports` rows, as the records say. See N10 and N13.
5. **Briefs.** The 19 dated paragraphs carry the right labels, change no state or date, and every brief already lists the register in `Current use`. The other edits to P-2026-04 and P-2025-01 are the ones the records name. Front matter, registry rows, date 2026-12-31 and the new `verification_id` agree with the same-PR rule. The head is level with `main`. The statements of uses held where checked. See N11.
6. **Records.** Checked statements are supported, including the copy, agreement and rating counts. The CHANGELOG reads clearly except for unexplained codes (N7). Memory: N8.
7. **Flow.** Approval is recorded in the record and corroborated by the issue checkpoint of 08:33 UTC. One active issue; exactly one new work record with the needed surfaces. I found no claimed approval beyond what the records show. See N10, N12.

## Material findings

### M1. The card does not report what reading 5 asks beside the proportional result of P-2026-04

**Where.** `research/hypotheses/nodes/COD.md`, lines 270-273 (built: `report/appendices/mechanism-hypotheses.md`, about lines 2153-2156).

**Present text.** "+25.3% at month 16, pooled +14.0% against +14.5%), which is against COD-1. The brief of this source had left out the assistants' result; ..."

**Evidence.** Reading 5 of the approved record says: "A proportional result on a named later measure is against the hypothesis also where ... What the source records on quality, on a changed standard of review and on the size of changes is reported in the text beside the row." The card does this for P-2026-12 and not at all for the proportional result of P-2026-04 on merged pull requests after assistant adoption, which it calls "against COD-1". The brief records all three kinds: quality (p. 34), review for assistants (App. Figs. A14A, C, D, including a detected fall in the share of pull requests with a comment), and lines per pull request (App. Fig. A15).

**Exact replacement.** In `COD.md`, after "which is against COD-1." and before "The brief of this source", insert:

> What this source records beside that result: Jira bug reports, a coarse proxy for quality, show no significant change (p. 34). After the adoption of assistants, at month 16, the share of pull requests with a comment was 5.7 points lower (95% interval −9.1 to −2.3), while comments per pull request (−0.18, −0.46 to 0.10), formal change requests (0.0 points, −0.9 to 0.9) and days from submission to merge (−0.44, SE 0.35, on 3.95) show no detected change (App. Figs. A14A, A14C–D); lines added per pull request show none either (+92.8, SE 173.9; App. Fig. A15).

Rewrap, then run `python3 tools/hypothesis_register.py build` and rebuild RI.

### M2. The register says that results on merged pull requests are consistent with the narrowed part

**Where.** `research/hypotheses/register.md`, lines 324-327 (built: `report/appendices/mechanism-hypotheses.md`, lines 703-706).

**Present text.** "For COD-1 the source counts as support for neither part since 2026-12-31: its results on merged pull requests and resolved issues point both ways in the first part, and in the narrowed part they are consistent with it and also predicted by ALT-3 and ALT-5 ([Code card](#code--cod-1-and-cod-2))."

**Evidence.** "They" takes in the results on merged pull requests. The approved record puts merged pull requests on neither side in the narrowed part (reading 2), and the assistants' merged result goes against the first part. The matrix, card and labelling record rest the `Consistent` label on resolved issues only.

**Exact replacement.**

> For COD-1 the source counts as support for neither part since 2026-12-31: its results on merged pull requests and resolved issues point both ways in the first part. In the narrowed part, which counts merged pull requests on neither side, its results on resolved issues are consistent with it and also predicted by ALT-3 and ALT-5 ([Code card](#code--cod-1-and-cod-2)).

Then rebuild the register and RI.

## Non-material points

- **N1.** `register.md` lines 269-271 (E-NBER) omits the blocking reason `neighbour` of the first part. Replace "it is consistent with both of its parts and is also predicted by ALT-3 and ALT-5" with "it is consistent with both of its parts, on a neighbouring measure for the first, and is also predicted by ALT-3 and ALT-5".
- **N2.** `COD.md` lines 275-276: "a gap with agents and none with assistants" reads as if assistants showed no gap, although their resolved issues lag. Replace with "a gap in merged pull requests with agents and none with assistants".
- **N3.** `COD.md` line 302, in the dated 2026-12-12 section: "The original COD-1 and its matrix above are kept unchanged." The bullets below also give `Cannot distinguish` labels and a certainty of `Very low`; only the verdict bullet has a pointer. Replace the sentence with: "The original COD-1 and its matrix above were kept unchanged on that date. Both matrices were labelled again on 2026-12-31 (see below); the row labels and the certainty in this section are history."
- **N4.** `register.md` lines 969-973, the paragraph on what would move the rows. (a) It says nothing on the `mixed-results` row or the `Weakens` row. Add: "The row of P-2026-04 in the first part has results in both directions; more readings of merged pull requests alone would not give it one direction. P-2026-12 stays against it." (b) "or in a later-stage measure" is wrong for the narrowed part, where merged pull requests are on neither side. Replace with "or in a later-stage measure (for the narrowed part, releases or resolved tracked issues)".
- **N5.** `register.md` line 952, `Route` cell: "or with a pre-trend test for both sides" offers a way to remove ALT-5 that the paragraph below does not give. Replace "A new study or edition in which adopters do not select themselves, or with a pre-trend test for both sides, and with" by "A new study or edition in which adopters do not select themselves and no other change coincides, and with".
- **N6.** `COD.md` lines 427-429, detection metrics: the narrowed part claims nothing about correct change, so that cannot be why its metrics are exploratory. Replace with: "Both parts of COD-1 are `Open`: no registered source measures correct, accepted useful change, and the gap between activity and releases or resolved issues is also predicted by ALT-3 and ALT-5, so these are framed as \"measure this to find out\"."
- **N7.** `CHANGELOG.md`, last bullet of the new entry: "H0-A and H0-B" are not explained. Write "H0-A and H0-B (two broader hypotheses: that gains in coding exceed gains elsewhere in delivery, and that other limits hold useful results back)".
- **N8.** `governance/memory.md`, new entry: add "(the first part's row also by `neighbour`)" after "are `Consistent`, blocked by ALT-3 and ALT-5".
- **N9.** `COD.md` line 167, the card's system link "downstream, more candidate changes reach Review (REV-1)" is unmarked while the system model now says `inferred`. Add "(inferred from opened pull requests after adoption; COD-1 is `Open` since 2026-12-31)". `nodes/TST.md` line 74 names COD-1 as a structural link without a verdict; no change needed.
- **N10.** The proposal told the maintainer that under the edition criterion a load-bearing claim resting on COD-1 must now be labelled open. No record of the change says so. Add to the implementation record under *What a reader should know*: "In the next edition, a load-bearing claim that rests on COD-1 must be labelled open (edition criterion)."
- **N11.** The two new "Final verification proposal" sections (P-2026-04, P-2025-01) trace uses but give no protocol outcome for the added results. Add to each: "**Protocol outcome:** No protocol change."
- **N12.** The latest checkpoint on #236 (08:33 UTC) precedes the labelling and the Flow D work, and says 23 rows where 24 were labelled. Post a checkpoint before the handoff.
- **N13.** `register.md` line 357 (E-METR-Productivity) still says "qualifies automatic acceleration in H0-A/COD-1", while the parallel E-PENG sentence was rewritten. Suggested: "qualifies automatic acceleration in H0-A; for COD-1 it is not informative, because it reports no growth in correct, accepted change."

## Matters for the maintainer

- H0-A and the attenuation premise of H0-B keep `Provisional support` from studies that the present rules would not count the same way. The notes on both cards say so; they have no matrix.
- Both models used for the labelling and the rating are of the Claude family, and labeller B's model wrote the pre-registration record. The labelling record states both.
- The ten rule gaps in the labelling record are rule matters, not defects of this change.

## Limits of this review

- No original was opened. The added findings of the two briefs, the labels and the strengths are part A's.
- The calling session's reading of App. Figs. A21–A28 (groups of P-2026-04) is partly absent from the brief and was not verified.
- The keyword search of 15 originals and the statement that no line of a labelling report was changed cannot be verified.
- The maintainer's answer in the project thread and the wording of that request are not accessible to me.
- "No registered source measures correct, accepted useful change" was checked for the COD-1 rows, not for every source in the registry.
- Sample of other uses checked, by location: register entries E-PENG and E-METR-Productivity; register comparison C2; ALT-3 card; `README.md` lines 17-19, 29 and 157-163; `report/01_the_illusion.md` lines 313 and 467; `report/02_broken_mechanics.md` line 16; `REFERENCES.md` entry of P-2026-04; TST-1 system link.

## Independent review record

- Primary agent or reviewer: `claude-opus-5-6` (session of #236)
- Independent reviewer: this session, part B (part A by another session)
- Reviewer model ID and session: `claude-sonnet-5-6`; separate review session, no session ID of its own available
- Access to the author's notes or session: None
- Flow reviewed: re-labelling of the COD-1 matrices; Flow D with same-PR final verification (P-2026-04, P-2025-01)
- Materials independently checked: as listed above
- Originals opened by the reviewer: none
- Numbers recomputed: growth ratios and percentages by script; labelling and copy counts by script
- Applicable rival selection, predictions/results and diagnostic conclusions checked: ALT-3 and ALT-5 as blocking reasons against the approved record; card, register and gap-map wording
- Full-check scope and sampled uses: card, matrix form, register changes, records, brief paragraphs; sample as under *Limits*
- Review round: 1
- verification_id confirmed by this review: none; `issue-236-2026-12-31-cod1-briefs-review` is not confirmed by this part until the corrections are reviewed
- Model-diversity check: Model-diversity check unavailable
- Outcome: **Corrections required**
- Discrepancies found: M1, M2, N1–N13
- Corrections completed: none
- Human decision required: none for M1 or M2
- Review date: 2026-12-31
