# Issue #236, COD-1 labelled again and two briefs corrected: independent review 1, part A

- **Reviewer:** `independent-reviewer` role, `claude-sonnet-5-6` (a Claude-family model). No access to the author's notes or session.
- **Author:** `claude-opus-5-6` (change, pre-registration record, brief corrections). Rows first written by `claude-opus-5-5` and `claude-fable-5-2`.
- **Finished:** 2026-12-31 09:22 UTC.
- **Reviewed head:** `8138c8d3b32b5b49a6fcd71dd6f6c41bd6375a65`. **Base:** `d21fec3a177834aeddb89648f3c9fd147927eb34`.
- **Outcome for part A:** Corrections required (M1, M2). The 24 labels, the strengths, the coherence lines and both verdicts are confirmed.

## Start of work

Role: independent reviewer. Active issue: #236, step 6. Live plan: #143. Flow: re-labelling of an existing matrix, with Flow D and same-PR final verification. Sources in scope: P-2026-04 and P-2025-01 (briefs changed), and the sources of the 24 rows.

Read in full: `AGENTS.md`, the role file, skills `independent-review` and `validator-pitfalls`, `governance/independent-review.md`, the named sections of `hypothesis-evaluation.md` and `templates.md`, the pre-registration record, `governance/integration-audit.md`, the labelling record and the rating record. Also read: `DOCTRINE.md`, `GLOSSARY.md` and the relevant parts of `status-model.md` and `evidence/README.md`. Briefs were read and searched in the parts each check needed, not all end to end.

## Commands and results

| Command (in the worktree) | Result |
| --- | --- |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 471 tests, OK |
| `python3 -m tools.repository_validator`; `python3 -m tools.evidence_state_check` | both passed |
| `python3 tools/hypothesis_register.py check`; RI `verify` | register matches; fresh |
| `python3 tools/repository_gate.py ... --base d21fec3a --head HEAD` | fails with one issue: `Verified` transition for P-2025-01 and P-2026-04 needs `independent_review = "Confirmed"`. Expected under same-PR verification on this head |
| `tools/labelling_copies.py` at `39952ad` and `c35b9ad` | copies reproduced, 20 of 20 each against `copies.txt`; tool `0204e9d8...`, list `0a8becb4...`; 60 passages, 13 sections, 86 removals, 22 kept, 0 unaccounted |
| Comparison script over the four label tables and both matrices (base and head) | A1/B1 direction 24/24, reason 23/24; A2/B2 3/3 and 3/3; the record's counts match |
| `tools/claim_check.py`, P-2026-04, `pdftotext` text SHA-256 `edb9de3f...0ded` | quotations 4 found, 0 not; numbers 112 found, 90 not. The base brief gives the same counts |
| `tools/claim_check.py`, P-2025-01, text SHA-256 `c4129691...9b41` | quotations 2 found, 1 not: the added 47% quotation, which breaks across a line at "AI-/disallowed"; verified by hand. Numbers 51 found, 6 not: figures from the data and code README, as at base |

## Item 1: my own reading of 12 pairs

Written at 09:13 UTC on 2026-12-31, before I opened the matrices, the Code node, the register or another review file. **Disclosure:** my first print of the pre-registration record included the entry of 2026-12-31 at its end, and header parts of the two changed briefs showed minor hints (that a labeller asked for the baseline; that the Code card names the METR result).

| Source, part | My direction / reason | Deciding sentence | Other label considered |
| --- | --- | --- | --- |
| P-2026-01, COD-1 (correct accepted useful change) | Consistent: neighbour, ALT-3, ALT-5 | releases are a named neighbour; releases/PRs opened 0.49 (autocomplete), 0.23 (sync); "Where the source gives neither, the point estimates give the direction"; ALT-3/ALT-5 predict the gap | Supports (rivals not excluded) |
| P-2026-04, correct accepted | Not informative: mixed-results | assistant merged/opened 0.93 (m12), 0.95 (m16), 0.97 (pooled) are proportional, "Such a result is against the hypothesis"; agent merged and both tools' issues below 0.9; "results ... point in different directions" | Consistent |
| P-2026-12, correct accepted | Weakens | merged vs authored +0.347 vs +0.354 log points (ratio 0.98); "The later growth is proportional where ... at least nine tenths"; reading 5 | mixed-results; Not informative |
| P-2025-11, correct accepted | Not informative: no-measure | only merged PRs and tasks completed (later side); touched PRs and PR size are "on neither side"; reading 1 | none |
| P-2026-14, correct accepted | Not informative: no-exposure | both groups use an AI assistant (agent, chatbot); "Where the measure shows both alike ... no-exposure"; the source has lines (Tables 5-6) and rubric accuracy, so no-measure does not apply first | no-measure (if accuracy/lines are not the two sides); Weakens (if agent counts as more use) |
| P-2025-01, correct accepted | Not informative: null-imprecise | lines +47%, p = 0.16: "Where the source tests the growth in activity and does not detect a rise ... the pair gives no direction" | no-measure (task time is not a count of accepted change) |
| P-2024-07, correct accepted | Not informative: no-measure | activity shares of events, no two growths relative to baseline; reading 1 | no row |
| P-2025-13, correct accepted | Not informative: no-measure | task correctness only, no activity measure; reading 1; no-measure precedes no-exposure | no-exposure |
| P-2026-01, activity vs delivery | Consistent: ALT-3, ALT-5 | releases are direct here; same ratios as above | Supports |
| P-2026-04, activity vs delivery | Consistent: ALT-3, ALT-5 | issues and epics / PRs opened all below 0.9 for both tools; merged on neither side | Supports |
| P-2026-12, activity vs delivery | Not informative: no-measure | merged PRs "on neither side in the second"; no releases or resolved issues | Weakens (excluded by reading 2) |
| P-2025-11, activity vs delivery | Not informative: no-measure | tasks completed is a later count, but no commits or PRs opened are reported | mixed-results |

All directions agree with the matrices. Two reason codes differed, and I resolve both for the matrix:

- **P-2025-01:** task time is not a count of accepted change, so the later side is not measured, and `no-measure` comes first in the order.
- **P-2026-14:** the original (Figure 4b) does plot accuracy levels: initial task about 0.55 with the chatbot and 0.95 with the agent; extension about 0.45 and 0.53. The direct outcome still requires accepted change, which is not measured. This is a close call (see Matters for the maintainer).

## Items 2 to 9

**2. P-2026-04 correction: confirmed.** The quotation is word for word (§4.3, p. 31). The A13A values are correct (p. 81). The derived percentages and intervals recompute: +24.0% (3.7% to 44.3%), +14.0% (2.9% to 25.1%), opened +25.3% and +14.5%, and 79.2% against 85.4%. The paper gives no test of the difference. I found no further measured result on assistant merged pull requests; the model calibration in Section 6 is not one, and A21 to A28 have none. The statements of the new head section about uses are true. The strength mark (`Weak`) is unaffected.

**3. P-2025-01 correction: confirmed.** +47%, p = 0.16, per hour of AI-disallowed forecast (App. C.2.3, p. 22), matches the paper and its summary table. The marks and their reasons are consistent, and the row's `Moderate` is unaffected.

**4. Uses: no text found that the two additions make false or incomplete.** Register C4 still holds, since +47% is not detected. The uses are listed in the fix for M1. Sample read at head (about one in five of the other uses): `README.md:19`, `report/01_the_illusion.md:42` and `:467`, `report/02_broken_mechanics.md:16`, `REFERENCES.md` entries for P-2026-04 and P-2025-01. I checked them for the effect of the additions; I did not re-derive their unchanged numbers. `report/03_the_aftermath.md` does not name METR; line 15 uses its result without naming it. The trace is missing (M1).

**5. All rows: confirmed.**
- All 24 rows carry the direction and reason of both labellers, except P-2026-14 (labeller A `no-exposure`). The second labelling replaces the first for three rows. Strengths and families are unchanged from base. P-2024-07 is the one new row.
- The three rows that move to `Consistent` are confirmed: P-2026-01 in both parts (from the brief only) and P-2026-04 in the narrowed part (from the original).
- P-2026-04 `mixed-results` in the first part, P-2026-12 `Weakens` (footnote 6 checked in the original) and P-2024-07 with a row and `no-measure` are confirmed.
- I searched the originals of P-2025-13, P-2026-02, P-2025-03, P-2025-12 and P-2025-14 for a missing side of the comparison and found none.
- Both coherence lines, both `Open` assessments and verdicts (E1) and the pre-registration lines are correct.

**6. App. Figures A21 to A28: confirmed** (vector extraction with `pdfplumber` and page renders, pp. 89 to 96). In every group with a detected rise in opened pull requests, resolved issues grew by less than nine tenths of it (highest about 0.70, A26). The groups where issues grew as much or more have no detected rise.

**7. Strength: confirmed.** The seven required rows have both ratings, the task text names a result per row, and the matrices carry the agreed `Weak`. My own reading gives `Weak` for all seven.

**8. Labelling and rating records.** Copies and counts reproduce (table above). The task texts give no expected label and do not reword the record's fields or rivals. Both reports disclose the context auto-loaded from the main checkout. One statement is false (M2); N1 to N4 are wording.

**9. Entry of 2026-12-31 and first paragraph of the pre-registration record.** The entry's values are true and it changes no field, element or reading. The diff from `c8c0357` shows that only the first paragraph and the entry changed. The approval itself I cannot verify; my task states that the maintainer gave it.

## Material findings

### M1. The Flow D audit of P-2026-04 and P-2025-01 has no claim-to-source trace and records no protocol outcome

**Present text.** `governance/reviews/issue-236-2026-12-31-cod1-labelling-implementation.md`, lines 37 to 40: "**Every use was traced.**" followed by two bullets. The two head sections of the briefs (both start at line 13) have a "Uses" bullet and link to that record.

**Evidence.** `integration-audit.md` step 4: "For every material use, record" claim, location, exact source result, relationship and action; "The trace must be inspectable and its location recorded in the brief." Step 9: "Document exactly one outcome". Both are on the completion checklist. Neither the record nor either 2026-12-31 head section has a per-use trace, search terms or one of the three outcomes. The older traces in the briefs predate these additions. The precedent record of 2026-12-28 (`...hum3-step-4-preparation-implementation.md`, line 334) has such a section. I found no wrong use, so this is a gap in the record and not in the text of the repository.

**Fix.** In the implementation record, insert after line 40 (before "**Source states.**") the section below. Then, in each of the two brief head sections, add to the "Uses" bullet: "The claim-to-source trace and the protocol outcome (**No protocol change**) are in the implementation record, *Integration audit trace*." Rebuild RI. The author should check each row against its location before filing it.

```markdown
## Integration audit trace (2026-12-31, final tree)

Search for `P-2026-04`, `Chen`, `Stratton`, `jellyfish`, `merged`, and for `P-2025-01`,
`METR`, `Becker`, `2507.09089`, `19%`, over the working tree.

| ID | Location | Claim there | Source result and locator | Relationship | Action |
| --- | --- | --- | --- | --- | --- |
| C04-1 | `README.md` line 19 | agent adoption: activity up, smaller uncertain completion, longer time to merge | brief, *Published estimates*; no merged-PR estimate | direct | keep |
| C04-2 | `README.md` line 110 | the same, in the evidence map | as C04-1 | direct | keep |
| C04-3 | `report/01_the_illusion.md` lines 42, 404 | +36% PRs and commits, about +14% issues, time to merge | §4.3; Figures 3 and 4, pp. 51–52 | direct and derived | keep |
| C04-4 | `report/01_the_illusion.md` lines 58, 475 | the authors' reading of review effects; citation | brief, *Model and source-author interpretation* | direct | keep |
| C04-5 | `report/02_broken_mechanics.md` lines 16, 91, 127, 154 | review-process observations | brief, review estimates | direct and synthesis | keep |
| C04-6 | `research/hypotheses/register.md`, *E-CHEN-STRATTON* and *C2* | merged rise less than opened | §4.3, p. 31; Figure A13A | direct | qualified here |
| C04-7 | cards, nodes and matrices under `research/hypotheses/` | rows and prose | brief | direct and synthesis | COD-1 changed here; others keep |
| C04-8 | `REFERENCES.md`, `evidence/SOURCES.md`, `evidence/primary/README.md`, other briefs | citation, registry, index, comparisons | identity of the edition | direct | `Last verified` changed; others keep |
| M01-1 | `report/01_the_illusion.md` lines 313, 453, 467 | task time 19% longer; forecast and perception | brief, findings table | direct | keep |
| M01-2 | `report/01_the_illusion.md` lines 380, 427; `report/03_the_aftermath.md` line 15 | a bounded negative task-time result; perceptions differ | as M01-1 | synthesis | keep |
| M01-3 | `README.md` line 109 | names the task-time RCT | identity | direct | keep |
| M01-4 | register (*E-METR-Productivity*, *C4*), cards and nodes | task time, perception; COD-1 also lines of code | App. C.2.3, p. 22 for the last | direct and synthesis | COD changed here; others keep |
| M01-5 | `REFERENCES.md`, `evidence/SOURCES.md`, `evidence/primary/README.md`, the briefs of P-2023-01 and P-2026-03 | citation, registry, index, comparisons | task-time result | direct | `Last verified` changed; others keep |

No file under `protocols/` names either source.

**Protocol outcome: No protocol change.**
```

### M2. The labelling record says that both labellers used `no-measure` where the readings give no direction

**Present text.** `governance/reviews/issue-236-2026-12-31-cod1-labelling.md`, line 112: "Readings 3 and 4 say when a pair gives no direction and name no code. Both labellers used `no-measure`."

**Evidence.** Labeller B did. Labeller A wrote (`...-labelling-reports.md`, line 315) that no code is given for such a pair, that the case "arose for P-2026-14 and for P-2026-04's assistant merged PRs, and decided no label here."

**Fix (one place).** Replace "Both labellers used `no-measure`." with "Labeller B used `no-measure`. Labeller A met the case too (P-2026-14, and the assistant merged pull requests of P-2026-04 in the first labelling) and says that it decided no label."

## Non-material points

- **N1.** Labelling record line 85 sets merged pull requests per engineer (2.31×) beside authored per active developer (2.09×). The paper gives authored 2.42× on the same denominator (v4, p. 17). The label does not change. Replace the sentence with: "The raw figures point the same way: per engineer, months without output included, merged pull requests rose 2.31× and authored ones 2.42× (p. 17), a ratio of growth of 0.92. The brief gives only the first of the two."
- **N2.** Line 51: "accuracy without a level from which a growth could be taken" is not so for the original, which plots the levels in Figure 4. Replace with "the brief gives no level of accuracy, and acceptance is not measured". At the end of line 69 add: "Labeller B added that the label is to be looked at again if the group means of Figure 4 are read." The Code node (`research/hypotheses/nodes/COD.md`, lines 287 and 288) attributes the statement to the brief, which is true, and needs no change.
- **N3.** Line 38 and `research/hypotheses/nodes/COD.md` line 255 say "with synchronous agents" for Table 6 figures that are incremental estimates. Write "added by synchronous agents".
- **N4.** The removal of whole "Hypothesis cards this source bears on" sections also removed dependence notes (for example the shared author in the brief of P-2026-14). Add to the "What was removed" text under *How it was run*: "The removed card sections also held some notes on dependence between sources."

## Matters for the maintainer

- Is rubric-scored accuracy "correct, accepted useful change"? If it is, P-2026-14 becomes `no-exposure`. If agent against chatbot also counted as more exposure, accuracy about +73% against lines about +50% would be proportional, and the row would be `Weakens`. Both values rest on a plot reading.
- The method gaps the labelling record names (no code for "gives no direction"; the meaning of "the pair"; agent against chatbot) need a rule decision.

## Limits

- I am a Claude-family model. Other sessions of my model were labeller A and strength rater A; the author's model was labeller B, rater B and the writer of the pre-registration record.
- My own reading was not fully blind (disclosure under item 1).
- P-2026-01, P-2025-11, P-2026-03 and P-2025-10 were judged from their briefs; their hosts are refused.
- The originals of P-2026-15, P-2026-10 and P-2023-03 were not opened.
- The searches for a missing side were keyword searches and partial reading. Figure values were read from plots.
- The approval, the labellers' session isolation and blindness cannot be verified from the tree.
- Part B (card, register, flow) is another session's. No later commit and no merge tree was reviewed.
- Model-diversity check unavailable.

## Independent review

- Primary agent or reviewer: session of #236, `claude-opus-5-6`
- Independent reviewer: `independent-reviewer` role, part A of review 1
- Reviewer model ID and session: `claude-sonnet-5-6`; subagent session of 2026-12-31
- Access to the author's notes or session: None
- Flow reviewed: re-labelling of the COD-1 matrices; Flow D with same-PR final verification for P-2026-04 and P-2025-01
- Materials independently checked: both matrices, the two brief changes, the registry change, the labelling and rating records and label tables, the pre-registration entry, the implementation record
- Originals opened by the reviewer (exact version and location; unopened originals): P-2026-04, 19 November 2026 edition, maintainer copy (SHA-256 `56cdeb6d...6bb9`); P-2024-07, SSRN 5007084, maintainer copy (`d303f013...0f35`); arXiv 2607.26375v1, 2507.08149v2, 2607.01904v4, 2507.09089v2, 2601.13597v2, 2510.10165v3, 2511.04427v3, 2509.20353v2, 2302.06590v1, 2601.20245v2. Not opened: P-2026-01, P-2025-11, P-2026-03, P-2025-10, P-2026-15, P-2026-10, P-2023-03
- Numbers recomputed (script or method; where not possible, why): growth ratios and the added percentages and intervals (Python); agreement counts (script); A21 to A28 (vector extraction); unopened originals as above
- Applicable rival selection, predictions/results and diagnostic conclusions checked: ALT-3 and ALT-5 (and `neighbour`) on the three `Consistent` rows, as the approved record sets them
- Full-check scope (load-bearing uses, changed rows and verdicts) and sampled uses by location: 24 rows, two coherence lines, two verdicts, both brief changes; sample under item 4
- Review round (1, 2, or maintainer decision after two): 1
- verification_id confirmed by this review, when it confirms a Verified state: none; `issue-236-2026-12-31-cod1-briefs-review` is not confirmed by this part until M1 is closed
- Model-diversity check for the cluster, when applicable: Model-diversity check unavailable
- Outcome: Corrections required
- Discrepancies found: M1, M2; N1 to N4
- Corrections completed: none (read-only review)
- Human decision required: none for M1 and M2; see Matters for the maintainer
- Review date: 2026-12-31

## Outcome

**Corrections required.**
