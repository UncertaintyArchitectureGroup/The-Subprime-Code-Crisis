# Issue #177 (HUM-3): final review, part D

- **Reviewer:** claude-sonnet-5-6 (independent-reviewer role; a session under the coordinator, no author notes).
- **Authors:** claude-fable-5-2 (HUM-3 card, matrices, records; earlier parts by claude-opus-5-6 sessions); briefs mostly claude-opus-5-6.
- **Independence limit:** claude-sonnet-5-6 was also a blind rater and the reviewer of earlier changes of this issue, so this review is not independent of those at the model level.
- **Date:** 2026-12-25. **Reviewed head:** `9c68019` (`main`, worktree `/tmp/rv177f4`, unchanged by me).

## Outcome: Corrections required

No row direction, row strength, verdict or matrix count in scope is wrong. The findings are statements of fact in the card (three) and in two AC-7 comments (three).

## Start-of-work declaration
- **Issue and scope:** #177, AC-8, part D. The maintainer asked for this final review.
- **Flow:** independent review of completed work. No new evidence review or integration audit.
- **Source IDs:** P-2026-13, P-2024-03, P-2026-08, P-2026-17, P-2026-07.
- **Files:** the HUM-3 card and three matrices, the register lines built from them, and the three AC-7 comments.
- **Content synchronization assessment:** not required, because this review changes no file.
- **Substantive-change discussion:** not triggered by the fixes below. No verdict or status changes.

## What was read
- **Bootstrap:** AGENTS, DOCTRINE, GLOSSARY, evidence/README, the role file, the independent-review skill and playbook, status-model and integration-audit.
- **Method:** hypothesis-evaluation, from *Judge evidence* through E8. This covers the sections you named.
- **HUM-3:** card, three matrices, state file and preregistration.
- **Records:** the pairs for these five sources in the 2026-12-17 strength rating, and *Directions* in the implementation record.
- **Sources:** the five registry rows and the five briefs, whole.

## Originals opened (arXiv PDF, `curl`, in `/tmp/rvD/orig.0VTd/`)
| Source | URL | PDF SHA-256 |
|---|---|---|
| P-2026-13 | https://arxiv.org/pdf/2607.08885v1 | `9c01c70d7f469faea0b637584dee8d37e23f05303c286c0069aa20119311ce9c` |
| P-2024-03 | https://arxiv.org/pdf/2412.18531v2 | `55a1da5fcc503ae41e2fb1aa93a192a85d15f1cd9b0310e14241c294111509a2` |
| P-2026-08 | https://arxiv.org/pdf/2602.11925v1 | `991bc78966b69a0b9ee9ec73689434c6ed6a15b470ab5b2b496c28d4255008f7` |
| P-2026-17 | https://arxiv.org/pdf/2608.21298v1 | `ec69c332939790eedd79ea53692248700d7171436644cbf3fdef5fd4af6d1572` |
| P-2026-07 | https://arxiv.org/pdf/2601.18844v1 | `5ee37a85fb8cacbae2a553767e6bbe535bcfcf7ef3624775415a0efac295cf02` |

All five opened. I read the passages that carry the figures, not every page.

## Commands and results
- **Repository checks:** `repository_validator`, `evidence_state_check`, `hypothesis_register.py check` and RI `verify` all passed.
- **Tests:** 298 unit tests, OK.
- **CI on `9c68019`:** "Post-merge verification tree" and "Repository contract" both succeeded.
- **Repository Gate:** not run, as there is no PR diff to review.
- **`claim_check.py`** (on `pdftotext` without `-layout`):

| Brief | Text SHA-256 (first 16) | Quotes found / not found | Numbers found / not found |
|---|---|---|---|
| Kaufman | `340b6eaad276de08` | 19 / 1 | 56 / 3 |
| Cihan | `d98202533fcdb668` | 4 / 3 | 38 / 0 |
| Crupi | `cbf7209b74fbbec3` | 9 / 0 | 61 / 3 |
| Broccia | `17902b374c34d465` | 11 / 0 | 33 / 0 |
| Du | `34345d8001931a34` | 7 / 0 | 81 / 0 |

- **Misses checked by hand:**
  - A whitespace-insensitive search finds the Kaufman quote and two of the Cihan quotes. The third Cihan miss is a real misquote (N2).
  - The Kaufman numbers are roundings of 3.98, 123.0 and 97.1.
  - The Crupi numbers are derived: 269 = 292 − 23, 86 = 34 + 44 + 8, and 42.8% = 115/269.

## Per source
In every case the matrix value `Weak` equals both raters' values in the third run.

- **P-2026-13 (Kaufman).**
  - **Figures:** the card's figures are correct: 94.3 s, 105.3 to 114.5 s, and p = 0.022.
  - **Direction:** `Cannot distinguish` is right. There is one same-session laboratory judgement, with no intake time against later understanding or detection. The comment also adds reading rather than compressing it.
  - **Not `Weakens`:** this is consistent with the other HUM-3 remedy rows. At `Weak` it would not change the verdict anyway.
  - **Strength:** there is no major concern, but the fit is indirect and no interval is given, so `Weak`.
  - **Wording:** see M6 and N1.
- **P-2024-03 (Cihan).**
  - **Figures:** 73.8% resolved, 5 h 52 min to 8 h 20 min, unadjusted, with projects diverging. All correct.
  - **Direction:** `Cannot distinguish` is right. Closure time is elapsed time, and detection and ownership are not measured.
  - **Strength:** descriptive with two major concerns, so `Weak`.
- **P-2026-08 (Crupi).**
  - **Figures:** 10% and 23% of 447, and about 43% of 269, are correct. The authors position the tool as an addition to human review.
  - **Direction:** `Cannot distinguish` is right. No receiver and no time are measured. The `Weakens` rows under REV-2 concern a nearer outcome.
  - **Strength:** descriptive with indirect fit, so `Weak`.
- **P-2026-17 (Broccia).**
  - **Figures:** about 8% higher F1 without ChatGPT, overlapping intervals and no credible time difference are correct.
  - **Direction:** `Cannot distinguish` is right.
  - **Strength:** two major concerns and indirect fit, so `Weak`.
  - **Wording:** see M1 and M5.
- **P-2026-07 (Du).**
  - **Figures:** 94 to 98% at recall 0.75 to 0.88 (LLM4PFA), 84 to 96% (the other hybrid), recall below the 90% threshold and interview-based manual time are correct.
  - **Direction:** `Cannot distinguish` is right.
  - **Strength:** three major concerns, so `Weak`.
  - **E3 cap:** Tencent's own internal data are not "customers' or users' data", and the paper is not one of the cases the rule names. The cap would not change the value either way, because derivation already gives `Weak`.
- **States:** all five registry rows and briefs agree (`Reviewed brief`, `Verified`, dates match). Each `current_use` is `REFERENCES.md` plus the register.

## Material findings

**M1. The card says intake is unmeasured at the requirements handoff, but P-2026-17 measures it.**
- **Location:** `research/hypotheses/HUM-3/card.md` line 136, built into `report/appendices/mechanism-hypotheses.md` line 3343.
- **Problem:** `U` means "unmeasured in registered sources". P-2026-17 records inspection duration (RQ1), and the card itself says "Broccia et al. measure inspection time".
- **Present text:** `| Requirement items or pages per reviewer | U | Little |`
- **Replace with:** `| Requirement items or pages per reviewer | Self-recorded inspection time for a fixed document (P-2026-17, students); not measured against volume per receiver | Little |`
- **Apply:** card, then run `python3 tools/hypothesis_register.py build`.

**M2. The #147 comment repeats the same error and overstates the screening.**
- **Location:** issue comment 8071236185, "Intent and requirements" row, third cell.
- **Problem:** "active intake time" is reported by P-2026-17. The same comment also says the C2 sources were not screened for volume, so "no registered source reports volume" is too strong.
- **Present text:** `Not measured: no registered source reports volume per receiver or active intake time at this handoff`
- **Replace with:** `Volume per receiver: none identified (the C2 sources have not been screened systematically). Intake time: P-2026-17 records self-recorded inspection time for a fixed document (students; no credible difference with ChatGPT); nothing measures it against volume per receiver`
- **Apply:** the first table row only. The Design row can stay.

**M3. The #147 comment describes a card line that has since changed.**
- **Location:** comment 8071236185, the paragraph after the table.
- **Problem:** the card on `main` no longer says the C2 candidates are not taken in; it was corrected in `ac1c3e3`.
- **Present text:** `The card's table still says the C2 candidates are not yet taken in. They were taken in after that line was written; they have not been screened systematically for a measure of volume per receiver (two of them, P-2026-24 and P-2026-25, were considered for the HUM-3 premise on 2026-12-17 and have none), and that screening belongs to this cluster's node inventories (#90, #91). The card line will be corrected in the closing PR of #177.`
- **Replace with:** `The C2 candidates taken in under #147 have not been screened systematically for a measure of volume per receiver (two of them, P-2026-24 and P-2026-25, were considered for the HUM-3 premise on 2026-12-17 and have none); that screening belongs to this cluster's node inventories (#90, #91). The card's handoff table says the same about the screening.`
- **Apply:** that comment only.

**M4. The #148 comment states an unsupported fact.**
- **Location:** comment 8071236413, second paragraph.
- **Problem:** nothing in the card or matrices shows how much of what reaches an operator is machine-checked. The card only lists "Pipelines, monitoring".
- **Present text:** `Pipelines and monitoring check much of what arrives here, so an effect as large here as at handoffs with little machine checking would weaken the mechanism.`
- **Replace with:** `The card lists pipelines and monitoring as machine checking here but records no measure of how much of what arrives they check. If they check more of it than is checked at handoffs with little machine checking, an effect as large here would weaken the mechanism.`
- **Apply:** that comment only.

**M5. The card asserts where Broccia's documents came from.**
- **Location:** `card.md` lines 299–300, register line 3554.
- **Problem:** the paper says one author extended two documents used in earlier work and injected smells. It does not say how the originals were produced, and the brief says nothing either.
- **Present text:** `the second is inspection of documents not produced by AI, with overlapping intervals.`
- **Replace with:** `the second is inspection of documents that the paper does not describe as produced with AI, with overlapping intervals.`
- **Apply:** card, then build. The same phrase in the 2026-12-17 implementation record is dated history and stays.

**M6. A non-significant result is worded as no effect (low impact).**
- **Location:** `card.md` lines 270–271, register lines 3525 onward.
- **Problem:** the result is p > 0.1 with no interval or equivalence margin.
- **Present text:** `In Kaufman et al. (P-2026-13) generated comments gave no overall accuracy benefit, and`
- **Replace with:** `In Kaufman et al. (P-2026-13) no overall accuracy benefit of generated comments was detected (not significant; no equivalence margin), and`
- **Apply:** card, then build. `research/hypotheses/nodes/REV.md` line 123 uses the same phrase, though line 377 qualifies it. That is another card, so aligning it is optional.

The card changes need the usual PR with one new work record.

## Non-material points
- **N1.** "This is what the card predicts for a representation that cannot be checked" overstates the match. The card predicts that verification moves onto the summary, and that was not measured. Suggested: "This is compatible with the card's prediction…; whether verification moved onto the comment was not measured."
- **N2.** The P-2024-03 brief (line 106) quotes "Code review is a widespread practice to improve…". The original reads "…practice among practitioners to improve…". It affects no HUM-3 row and can be fixed at the brief's next edit.
- **N3.** The bodies of these five briefs do not list their HUM-3 remedy rows under repository locations or bearing cards. The register is a non-resetting path and is in `Current use`.
- **N4.** The three comments label "coordination, policy or capacity explanations" as ALT-1, -2, -3 and -5. ALT-2 is transitional adaptation and ALT-3 is task mix and measurement, so the label is loose. "queueing, coordination or policy explanations, or the card's rivals (ALT-1, ALT-2, ALT-3, ALT-5)" would be exact.
- **N5.** "No registered source" for Design, operation and owner handoffs follows the card's "None registered". I found no contrary source among the registry summaries, but I did not screen the briefs for it.
- **Otherwise the comments hold.** The premise, mechanism and remedy states are right, as is the commit `a3e9d49` (PR #227). The handoff names, P-2026-17's placement in the remedy matrix and the #149 whole-thesis sentence are consistent with `main`.

## Limits
- Both the reviewer and the authors are Claude-family models.
- Replication packages, OSF material and publisher versions were not opened.
- The sample of other uses was small: the five registry summaries and the two Kaufman uses in `REV.md` (lines 123 and 377).
- This is part D only. It does not assess the rest of AC-8.
